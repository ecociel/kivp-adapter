"""Tests for the TEST-only FIT-Connect v3 REST and JOSE client."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from kivp_adapter.fit_connect import (
    FIT_CONNECT_TEST_CONFIG,
    AttachmentMetaInput,
    FitConnectConfig,
    ProductionEnvironmentBlockedError,
    SubmissionAttachmentInput,
    build_submission_metadata,
    decrypt_jwe,
    encrypt_jwe,
    fetch_oauth_token,
    find_routes,
    generate_test_rsa_jwk,
    submit_encrypted_submission,
    validate_encryption_jwk,
    validate_fit_connect_metadata,
    verify_callback_hmac,
    verify_jws_ps512,
)
from kivp_adapter.fit_connect.crypto import sign_jws_ps512
from kivp_adapter.mapping import apply_mapping, load_mapping_spec
from kivp_adapter.parse_xdf import parse_xdf_file
from kivp_adapter.schema_gen import generate_hybrid_json_schema


@pytest.fixture(scope="module")
def rsa_4096_enc_pair() -> tuple[dict[str, Any], dict[str, Any]]:
    return generate_test_rsa_jwk("test-enc-kid-1", key_ops=("wrapKey",), alg="RSA-OAEP-256", size=4096)


@pytest.fixture(scope="module")
def rsa_4096_sig_pair() -> tuple[dict[str, Any], dict[str, Any]]:
    return generate_test_rsa_jwk("test-sig-kid-1", use="sig", alg="PS512", size=4096)


def test_production_urls_and_remote_http_are_structurally_blocked():
    for bad_url in (
        "https://prod.fit-connect.fitko.net/submission-api",
        "https://auth-prod.fit-connect.fitko.net/token",
        "https://routing-api-prod.fit-connect.fitko.net",
        "https://evil.example.com/submission-api",
        "http://test.fit-connect.fitko.dev/submission-api",
    ):
        with pytest.raises(ProductionEnvironmentBlockedError):
            FitConnectConfig(submission_api_url=bad_url)

    assert FIT_CONNECT_TEST_CONFIG.submission_api_url == "https://test.fit-connect.fitko.dev/submission-api"


def test_real_openapi_jwk_wrapkey_example_encrypts_and_verify_key_ops_is_rejected():
    import yaml

    spec = yaml.safe_load(
        Path("docs/reference/openapi/fit-connect/submission-api_latest-v3.yaml").read_text(encoding="utf-8")
    )
    real_wrap_jwk = spec["components"]["examples"]["jwk-wrapKey"]["value"]
    assert real_wrap_jwk["key_ops"] == ["wrapKey"]
    assert "use" not in real_wrap_jwk

    validate_encryption_jwk(real_wrap_jwk)
    compact = encrypt_jwe(b'{"check":"real-fitko-jwk"}', real_wrap_jwk, content_type="application/json")
    assert len(compact) >= 776

    verify_only = {**real_wrap_jwk, "key_ops": ["verify"]}
    verify_only.pop("alg", None)
    with pytest.raises(ValueError, match="wrapKey"):
        validate_encryption_jwk(verify_only)


def test_jwe_rejects_short_rsa_keys_and_roundtrips_4096_bit(rsa_4096_enc_pair):
    pub_4096, priv_4096 = rsa_4096_enc_pair
    pub_2048, _ = generate_test_rsa_jwk("weak-key", size=2048)

    with pytest.raises(ValueError, match=">= 4096"):
        validate_encryption_jwk(pub_2048)

    plaintext = b'{"hello":"fit-connect"}'
    compact = encrypt_jwe(plaintext, pub_4096, content_type="application/json")
    assert len(compact) >= 776
    assert len(compact.split(".")) == 5
    assert decrypt_jwe(compact, priv_4096) == plaintext


def test_jws_ps512_and_callback_hmac_verification(rsa_4096_sig_pair):
    pub_sig, priv_sig = rsa_4096_sig_pair
    payload = b'{"destinationId":"3fa85f64-5717-4562-b3fc-2c963f66afa6"}'
    token = sign_jws_ps512(payload, priv_sig)
    assert verify_jws_ps512(token, pub_sig) == payload

    import hashlib
    import hmac

    raw_body = b'{"submissionId":"abc"}'
    ts = "1733310000"
    secret = "callback-secret-test"
    good_sig = hmac.new(secret.encode(), f"{ts}.".encode() + raw_body, hashlib.sha512).hexdigest()
    assert verify_callback_hmac(raw_body, ts, good_sig, secret)
    assert not verify_callback_hmac(raw_body, ts, "0" * 128, secret)


def test_built_metadata_validates_against_reference_v3_schema():
    data_bytes = b'{"G00000000855V1.0.0":{}}'
    att_bytes = b"%PDF-1.4 sample"
    meta = build_submission_metadata(
        data_bytes=data_bytes,
        schema_uri="https://schema.fitko.de/fim/s00000000138_1.2.0.schema.json",
        attachments=(
            AttachmentMetaInput(
                attachment_id="36a6f99b-b251-40b3-b20f-d32af8108351",
                mime_type="application/pdf",
                raw_bytes=att_bytes,
                filename="bescheid.pdf",
                description="Bescheid",
            ),
        ),
        sender_reference="KIVP-TEST-001",
        application_date="2026-12-04",
    )

    errors = validate_fit_connect_metadata(meta)
    assert errors == ()
    assert meta["contentStructure"]["data"]["hash"]["type"] == "sha512"
    assert len(meta["contentStructure"]["data"]["hash"]["content"]) == 128


class _FakeResponse:
    def __init__(self, status_code: int, body: Any = None):
        self.status_code = status_code
        self._body = body

    def raise_for_status(self) -> None:
        if self.status_code >= 400:
            raise RuntimeError(f"HTTP {self.status_code}")

    def json(self) -> Any:
        return self._body


class _RecordingSession:
    def __init__(self, responses: list[_FakeResponse]):
        self._responses = list(responses)
        self.calls: list[dict[str, Any]] = []

    def post(self, url: str, **kwargs: Any) -> _FakeResponse:
        self.calls.append({"method": "POST", "url": url, **kwargs})
        return self._responses.pop(0)

    def put(self, url: str, **kwargs: Any) -> _FakeResponse:
        self.calls.append({"method": "PUT", "url": url, **kwargs})
        return self._responses.pop(0)

    def get(self, url: str, **kwargs: Any) -> _FakeResponse:
        self.calls.append({"method": "GET", "url": url, **kwargs})
        return self._responses.pop(0)


def test_end_to_end_mapping_to_encrypted_v3_submission_roundtrip(rsa_4096_enc_pair):
    pub_jwk, priv_jwk = rsa_4096_enc_pair
    spec = load_mapping_spec(Path("mappings/schwerbehindertenausweis_s00000000138.yaml"))
    schema = generate_hybrid_json_schema(parse_xdf_file(Path("fim-schemas/S00000000138_1.2.0/xdf.xml")))

    canonical = {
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
        "application": {"is_proxy": False},
        "attachments": {
            "feststellungsbescheid": {
                "attachment_id": "36a6f99b-b251-40b3-b20f-d32af8108351",
                "filename": "bescheid.pdf",
                "mime_type": "application/pdf",
            }
        },
    }
    mapped = apply_mapping(spec, canonical, target_schema=schema)
    assert mapped.is_valid

    data_bytes = json.dumps(mapped.payload, ensure_ascii=False).encode("utf-8")
    pdf_bytes = b"%PDF-1.4 fake-bescheid"
    session = _RecordingSession([
        _FakeResponse(
            201,
            {
                "submissionId": "11111111-1111-4111-8111-111111111111",
                "caseId": "22222222-2222-4222-8222-222222222222",
                "destinationId": "33333333-3333-4333-8333-333333333333",
                "fromDestinationId": "44444444-4444-4444-8444-444444444444",
                "attachments": [],
                "publicService": {"identifier": spec.public_service_urn, "name": spec.public_service_name},
            },
        ),
        _FakeResponse(204),
        _FakeResponse(200, {"submissionId": "11111111-1111-4111-8111-111111111111"}),
    ])

    receipt = submit_encrypted_submission(
        FIT_CONNECT_TEST_CONFIG,
        "test-token",
        from_destination_id="44444444-4444-4444-8444-444444444444",
        destination_id="33333333-3333-4333-8333-333333333333",
        public_service_urn=spec.public_service_urn,
        public_service_name=spec.public_service_name,
        region="DE110000000000",
        data_bytes=data_bytes,
        schema_uri="urn:kivp:fim:schema:S00000000138:1.2.0",
        destination_jwk=pub_jwk,
        attachments=(
            SubmissionAttachmentInput(
                attachment_id="36a6f99b-b251-40b3-b20f-d32af8108351",
                mime_type="application/pdf",
                raw_bytes=pdf_bytes,
                filename="bescheid.pdf",
                description="Bescheid",
            ),
        ),
        session=session,  # type: ignore[arg-type]
    )

    assert receipt.submission_id == "11111111-1111-4111-8111-111111111111"
    assert len(session.calls) == 3
    assert session.calls[0]["method"] == "POST"
    assert session.calls[0]["url"].endswith("/v3/submissions")
    assert session.calls[1]["method"] == "PUT"
    assert "/attachments/36a6f99b-b251-40b3-b20f-d32af8108351" in session.calls[1]["url"]
    assert decrypt_jwe(session.calls[1]["data"].decode("ascii"), priv_jwk) == pdf_bytes

    submit_body = session.calls[2]["json"]
    decrypted_meta = json.loads(decrypt_jwe(submit_body["encryptedMetadata"], priv_jwk))
    decrypted_data = json.loads(decrypt_jwe(submit_body["encryptedData"], priv_jwk))
    assert validate_fit_connect_metadata(decrypted_meta) == ()
    assert decrypted_data == mapped.payload


def test_oauth_uses_client_secret_post_and_routing_v2_requests():
    cfg = FitConnectConfig(client_id="cid", client_secret="csec")
    session = _RecordingSession([
        _FakeResponse(200, {"access_token": "tok123", "token_type": "Bearer", "expires_in": 1800}),
        _FakeResponse(
            200,
            {
                "count": 1,
                "offset": 0,
                "routes": [
                    {
                        "destinationId": "33333333-3333-4333-8333-333333333333",
                        "destinationName": "Testamt",
                    }
                ],
            },
        ),
    ])
    tok = fetch_oauth_token(cfg, session=session)  # type: ignore[arg-type]
    assert tok.access_token == "tok123"
    assert "auth" not in session.calls[0]
    assert session.calls[0]["data"] == {
        "grant_type": "client_credentials",
        "client_id": "cid",
        "client_secret": "csec",
    }

    routes = find_routes(cfg, leika_key="99015004037000", ars="110000000000", session=session)  # type: ignore[arg-type]
    assert len(routes) == 1
    assert routes[0].destination_id == "33333333-3333-4333-8333-333333333333"
    assert session.calls[1]["url"].endswith("/v2/routes")


def test_generate_test_rsa_jwk_with_x5c_passes_validation_and_encrypts():
    pub, priv = generate_test_rsa_jwk(
        "test-x5c-kid-1",
        key_ops=("wrapKey",),
        alg="RSA-OAEP-256",
        include_x5c=True,
    )
    assert isinstance(pub.get("x5c"), list) and len(pub["x5c"]) == 1
    validate_encryption_jwk(pub)
    compact = encrypt_jwe(b'{"x5c":"ok"}', pub, content_type="application/json")
    assert decrypt_jwe(compact, priv) == b'{"x5c":"ok"}'

    sig_pub, sig_priv = generate_test_rsa_jwk(
        "test-x5c-sig-1",
        key_ops=("verify",),
        alg="PS512",
        include_x5c=True,
    )
    assert sig_pub["key_ops"] == ["verify"]
    assert sig_priv["key_ops"] == ["sign"]
    signed = sign_jws_ps512(b'{"set":"ok"}', sig_priv, extra_headers={"typ": "secevent+jwt"})
    assert verify_jws_ps512(signed, sig_pub) == b'{"set":"ok"}'


def test_oauth_rejects_destination_signature_jwt_in_client_secret(rsa_4096_sig_pair):
    _, priv_sig = rsa_4096_sig_pair
    dest_sig = sign_jws_ps512(
        json.dumps({
            "iss": "https://test.fit-connect.fitko.dev",
            "destinationId": "33333333-3333-4333-8333-333333333333",
            "submissionHost": "test.fit-connect.fitko.dev",
            "services": [],
        }).encode("utf-8"),
        priv_sig,
    )
    cfg = FitConnectConfig(
        client_id="33333333-3333-4333-8333-333333333333",
        client_secret=dest_sig,
    )
    with pytest.raises(ValueError, match="DestinationSignature"):
        fetch_oauth_token(cfg)
