"""Unit tests for the pure functional FIT-Connect TEST subscriber pipeline."""
from __future__ import annotations

import ast
import base64
import json
from pathlib import Path
from typing import Any

import pytest
import requests

from kivp_adapter.fit_connect import (
    AttachmentMetaInput,
    FitConnectConfig,
    PickupSubmissionSummary,
    build_submission_metadata,
    encrypt_jwe,
    extract_jwe_auth_tag,
    generate_test_rsa_jwk,
    list_submissions_for_pickup,
    send_case_event,
    sha512_hex,
    verify_jws_ps512,
)
from kivp_adapter.subscriber_pipeline import (
    ACCEPT_SUBMISSION_EVENT_URI,
    REJECT_PROBLEM_TYPES,
    REJECT_SUBMISSION_EVENT_URI,
    SET_PAYLOAD_SCHEMA_URI,
    ProblemInstance,
    SetDecision,
    acknowledge_submission,
    build_accept_set_payload,
    build_reject_set_payload,
    fetch_and_decrypt_submission,
    fetch_submission_envelope,
    list_inbox_submissions,
    sign_set_payload,
)

DEST_ID = "33333333-3333-4333-8333-333333333333"
FROM_DEST_ID = "44444444-4444-4444-8444-444444444444"
SUB_ID = "11111111-1111-4111-8111-111111111111"
CASE_ID = "22222222-2222-4222-8222-222222222222"
ATT_ID = "36a6f99b-b251-40b3-b20f-d32af8108351"


@pytest.fixture(scope="module")
def rsa_4096_enc_pair() -> tuple[dict[str, Any], dict[str, Any]]:
    return generate_test_rsa_jwk(
        "sub-test-enc-kid",
        key_ops=("wrapKey",),
        alg="RSA-OAEP-256",
        size=4096,
    )


@pytest.fixture(scope="module")
def rsa_4096_sig_pair() -> tuple[dict[str, Any], dict[str, Any]]:
    return generate_test_rsa_jwk(
        "sub-test-sig-kid",
        use="sig",
        alg="PS512",
        size=4096,
    )


class _FakeResponse:
    def __init__(self, status_code: int, body: Any = None, text: str = ""):
        self.status_code = status_code
        self._body = body
        self.text = text or (json.dumps(body) if body is not None else "")

    def raise_for_status(self) -> None:
        if self.status_code >= 400:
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


def _decode_jws_header(compact_jws: str) -> dict[str, Any]:
    header_b64 = compact_jws.split(".")[0]
    padded = header_b64 + "=" * (-len(header_b64) % 4)
    return json.loads(base64.urlsafe_b64decode(padded))


def test_subscriber_pipeline_has_zero_django_imports():
    tree = ast.parse(
        Path("src/kivp_adapter/subscriber_pipeline.py").read_text(encoding="utf-8")
    )
    imported_modules: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported_modules.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported_modules.add(node.module)
    assert not any(mod == "django" or mod.startswith("django.") for mod in imported_modules)


def test_extract_jwe_auth_tag_from_real_4096_jwe_and_rejects_malformed(rsa_4096_enc_pair):
    pub_enc, _ = rsa_4096_enc_pair
    compact = encrypt_jwe(b'{"payload":"auth-tag-check"}', pub_enc, content_type="application/json")
    expected_tag = compact.split(".")[4]

    assert extract_jwe_auth_tag(compact) == expected_tag
    assert extract_jwe_auth_tag(f"  {compact}\n") == expected_tag

    for invalid in (
        "",
        "only.three.parts",
        "a.b.c.d.",
        ".b.c.d.e",
        "a.b.c.d.e.f",
        "a.b.c.d.invalid tag!",
    ):
        with pytest.raises(ValueError):
            extract_jwe_auth_tag(invalid)


