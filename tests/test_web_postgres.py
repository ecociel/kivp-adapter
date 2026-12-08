"""Live PostgreSQL integration tests for the Django vertical slice."""
from __future__ import annotations

import json
from pathlib import Path

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.db import connection
from django.urls import reverse

from kivp_adapter.fit_connect import (
    PickupSubmissionSummary,
    SubmissionReceipt,
    sha512_hex,
)
from kivp_adapter.submission_pipeline import ExecutionOutcome, ParsedSetEvent, SubmissionMode
from kivp_adapter.subscriber_pipeline import (
    ACCEPT_SUBMISSION_EVENT_URI,
    REJECT_PROBLEM_TYPES,
    REJECT_SUBMISSION_EVENT_URI,
    DecryptedAttachment,
    DecryptedSubmission,
    SetAckResult,
    SetDecision,
    SubmissionEnvelope,
)
from kivp_adapter.web.adapter_app import views
from kivp_adapter.web.adapter_app.models import (
    CanonicalSchema,
    MappingConfig,
    SubmissionRecord,
    SubmissionStatus,
)
from kivp_adapter.web.adapter_app.views import DEFAULT_DRY_RUN_INPUT


def _seed_schwb_mapping() -> MappingConfig:
    call_command(
        "import_fim_schemas",
        schemas_dir=Path("fim-schemas"),
        mappings_dir=Path("mappings"),
        only="S00000000138_1.2.0",
    )
    return MappingConfig.objects.get(name="schwerbehindertenausweis_xdf3")


@pytest.mark.django_db
def test_database_backend_is_live_postgresql():
    assert connection.vendor == "postgresql"
    with connection.cursor() as cursor:
        cursor.execute("SELECT version()")
        version_text = cursor.fetchone()[0]
    assert "PostgreSQL" in version_text


@pytest.mark.django_db
def test_import_command_and_ssr_views_end_to_end(client):
    mapping = _seed_schwb_mapping()

    assert CanonicalSchema.objects.count() == 1
    assert MappingConfig.objects.count() == 1

    # Re-running the import must be idempotent.
    _seed_schwb_mapping()
    assert CanonicalSchema.objects.count() == 1
    assert MappingConfig.objects.count() == 1

    health_resp = client.get(reverse("health"))
    assert health_resp.status_code == 200
    assert health_resp.json() == {"status": "ok", "database": "postgresql"}

    dash_resp = client.get(reverse("dashboard"))
    assert dash_resp.status_code == 200
    assert "schwerbehindertenausweis_xdf3" in dash_resp.content.decode()

    schema = CanonicalSchema.objects.get(schema_id="S00000000138")
    detail_resp = client.get(reverse("schema_detail", args=[schema.id]))
    assert detail_resp.status_code == 200
    assert "F00000000013V1.5.0" in detail_resp.content.decode()

    post_resp = client.post(
        reverse("mapping_dry_run", args=[mapping.id]),
        data={"canonical_json": json.dumps(DEFAULT_DRY_RUN_INPUT)},
    )
    assert post_resp.status_code == 200

    record = SubmissionRecord.objects.get()
    assert record.status == SubmissionStatus.VALIDATED
    assert record.validation_errors == []
    assert record.mapped_payload["G00000000855V1.0.0"]["F00000000013V1.5.0"] == "Musterfrau"
    assert record.fit_connect_metadata["contentStructure"]["data"]["hash"]["type"] == "sha512"


@pytest.mark.django_db
def test_multipart_file_upload_persists_real_sha512_in_postgres(client):
    mapping = _seed_schwb_mapping()
    pdf_bytes = b"%PDF-1.7 real-uploaded-file-for-django-multipart-test"
    uploaded = SimpleUploadedFile(
        "bescheid_real.pdf",
        pdf_bytes,
        content_type="application/pdf",
    )

    resp = client.post(
        reverse("mapping_dry_run", args=[mapping.id]),
        data={
            "canonical_json": json.dumps(DEFAULT_DRY_RUN_INPUT),
            "mode": SubmissionMode.DRY_RUN.value,
            "file__determination_notice_files": uploaded,
        },
    )
    assert resp.status_code == 200

    record = SubmissionRecord.objects.get()
    assert record.status == SubmissionStatus.VALIDATED
    assert record.validation_errors == []
    attachments = record.fit_connect_metadata["contentStructure"]["attachments"]
    assert len(attachments) == 1
    assert attachments[0]["attachmentId"] != DEFAULT_DRY_RUN_INPUT["attachments"]["feststellungsbescheid"]["attachment_id"]
    assert attachments[0]["filename"] == "bescheid_real.pdf"
    assert attachments[0]["hash"]["content"] == sha512_hex(pdf_bytes)
    assert attachments[0]["hash"]["content"] != sha512_hex(b"")


