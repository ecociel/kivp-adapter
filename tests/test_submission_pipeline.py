"""Unit tests for the pure functional submission pipeline."""
from __future__ import annotations

import ast
import base64
import copy
import json
from pathlib import Path
from typing import Any

import pytest

from kivp_adapter.fit_connect import (
    FitConnectConfig,
    decrypt_jwe,
    generate_test_rsa_jwk,
    sha512_hex,
    validate_fit_connect_metadata,
)
from kivp_adapter.mapping import load_mapping_spec
from kivp_adapter.parse_xdf import parse_xdf_file
from kivp_adapter.schema_gen import generate_hybrid_json_schema
from kivp_adapter.submission_pipeline import (
    ParsedSetEvent,
    SubmissionMode,
    UploadedAttachment,
    attachment_slots_for_spec,
    decode_set_event_jwt,
    execute_submission,
    fetch_submission_live_events,
    merge_uploaded_attachments,
    prepare_submission,
)


@pytest.fixture(scope="module")
def schwb_spec():
    return load_mapping_spec(Path("mappings/schwerbehindertenausweis_s00000000138.yaml"))


@pytest.fixture(scope="module")
def schwb_schema():
    return generate_hybrid_json_schema(
        parse_xdf_file(Path("fim-schemas/S00000000138_1.2.0/xdf.xml"))
    )


@pytest.fixture(scope="module")
def rsa_4096_pair() -> tuple[dict[str, Any], dict[str, Any]]:
    return generate_test_rsa_jwk("pipeline-test-kid", key_ops=("wrapKey",), alg="RSA-OAEP-256", size=4096)


def _sample_canonical() -> dict[str, Any]:
    return {
        "applicant": {
            "familienname": "Musterfrau",
            "vornamen": "Erika",
            "geschlecht": "female",
            "geburtsdatum": "1984-07-19",
            "staatsangehoerigkeit": ["DE"],
            "address": {
                "strasse": "Lindenallee",
                "hausnummer": "42",
                "postleitzahl": "10115",
                "ort": "Berlin",
            },
        },
        "application": {
            "is_proxy": False,
            "mobility_exemption": False,
        },
        "attachments": {
            "feststellungsbescheid": {
                "attachment_id": "36a6f99b-b251-40b3-b20f-d32af8108351",
                "filename": "bescheid.pdf",
                "mime_type": "application/pdf",
            }
        },
    }


class _FakeResponse:
    def __init__(self, status_code: int, body: Any = None, text: str = ""):
        self.status_code = status_code
        self._body = body
        self.text = text or (json.dumps(body) if body is not None else "")

    def raise_for_status(self) -> None:
        if self.status_code >= 400:
            import requests

            raise requests.HTTPError(f"HTTP {self.status_code}", response=self)

    def json(self) -> Any:
        return self._body


class _RecordingSession:
    def __init__(self, responses: list[_FakeResponse]):
        self._responses = list(responses)
        self.calls: list[dict[str, Any]] = []

    def get(self, url: str, **kwargs: Any) -> _FakeResponse:
        self.calls.append({"method": "GET", "url": url, **kwargs})
        return self._responses.pop(0)

    def post(self, url: str, **kwargs: Any) -> _FakeResponse:
        self.calls.append({"method": "POST", "url": url, **kwargs})
        return self._responses.pop(0)

    def put(self, url: str, **kwargs: Any) -> _FakeResponse:
        self.calls.append({"method": "PUT", "url": url, **kwargs})
        return self._responses.pop(0)


def _encode_set_jwt(payload: dict[str, Any]) -> str:
    header = {"kid": "set-kid-1", "typ": "secevent+jwt", "alg": "PS512"}
    h_b64 = base64.urlsafe_b64encode(json.dumps(header).encode("utf-8")).rstrip(b"=").decode("ascii")
    p_b64 = base64.urlsafe_b64encode(json.dumps(payload).encode("utf-8")).rstrip(b"=").decode("ascii")
    return f"{h_b64}.{p_b64}.signature-placeholder"


def test_submission_pipeline_has_zero_django_imports():
    tree = ast.parse(Path("src/kivp_adapter/submission_pipeline.py").read_text(encoding="utf-8"))
    imported_modules: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported_modules.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported_modules.add(node.module)
    assert not any(mod == "django" or mod.startswith("django.") for mod in imported_modules)