def test_build_accept_set_payload_conforms_to_set_1_2_2_schema():
    full_payload = build_accept_set_payload(
        destination_id=DEST_ID,
        submission_id=SUB_ID,
        case_id=CASE_ID,
        metadata_auth_tag="meta-tag-1",
        data_auth_tag="data-tag-2",
        attachment_auth_tags={ATT_ID: "att-tag-3"},
        iat=1733500100,
        jti="55555555-5555-4555-8555-555555555555",
    )
    assert full_payload == {
        "$schema": SET_PAYLOAD_SCHEMA_URI,
        "jti": "55555555-5555-4555-8555-555555555555",
        "iss": DEST_ID,
        "iat": 1733500100,
        "sub": f"submission:{SUB_ID}",
        "txn": f"case:{CASE_ID}",
        "events": {
            ACCEPT_SUBMISSION_EVENT_URI: {
                "authenticationTags": {
                    "metadata": "meta-tag-1",
                    "data": "data-tag-2",
                    "attachments": {ATT_ID: "att-tag-3"},
                }
            }
        },
    }

    metadata_only = build_accept_set_payload(
        destination_id=DEST_ID,
        submission_id=SUB_ID,
        case_id=CASE_ID,
        metadata_auth_tag="meta-tag-only",
        data_auth_tag=None,
        attachment_auth_tags={},
        iat=1733500101,
    )
    auth_tags = metadata_only["events"][ACCEPT_SUBMISSION_EVENT_URI]["authenticationTags"]
    assert auth_tags == {"metadata": "meta-tag-only"}
    assert "data" not in auth_tags
    assert "attachments" not in auth_tags


def test_build_reject_set_payload_validates_problem_uri_and_instance():
    valid_payload = build_reject_set_payload(
        destination_id=DEST_ID,
        submission_id=SUB_ID,
        case_id=CASE_ID,
        problem_type=REJECT_PROBLEM_TYPES[3][0],
        title="SHA-512 hash mismatch",
        detail="Attachment digest did not match metadata.",
        instance=f"attachment:{ATT_ID}",
        iat=1733500200,
        jti="66666666-6666-4666-8666-666666666666",
    )
    assert valid_payload == {
        "$schema": SET_PAYLOAD_SCHEMA_URI,
        "jti": "66666666-6666-4666-8666-666666666666",
        "iss": DEST_ID,
        "iat": 1733500200,
        "sub": f"submission:{SUB_ID}",
        "txn": f"case:{CASE_ID}",
        "events": {
            REJECT_SUBMISSION_EVENT_URI: {
                "problems": [
                    {
                        "type": "https://schema.fitko.de/fit-connect/events/problems/hash-mismatch",
                        "title": "SHA-512 hash mismatch",
                        "detail": "Attachment digest did not match metadata.",
                        "instance": f"attachment:{ATT_ID}",
                    }
                ]
            }
        },
    }

    enum_instance_payload = build_reject_set_payload(
        destination_id=DEST_ID,
        submission_id=SUB_ID,
        case_id=CASE_ID,
        problem_type=REJECT_PROBLEM_TYPES[0][0],
        title="Invalid data schema",
        instance=ProblemInstance.DATA,
        iat=1733500201,
    )
    problem = enum_instance_payload["events"][REJECT_SUBMISSION_EVENT_URI]["problems"][0]
    assert problem["instance"] == "data"
    assert "detail" not in problem

    for bad_type in (
        "https://evil.example.com/problems/hash-mismatch",
        "https://schema.fitko.de/fit-connect/events/problems/Invalid_Case",
        "https://schema.fitko.de/fit-connect/events/problems/",
    ):
        with pytest.raises(ValueError, match="problem type URI"):
            build_reject_set_payload(
                destination_id=DEST_ID,
                submission_id=SUB_ID,
                case_id=CASE_ID,
                problem_type=bad_type,
                title="Bad type",
            )

    for bad_instance in (
        "unknown-instance",
        "attachment:not-a-uuid",
        "attachment:11111111-1111-1111-8111-111111111111",
    ):
        with pytest.raises(ValueError, match="problem instance"):
            build_reject_set_payload(
                destination_id=DEST_ID,
                submission_id=SUB_ID,
                case_id=CASE_ID,
                problem_type=REJECT_PROBLEM_TYPES[0][0],
                title="Bad instance",
                instance=bad_instance,
            )