@pytest.mark.django_db
def test_live_mode_post_redirects_and_event_log_polling_renders_events(client, monkeypatch):
    mapping = _seed_schwb_mapping()
    pdf_bytes = b"%PDF-1.7 live-mode-upload-bytes"
    submission_uuid = "11111111-1111-4111-8111-111111111111"
    case_uuid = "22222222-2222-4222-8222-222222222222"
    target_dest_uuid = "33333333-3333-4333-8333-333333333333"
    from_dest_uuid = "44444444-4444-4444-8444-444444444444"

    captured_calls: list[dict] = []

    def fake_execute_submission(prepared, **kwargs):
        captured_calls.append({"prepared": prepared, **kwargs})
        return ExecutionOutcome(
            status=SubmissionStatus.SUBMITTED_TEST,
            prepared=prepared,
            receipt=SubmissionReceipt(
                submission_id=submission_uuid,
                case_id=case_uuid,
                destination_id=target_dest_uuid,
                from_destination_id=from_dest_uuid,
                attachment_ids=tuple(a.attachment_id for a in prepared.attachment_inputs),
            ),
        )

    monkeypatch.setattr(views, "execute_submission", fake_execute_submission)

    uploaded = SimpleUploadedFile(
        "bescheid_live.pdf",
        pdf_bytes,
        content_type="application/pdf",
    )
    post_resp = client.post(
        reverse("mapping_dry_run", args=[mapping.id]),
        data={
            "canonical_json": json.dumps(DEFAULT_DRY_RUN_INPUT),
            "mode": SubmissionMode.LIVE_TEST.value,
            "region": "DE110000000000",
            "destination_id": target_dest_uuid,
            "file__determination_notice_files": uploaded,
        },
    )

    assert post_resp.status_code == 302
    record = SubmissionRecord.objects.get()
    assert post_resp["Location"] == reverse("submission_detail", args=[record.id])
    assert record.status == SubmissionStatus.SUBMITTED_TEST
    assert str(record.fit_connect_submission_id) == submission_uuid
    assert str(record.fit_connect_case_id) == case_uuid
    assert len(captured_calls) == 1
    assert captured_calls[0]["mode"] is SubmissionMode.LIVE_TEST
    assert captured_calls[0]["destination_id"] == target_dest_uuid

    dash_resp = client.get(reverse("dashboard"))
    assert dash_resp.status_code == 200
    dash_html = dash_resp.content.decode()
    assert reverse("submission_detail", args=[record.id]) in dash_html
    assert submission_uuid in dash_html

    detail_url = reverse("submission_detail", args=[record.id])
    detail_resp = client.get(detail_url)
    assert detail_resp.status_code == 200
    detail_html = detail_resp.content.decode()
    assert submission_uuid in detail_html
    assert case_uuid in detail_html
    assert reverse("submission_poll_events", args=[record.id]) in detail_html

    poll_url = reverse("submission_poll_events", args=[record.id])
    assert client.get(poll_url).status_code == 405

    monkeypatch.setattr(
        views,
        "fetch_submission_live_events",
        lambda config, sub_id: (
            ParsedSetEvent(
                event_types=("https://schema.fitko.de/fit-connect/events/create-submission",),
                iat=1733500000,
                iss="https://test.fit-connect.fitko.dev",
                sub=f"submission:{sub_id}",
                jti="event-jti-1",
            ),
            ParsedSetEvent(
                event_types=("https://schema.fitko.de/fit-connect/events/submit-submission",),
                iat=1733500010,
                iss="https://test.fit-connect.fitko.dev",
                sub=f"submission:{sub_id}",
                jti="event-jti-2",
            ),
        ),
    )

    poll_resp = client.post(poll_url)
    assert poll_resp.status_code == 200
    poll_html = poll_resp.content.decode()
    assert "https://schema.fitko.de/fit-connect/events/create-submission" in poll_html
    assert "https://schema.fitko.de/fit-connect/events/submit-submission" in poll_html
    assert "event-jti-1" in poll_html
    assert "event-jti-2" in poll_html