def test_attachment_slots_for_schwerbehindertenausweis_spec(schwb_spec):
    slots = attachment_slots_for_spec(schwb_spec)
    assert len(slots) == 3
    by_id = {slot.rule_id: slot for slot in slots}

    assert by_id["determination_notice_files"].source_path == "attachments.feststellungsbescheid"
    assert by_id["determination_notice_files"].required is True
    assert "F00000002250" in by_id["determination_notice_files"].description

    assert by_id["proxy_power_of_attorney"].source_path == "proxy.vollmacht"
    assert by_id["proxy_power_of_attorney"].required is False

    assert by_id["passport_photo"].source_path == "attachments.lichtbild"
    assert by_id["passport_photo"].required is False


def test_merge_uploaded_attachments_preserves_existing_uuid_and_is_pure():
    original = _sample_canonical()
    snapshot = copy.deepcopy(original)
    pdf_bytes = b"%PDF-1.7 real-uploaded-bescheid"
    jpg_bytes = b"\xff\xd8\xff\xe0jpeg-passport-photo"

    merged, bytes_by_id = merge_uploaded_attachments(
        original,
        (
            UploadedAttachment(
                source_path="attachments.feststellungsbescheid",
                filename="real_bescheid.pdf",
                mime_type="application/pdf",
                raw_bytes=pdf_bytes,
                attachment_id="aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa",
            ),
            UploadedAttachment(
                source_path="attachments.lichtbild",
                filename="photo.jpg",
                mime_type="image/jpeg",
                raw_bytes=jpg_bytes,
                attachment_id="bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb",
            ),
        ),
    )

    assert original == snapshot
    assert merged["attachments"]["feststellungsbescheid"] == {
        "attachment_id": "36a6f99b-b251-40b3-b20f-d32af8108351",
        "filename": "real_bescheid.pdf",
        "mime_type": "application/pdf",
    }
    assert merged["attachments"]["lichtbild"] == {
        "attachment_id": "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb",
        "filename": "photo.jpg",
        "mime_type": "image/jpeg",
    }
    assert bytes_by_id == {
        "36a6f99b-b251-40b3-b20f-d32af8108351": pdf_bytes,
        "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb": jpg_bytes,
    }


def test_prepare_submission_computes_exact_sha512_for_uploaded_pdf(schwb_spec, schwb_schema):
    pdf_bytes = b"%PDF-1.7 sample-determination-notice-payload-0123456789"
    prepared = prepare_submission(
        schwb_spec,
        _sample_canonical(),
        target_schema=schwb_schema,
        uploaded_files=(
            UploadedAttachment(
                source_path="attachments.feststellungsbescheid",
                filename="uploaded_bescheid.pdf",
                mime_type="application/pdf",
                raw_bytes=pdf_bytes,
                attachment_id="99999999-9999-4999-8999-999999999999",
            ),
        ),
        mode=SubmissionMode.DRY_RUN,
        sender_reference="TEST-REF-001",
    )

    assert prepared.all_errors == ()
    assert prepared.is_ready_to_send is True
    assert prepared.schema_uri == "https://schema.fitko.de/fim/s00000000138_1.2.0.schema.json"
    assert validate_fit_connect_metadata(prepared.metadata) == ()

    attachments_meta = prepared.metadata["contentStructure"]["attachments"]
    assert len(attachments_meta) == 1
    assert attachments_meta[0]["attachmentId"] == "36a6f99b-b251-40b3-b20f-d32af8108351"
    assert attachments_meta[0]["filename"] == "uploaded_bescheid.pdf"
    assert attachments_meta[0]["hash"] == {
        "type": "sha512",
        "content": sha512_hex(pdf_bytes),
    }
    assert prepared.attachment_inputs[0].raw_bytes == pdf_bytes