def test_sign_set_payload_uses_ps512_and_secevent_jwt_header(rsa_4096_sig_pair):
    pub_sig, priv_sig = rsa_4096_sig_pair
    payload = build_accept_set_payload(
        destination_id=DEST_ID,
        submission_id=SUB_ID,
        case_id=CASE_ID,
        metadata_auth_tag="meta-tag",
        data_auth_tag="data-tag",
        iat=1733500300,
    )

    compact_jws = sign_set_payload(payload, priv_sig)
    header = _decode_jws_header(compact_jws)
    assert header["alg"] == "PS512"
    assert header["typ"] == "secevent+jwt"
    assert header["kid"] == "sub-test-sig-kid"

    verified_bytes = verify_jws_ps512(compact_jws, pub_sig)
    assert json.loads(verified_bytes.decode("utf-8")) == payload


def test_list_inbox_submissions_returns_pickup_summaries():
    cfg = FitConnectConfig(client_id="cid", client_secret="csec")
    session = _RecordingSession([
        _FakeResponse(200, {"access_token": "tok-inbox", "token_type": "Bearer", "expires_in": 600}),
        _FakeResponse(
            200,
            {
                "count": 2,
                "offset": 0,
                "totalCount": 2,
                "submissions": [
                    {
                        "destinationId": DEST_ID,
                        "submissionId": SUB_ID,
                        "caseId": CASE_ID,
                        "publicService": {
                            "identifier": "urn:de:fim:leika:leistung:99015004037000",
                            "name": "Schwerbehindertenausweis",
                        },
                    },
                    {
                        "destinationId": DEST_ID,
                        "submissionId": "77777777-7777-4777-8777-777777777777",
                        "caseId": "88888888-8888-4888-8888-888888888888",
                    },
                ],
            },
        ),
    ])

    items = list_inbox_submissions(cfg, destination_id=DEST_ID, session=session)
    assert items == (
        PickupSubmissionSummary(
            submission_id=SUB_ID,
            case_id=CASE_ID,
            destination_id=DEST_ID,
            public_service_identifier="urn:de:fim:leika:leistung:99015004037000",
            public_service_name="Schwerbehindertenausweis",
        ),
        PickupSubmissionSummary(
            submission_id="77777777-7777-4777-8777-777777777777",
            case_id="88888888-8888-4888-8888-888888888888",
            destination_id=DEST_ID,
            public_service_identifier=None,
            public_service_name=None,
        ),
    )
    assert session.calls[1]["url"].endswith("/v3/submissions")
    assert session.calls[1]["params"] == {
        "limit": 50,
        "offset": 0,
        "destinationId": DEST_ID,
    }


def test_list_submissions_for_pickup_and_send_case_event_raise_on_http_error():
    cfg = FitConnectConfig(client_id="cid", client_secret="csec")
    fail_list_session = _RecordingSession([
        _FakeResponse(403, {"title": "Forbidden"}, text='{"title":"Forbidden"}')
    ])
    with pytest.raises(requests.HTTPError, match="HTTP 403"):
        list_submissions_for_pickup(cfg, "tok", session=fail_list_session)  # type: ignore[arg-type]

    fail_event_session = _RecordingSession([
        _FakeResponse(409, {"title": "Conflict"}, text='{"title":"Conflict"}')
    ])
    with pytest.raises(requests.HTTPError, match="HTTP 409"):
        send_case_event(cfg, "tok", CASE_ID, "a.b.c", session=fail_event_session)  # type: ignore[arg-type]