@pytest.mark.django_db
def test_subscriber_inbox_decrypt_and_accept_reject_views(client, monkeypatch, tmp_path):
    submission_uuid = "11111111-1111-4111-8111-111111111111"
    case_uuid = "22222222-2222-4222-8222-222222222222"
    dest_uuid = "33333333-3333-4333-8333-333333333333"
    from_dest_uuid = "44444444-4444-4444-8444-444444444444"
    att_uuid = "36a6f99b-b251-40b3-b20f-d32af8108351"

    enc_jwk_file = tmp_path / "enc.priv.jwk"
    sig_jwk_file = tmp_path / "sig.priv.jwk"
    enc_jwk_file.write_text(
        json.dumps({"kty": "RSA", "kid": "enc-kid-1", "d": "super-secret-enc-d"}),
        encoding="utf-8",
    )
    sig_jwk_file.write_text(
        json.dumps({"kty": "RSA", "kid": "sig-kid-1", "d": "super-secret-sig-d"}),
        encoding="utf-8",
    )
    monkeypatch.setenv("FIT_CONNECT_ENC_PRIVATE_JWK_PATH", str(enc_jwk_file))
    monkeypatch.setenv("FIT_CONNECT_SIG_PRIVATE_JWK_PATH", str(sig_jwk_file))
    monkeypatch.setenv("FIT_CONNECT_DESTINATION_ID", dest_uuid)

    monkeypatch.setattr(
        views,
        "list_inbox_submissions",
        lambda config, destination_id=None: (
            PickupSubmissionSummary(
                submission_id=submission_uuid,
                case_id=case_uuid,
                destination_id=dest_uuid,
                public_service_identifier="urn:de:fim:leika:leistung:99015004037000",
                public_service_name="Schwerbehindertenausweis",
            ),
        ),
    )

    inbox_resp = client.get(reverse("subscriber_inbox"))
    assert inbox_resp.status_code == 200
    inbox_html = inbox_resp.content.decode()
    assert submission_uuid in inbox_html
    assert case_uuid in inbox_html
    assert "Schwerbehindertenausweis" in inbox_html
    assert reverse("subscriber_submission_detail", args=[submission_uuid]) in inbox_html
    assert "super-secret-enc-d" not in inbox_html
    assert "super-secret-sig-d" not in inbox_html

    decrypted_fixture = DecryptedSubmission(
        submission_id=submission_uuid,
        case_id=case_uuid,
        destination_id=dest_uuid,
        from_destination_id=from_dest_uuid,
        public_service_identifier="urn:de:fim:leika:leistung:99015004037000",
        public_service_name="Schwerbehindertenausweis",
        region="DE110000000000",
        metadata={"$schema": "https://schema.fitko.de/fit-connect/metadata/3.0.0/metadata.schema.json"},
        metadata_errors=(),
        data_json={"G00000000855V1.0.0": {"F00000000013V1.5.0": "Musterfrau"}},
        data_raw_text='{"G00000000855V1.0.0":{"F00000000013V1.5.0":"Musterfrau"}}',
        data_sha512_matches=True,
        metadata_auth_tag="meta-tag-1",
        data_auth_tag="data-tag-2",
        attachments=(
            DecryptedAttachment(
                attachment_id=att_uuid,
                filename="bescheid.pdf",
                mime_type="application/pdf",
                purpose="attachment",
                description="Feststellungsbescheid",
                size_bytes=512,
                actual_sha512="a" * 128,
                expected_sha512="a" * 128,
                hash_matches=True,
                auth_tag="att-tag-3",
            ),
        ),
        integrity_errors=(),
    )

    monkeypatch.setattr(
        views,
        "fetch_and_decrypt_submission",
        lambda config, sub_id, decryption_private_jwk: decrypted_fixture,
    )

    detail_url = reverse("subscriber_submission_detail", args=[submission_uuid])
    detail_resp = client.get(detail_url)
    assert detail_resp.status_code == 200
    detail_html = detail_resp.content.decode()
    assert "Musterfrau" in detail_html
    assert "SHA-512 OK" in detail_html
    assert "bescheid.pdf" in detail_html
    assert "super-secret-enc-d" not in detail_html
    assert "super-secret-sig-d" not in detail_html

    ack_url = reverse("subscriber_submission_ack", args=[submission_uuid])
    assert client.get(ack_url).status_code == 405

    captured_ack_calls: list[dict] = []

    def fake_acknowledge(config, **kwargs):
        captured_ack_calls.append(kwargs)
        decision = kwargs["decision"]
        event_uri = (
            ACCEPT_SUBMISSION_EVENT_URI
            if decision is SetDecision.ACCEPT
            else REJECT_SUBMISSION_EVENT_URI
        )
        return SetAckResult(
            decision=decision,
            submission_id=kwargs["submission_id"],
            case_id=kwargs["case_id"],
            jti="99999999-9999-4999-8999-999999999999",
            event_type_uri=event_uri,
            iat=1733500900,
            set_payload={"jti": "99999999-9999-4999-8999-999999999999", "events": {event_uri: {}}},
        )

    monkeypatch.setattr(views, "acknowledge_submission", fake_acknowledge)

    accept_resp = client.post(ack_url, data={"decision": "accept"})
    assert accept_resp.status_code == 200
    accept_html = accept_resp.content.decode()
    assert ACCEPT_SUBMISSION_EVENT_URI in accept_html
    assert "99999999-9999-4999-8999-999999999999" in accept_html
    assert captured_ack_calls[0]["decision"] is SetDecision.ACCEPT
    assert captured_ack_calls[0]["metadata_auth_tag"] == "meta-tag-1"
    assert captured_ack_calls[0]["data_auth_tag"] == "data-tag-2"
    assert captured_ack_calls[0]["attachment_auth_tags"] == {att_uuid: "att-tag-3"}

    monkeypatch.setattr(
        views,
        "fetch_submission_envelope",
        lambda config, sub_id: SubmissionEnvelope(
            submission_id=submission_uuid,
            case_id=case_uuid,
            destination_id=dest_uuid,
        ),
    )

    reject_resp = client.post(
        ack_url,
        data={
            "decision": "reject",
            "problem_type": REJECT_PROBLEM_TYPES[3][0],
            "problem_title": "SHA-512 hash mismatch",
            "problem_detail": "Attachment digest failed.",
            "problem_instance": f"attachment:{att_uuid}",
        },
    )
    assert reject_resp.status_code == 200
    reject_html = reject_resp.content.decode()
    assert REJECT_SUBMISSION_EVENT_URI in reject_html
    assert captured_ack_calls[1]["decision"] is SetDecision.REJECT
    assert captured_ack_calls[1]["problem_type"] == REJECT_PROBLEM_TYPES[3][0]
    assert captured_ack_calls[1]["problem_instance"] == f"attachment:{att_uuid}"
    assert "super-secret-sig-d" not in reject_html

    corrupted_fixture = DecryptedSubmission(
        submission_id=submission_uuid,
        case_id=case_uuid,
        destination_id=dest_uuid,
        from_destination_id=from_dest_uuid,
        public_service_identifier="urn:de:fim:leika:leistung:99015004037000",
        public_service_name="Schwerbehindertenausweis",
        region="DE110000000000",
        metadata={},
        metadata_errors=("contentStructure: missing",),
        data_json=None,
        data_raw_text=None,
        data_sha512_matches=False,
        metadata_auth_tag="meta-tag-1",
        data_auth_tag=None,
        attachments=(),
        integrity_errors=("data: SHA-512 mismatch",),
    )
    monkeypatch.setattr(
        views,
        "fetch_and_decrypt_submission",
        lambda config, sub_id, decryption_private_jwk: corrupted_fixture,
    )
    blocked_resp = client.post(ack_url, data={"decision": "accept"})
    assert blocked_resp.status_code == 200
    blocked_html = blocked_resp.content.decode()
    assert "Cannot send accept-submission while integrity checks fail" in blocked_html
    assert len(captured_ack_calls) == 2