def test_prepare_submission_live_mode_rejects_missing_attachment_bytes(schwb_spec, schwb_schema):
    prepared = prepare_submission(
        schwb_spec,
        _sample_canonical(),
        target_schema=schwb_schema,
        uploaded_files=(),
        mode=SubmissionMode.LIVE_TEST,
    )

    assert prepared.is_ready_to_send is False
    assert any(
        "attachment(bescheid.pdf): file upload is required for live FIT-Connect TEST submission" in err
        for err in prepared.all_errors
    )

    outcome = execute_submission(
        prepared,
        mode=SubmissionMode.LIVE_TEST,
        config=FitConnectConfig(client_id="cid", client_secret="csec"),
        from_destination_id="44444444-4444-4444-8444-444444444444",
        destination_id="33333333-3333-4333-8333-333333333333",
    )
    assert outcome.status == "validation_failed"
    assert outcome.receipt is None


def test_execute_submission_live_test_full_encrypted_roundtrip(
    schwb_spec,
    schwb_schema,
    rsa_4096_pair,
):
    pub_jwk, priv_jwk = rsa_4096_pair
    pdf_bytes = b"%PDF-1.7 live-test-roundtrip-bytes-verified"
    prepared = prepare_submission(
        schwb_spec,
        _sample_canonical(),
        target_schema=schwb_schema,
        uploaded_files=(
            UploadedAttachment(
                source_path="attachments.feststellungsbescheid",
                filename="bescheid_live.pdf",
                mime_type="application/pdf",
                raw_bytes=pdf_bytes,
                attachment_id="77777777-7777-4777-8777-777777777777",
            ),
        ),
        mode=SubmissionMode.LIVE_TEST,
        sender_reference="LIVE-REF-1",
    )
    assert prepared.is_ready_to_send

    from_dest_id = "44444444-4444-4444-8444-444444444444"
    dest_id = "33333333-3333-4333-8333-333333333333"
    submission_id = "11111111-1111-4111-8111-111111111111"
    case_id = "22222222-2222-4222-8222-222222222222"

    session = _RecordingSession([
        _FakeResponse(200, {"access_token": "tok-live-secret", "token_type": "Bearer", "expires_in": 1800}),
        _FakeResponse(
            200,
            {
                "destinationId": dest_id,
                "encryptionKid": "pipeline-test-kid",
                "status": "active",
                "type": "A",
                "metadataVersions": ["3.0.0"],
                "publicServices": [],
            },
        ),
        _FakeResponse(200, pub_jwk),
        _FakeResponse(
            201,
            {
                "submissionId": submission_id,
                "caseId": case_id,
                "destinationId": dest_id,
                "fromDestinationId": from_dest_id,
                "attachments": [],
                "publicService": {
                    "identifier": schwb_spec.public_service_urn,
                    "name": schwb_spec.public_service_name,
                },
            },
        ),
        _FakeResponse(204),
        _FakeResponse(200, {"submissionId": submission_id}),
    ])

    config = FitConnectConfig(client_id="client-uuid-1", client_secret="super-secret-value")
    outcome = execute_submission(
        prepared,
        mode=SubmissionMode.LIVE_TEST,
        config=config,
        from_destination_id=from_dest_id,
        destination_id=dest_id,
        region="DE110000000000",
        session=session,
    )

    assert outcome.status == "submitted_test"
    assert outcome.error_message is None
    assert outcome.receipt is not None
    assert outcome.receipt.submission_id == submission_id
    assert outcome.receipt.case_id == case_id
    assert outcome.receipt.attachment_ids == ("36a6f99b-b251-40b3-b20f-d32af8108351",)

    assert len(session.calls) == 6
    assert session.calls[0]["method"] == "POST"
    assert session.calls[0]["url"].endswith("/token")
    assert session.calls[1]["url"].endswith(f"/v3/destinations/{dest_id}")
    assert session.calls[2]["url"].endswith(f"/v3/destinations/{dest_id}/keys/pipeline-test-kid")
    assert session.calls[3]["url"].endswith("/v3/submissions")
    assert session.calls[3]["json"]["region"] == "DE110000000000"
    assert session.calls[4]["method"] == "PUT"
    assert "/attachments/36a6f99b-b251-40b3-b20f-d32af8108351" in session.calls[4]["url"]

    decrypted_pdf = decrypt_jwe(session.calls[4]["data"].decode("ascii"), priv_jwk)
    assert decrypted_pdf == pdf_bytes

    submit_json = session.calls[5]["json"]
    decrypted_meta = json.loads(decrypt_jwe(submit_json["encryptedMetadata"], priv_jwk))
    decrypted_data = json.loads(decrypt_jwe(submit_json["encryptedData"], priv_jwk))
    assert validate_fit_connect_metadata(decrypted_meta) == ()
    assert decrypted_meta == prepared.metadata
    assert decrypted_data == prepared.mapped.payload