def test_fetch_and_decrypt_submission_verifies_sha512_and_detects_tampering(rsa_4096_enc_pair):
    pub_enc, priv_enc = rsa_4096_enc_pair
    fachdaten_obj = {"G00000000855V1.0.0": {"F00000000013V1.5.0": "Musterfrau"}}
    data_bytes = json.dumps(fachdaten_obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    pdf_bytes = b"%PDF-1.7 valid-bescheid-content"

    metadata = build_submission_metadata(
        data_bytes=data_bytes,
        schema_uri="https://schema.fitko.de/fim/s00000000138_1.2.0.schema.json",
        attachments=(
            AttachmentMetaInput(
                attachment_id=ATT_ID,
                mime_type="application/pdf",
                raw_bytes=pdf_bytes,
                filename="bescheid.pdf",
                description="Feststellungsbescheid",
            ),
        ),
        sender_reference="KIVP-SUB-TEST-1",
    )
    meta_bytes = json.dumps(metadata, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

    enc_meta = encrypt_jwe(meta_bytes, pub_enc, content_type="application/json")
    enc_data = encrypt_jwe(data_bytes, pub_enc, content_type="application/json")
    enc_att = encrypt_jwe(pdf_bytes, pub_enc, content_type="application/pdf")

    submission_body = {
        "submissionId": SUB_ID,
        "caseId": CASE_ID,
        "destinationId": DEST_ID,
        "fromDestinationId": FROM_DEST_ID,
        "region": "DE110000000000",
        "publicService": {
            "identifier": "urn:de:fim:leika:leistung:99015004037000",
            "name": "Schwerbehindertenausweis",
        },
        "attachments": [ATT_ID],
        "encryptedMetadata": enc_meta,
        "encryptedData": enc_data,
    }

    cfg = FitConnectConfig(client_id="cid", client_secret="csec")
    good_session = _RecordingSession([
        _FakeResponse(200, {"access_token": "tok-sub", "token_type": "Bearer", "expires_in": 600}),
        _FakeResponse(200, submission_body),
        _FakeResponse(200, text=enc_att),
    ])

    decrypted = fetch_and_decrypt_submission(
        cfg,
        SUB_ID,
        decryption_private_jwk=priv_enc,
        session=good_session,
    )
    assert decrypted.submission_id == SUB_ID
    assert decrypted.case_id == CASE_ID
    assert decrypted.destination_id == DEST_ID
    assert decrypted.from_destination_id == FROM_DEST_ID
    assert decrypted.metadata == metadata
    assert decrypted.metadata_errors == ()
    assert decrypted.data_json == fachdaten_obj
    assert decrypted.data_sha512_matches is True
    assert decrypted.metadata_auth_tag == extract_jwe_auth_tag(enc_meta)
    assert decrypted.data_auth_tag == extract_jwe_auth_tag(enc_data)
    assert decrypted.integrity_errors == ()
    assert len(decrypted.attachments) == 1
    att = decrypted.attachments[0]
    assert att.attachment_id == ATT_ID
    assert att.filename == "bescheid.pdf"
    assert att.mime_type == "application/pdf"
    assert att.size_bytes == len(pdf_bytes)
    assert att.actual_sha512 == sha512_hex(pdf_bytes)
    assert att.expected_sha512 == sha512_hex(pdf_bytes)
    assert att.hash_matches is True
    assert att.auth_tag == extract_jwe_auth_tag(enc_att)

    tampered_data_jwe = encrypt_jwe(
        b'{"G00000000855V1.0.0":{"F00000000013V1.5.0":"Tampered"}}',
        pub_enc,
        content_type="application/json",
    )
    tampered_att_jwe = encrypt_jwe(
        b"%PDF-1.7 tampered-bytes",
        pub_enc,
        content_type="application/pdf",
    )
    tampered_session = _RecordingSession([
        _FakeResponse(200, {"access_token": "tok-sub", "token_type": "Bearer", "expires_in": 600}),
        _FakeResponse(200, {**submission_body, "encryptedData": tampered_data_jwe}),
        _FakeResponse(200, text=tampered_att_jwe),
    ])

    tampered = fetch_and_decrypt_submission(
        cfg,
        SUB_ID,
        decryption_private_jwk=priv_enc,
        session=tampered_session,
    )
    assert tampered.data_sha512_matches is False
    assert tampered.attachments[0].hash_matches is False
    assert any(err.startswith("data: SHA-512 mismatch") for err in tampered.integrity_errors)
    assert any(
        err.startswith(f"attachment({ATT_ID}): SHA-512 mismatch")
        for err in tampered.integrity_errors
    )


def test_acknowledge_submission_sends_verifiable_ps512_accept_and_reject_sets(rsa_4096_sig_pair):
    pub_sig, priv_sig = rsa_4096_sig_pair
    cfg = FitConnectConfig(client_id="cid", client_secret="csec")

    accept_session = _RecordingSession([
        _FakeResponse(200, {"access_token": "tok-ack", "token_type": "Bearer", "expires_in": 600}),
        _FakeResponse(204),
    ])
    accept_result = acknowledge_submission(
        cfg,
        decision=SetDecision.ACCEPT,
        destination_id=DEST_ID,
        submission_id=SUB_ID,
        case_id=CASE_ID,
        signing_private_jwk=priv_sig,
        metadata_auth_tag="meta-tag-abc",
        data_auth_tag="data-tag-def",
        attachment_auth_tags={ATT_ID: "att-tag-ghi"},
        session=accept_session,
    )
    assert accept_result.decision is SetDecision.ACCEPT
    assert accept_result.event_type_uri == ACCEPT_SUBMISSION_EVENT_URI
    assert accept_result.submission_id == SUB_ID
    assert accept_result.case_id == CASE_ID

    post_call = accept_session.calls[1]
    assert post_call["method"] == "POST"
    assert post_call["url"].endswith(f"/v3/cases/{CASE_ID}/events")
    assert post_call["headers"]["Content-Type"] == "application/jose"
    assert post_call["headers"]["Authorization"] == "Bearer tok-ack"

    sent_accept_jws = post_call["data"].decode("ascii")
    assert _decode_jws_header(sent_accept_jws)["typ"] == "secevent+jwt"
    verified_accept = json.loads(verify_jws_ps512(sent_accept_jws, pub_sig).decode("utf-8"))
    assert verified_accept == accept_result.set_payload
    assert verified_accept["events"][ACCEPT_SUBMISSION_EVENT_URI]["authenticationTags"] == {
        "metadata": "meta-tag-abc",
        "data": "data-tag-def",
        "attachments": {ATT_ID: "att-tag-ghi"},
    }

    reject_session = _RecordingSession([
        _FakeResponse(200, {"access_token": "tok-rej", "token_type": "Bearer", "expires_in": 600}),
        _FakeResponse(204),
    ])
    reject_result = acknowledge_submission(
        cfg,
        decision=SetDecision.REJECT,
        destination_id=DEST_ID,
        submission_id=SUB_ID,
        case_id=CASE_ID,
        signing_private_jwk=priv_sig,
        problem_type=REJECT_PROBLEM_TYPES[3][0],
        problem_detail="SHA-512 check failed for attachment.",
        problem_instance=f"attachment:{ATT_ID}",
        session=reject_session,
    )
    assert reject_result.decision is SetDecision.REJECT
    assert reject_result.event_type_uri == REJECT_SUBMISSION_EVENT_URI

    reject_call = reject_session.calls[1]
    assert reject_call["url"].endswith(f"/v3/cases/{CASE_ID}/events")
    assert reject_call["headers"]["Content-Type"] == "application/jose"

    sent_reject_jws = reject_call["data"].decode("ascii")
    assert _decode_jws_header(sent_reject_jws)["typ"] == "secevent+jwt"
    verified_reject = json.loads(verify_jws_ps512(sent_reject_jws, pub_sig).decode("utf-8"))
    assert verified_reject == reject_result.set_payload
    assert verified_reject["events"][REJECT_SUBMISSION_EVENT_URI]["problems"] == [
        {
            "type": REJECT_PROBLEM_TYPES[3][0],
            "title": "SHA-512 hash mismatch",
            "detail": "SHA-512 check failed for attachment.",
            "instance": f"attachment:{ATT_ID}",
        }
    ]


def test_fetch_submission_envelope_returns_authoritative_ids():
    cfg = FitConnectConfig(client_id="cid", client_secret="csec")
    session = _RecordingSession([
        _FakeResponse(200, {"access_token": "tok-env", "token_type": "Bearer", "expires_in": 600}),
        _FakeResponse(
            200,
            {
                "submissionId": SUB_ID,
                "caseId": CASE_ID,
                "destinationId": DEST_ID,
            },
        ),
    ])
    envelope = fetch_submission_envelope(cfg, SUB_ID, session=session)
    assert envelope.submission_id == SUB_ID
    assert envelope.case_id == CASE_ID
    assert envelope.destination_id == DEST_ID