def test_execute_submission_rejects_client_id_as_destination_and_redacts_secrets(
    schwb_spec,
    schwb_schema,
):
    prepared = prepare_submission(
        schwb_spec,
        _sample_canonical(),
        target_schema=schwb_schema,
        uploaded_files=(
            UploadedAttachment(
                source_path="attachments.feststellungsbescheid",
                filename="bescheid.pdf",
                mime_type="application/pdf",
                raw_bytes=b"%PDF-1.4 content",
            ),
        ),
        mode=SubmissionMode.LIVE_TEST,
    )
    cfg = FitConnectConfig(client_id="same-uuid", client_secret="ultra-secret-token")

    bad_dest = execute_submission(
        prepared,
        mode=SubmissionMode.LIVE_TEST,
        config=cfg,
        from_destination_id="44444444-4444-4444-8444-444444444444",
        destination_id="same-uuid",
    )
    assert bad_dest.status == "failed"
    assert bad_dest.error_message and "FIT_CONNECT_CLIENT_ID" in bad_dest.error_message

    failing_session = _RecordingSession([
        _FakeResponse(
            401,
            {"error": "invalid_client", "error_description": "rejected ultra-secret-token"},
        )
    ])
    auth_fail = execute_submission(
        prepared,
        mode=SubmissionMode.LIVE_TEST,
        config=cfg,
        from_destination_id="44444444-4444-4444-8444-444444444444",
        destination_id="33333333-3333-4333-8333-333333333333",
        session=failing_session,
    )
    assert auth_fail.status == "failed"
    assert auth_fail.error_message is not None
    assert "ultra-secret-token" not in auth_fail.error_message
    assert "[REDACTED]" in auth_fail.error_message


def test_decode_set_event_jwt_and_fetch_live_events():
    token_1 = _encode_set_jwt({
        "iss": "https://test.fit-connect.fitko.dev",
        "iat": 1733500000,
        "jti": "EDCFBF21-5B16-4D06-99D0-DC4C26F4FB9E",
        "sub": "submission:11111111-1111-4111-8111-111111111111",
        "events": {
            "https://schema.fitko.de/fit-connect/events/create-submission": {},
        },
    })
    token_2 = _encode_set_jwt({
        "iss": "https://test.fit-connect.fitko.dev",
        "iat": 1733500010,
        "jti": "AA00BB11-5B16-4D06-99D0-DC4C26F4FB9E",
        "sub": "submission:11111111-1111-4111-8111-111111111111",
        "events": {
            "https://schema.fitko.de/fit-connect/events/submit-submission": {},
        },
    })

    parsed = decode_set_event_jwt(token_1)
    assert parsed == ParsedSetEvent(
        event_types=("https://schema.fitko.de/fit-connect/events/create-submission",),
        iat=1733500000,
        iss="https://test.fit-connect.fitko.dev",
        sub="submission:11111111-1111-4111-8111-111111111111",
        jti="EDCFBF21-5B16-4D06-99D0-DC4C26F4FB9E",
    )

    with pytest.raises(ValueError, match="3 dot-separated segments"):
        decode_set_event_jwt("not-a-jwt")

    session = _RecordingSession([
        _FakeResponse(200, {"access_token": "tok-events", "token_type": "Bearer", "expires_in": 600}),
        _FakeResponse(200, {"count": 2, "offset": 0, "totalCount": 2, "eventLog": [token_1, token_2]}),
    ])
    events = fetch_submission_live_events(
        FitConnectConfig(client_id="cid", client_secret="csec"),
        "11111111-1111-4111-8111-111111111111",
        session=session,
    )
    assert len(events) == 2
    assert events[0].event_types == ("https://schema.fitko.de/fit-connect/events/create-submission",)
    assert events[1].event_types == ("https://schema.fitko.de/fit-connect/events/submit-submission",)
