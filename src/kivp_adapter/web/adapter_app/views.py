"""Function-based views rendering SSR templates backed by pure adapter logic."""
from __future__ import annotations

import datetime as dt
import json
import mimetypes
import os
import uuid
from dataclasses import asdict
from pathlib import Path
from typing import Any, Mapping

import requests
from django.db import connection
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from kivp_adapter.fit_connect import FitConnectConfig, config_from_env
from kivp_adapter.mapping import parse_mapping_spec
from kivp_adapter.submission_pipeline import (
    AttachmentSlot,
    ParsedSetEvent,
    SubmissionMode,
    UploadedAttachment,
    attachment_slots_for_spec,
    execute_submission,
    fetch_submission_live_events,
    prepare_submission,
    redact_secrets,
)
from kivp_adapter.subscriber_pipeline import (
    DecryptedSubmission,
    ProblemInstance,
    REJECT_PROBLEM_TYPES,
    SetDecision,
    acknowledge_submission,
    fetch_and_decrypt_submission,
    fetch_submission_envelope,
    list_inbox_submissions,
)
from kivp_adapter.web.adapter_app.models import (
    CanonicalSchema,
    MappingConfig,
    SubmissionRecord,
    SubmissionStatus,
)
from kivp_adapter.web.settings import REPO_ROOT

DEFAULT_REGION = "DE110000000000"
DEFAULT_ENC_PRIVATE_JWK_FILENAME = "fit-connect-test-enc.priv.jwk"
DEFAULT_SIG_PRIVATE_JWK_FILENAME = "fit-connect-test-sig.priv.jwk"

DEFAULT_DRY_RUN_INPUT: dict[str, Any] = {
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


def _resolve_jwk_path(
    env_var: str,
    default_filename: str,
    environ: Mapping[str, str],
) -> Path:
    raw = environ.get(env_var, "").strip()
    if not raw:
        return Path(REPO_ROOT) / default_filename
    candidate = Path(raw)
    return candidate if candidate.is_absolute() else Path(REPO_ROOT) / candidate


def _jwk_secret_values(jwk_obj: Mapping[str, Any] | None) -> tuple[str, ...]:
    if not isinstance(jwk_obj, Mapping):
        return ()
    return tuple(
        str(jwk_obj[field])
        for field in ("d", "p", "q", "dp", "dq", "qi", "k")
        if isinstance(jwk_obj.get(field), str) and jwk_obj[field]
    )


def _load_private_jwk(path: Path, label: str) -> dict[str, Any]:
    if not path.is_file():
        raise FileNotFoundError(f"{label} private JWK file not found ({path.name}).")
    try:
        loaded = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Failed to read {label} private JWK file ({path.name}).") from exc
    if not isinstance(loaded, dict) or not loaded.get("kty"):
        raise ValueError(f"Invalid {label} private JWK structure in {path.name}.")
    return loaded


def _format_view_error(
    exc: Exception,
    *secrets: str | None,
) -> str:
    base = str(exc)
    if isinstance(exc, requests.HTTPError) and exc.response is not None:
        body = (getattr(exc.response, "text", "") or "").strip()
        if body and body[:120] not in base:
            base = f"{base} | {body[:300]}"
    return redact_secrets(base, secrets)


def _subscriber_key_paths(environ: Mapping[str, str]) -> tuple[Path, Path]:
    return (
        _resolve_jwk_path(
            "FIT_CONNECT_ENC_PRIVATE_JWK_PATH",
            DEFAULT_ENC_PRIVATE_JWK_FILENAME,
            environ,
        ),
        _resolve_jwk_path(
            "FIT_CONNECT_SIG_PRIVATE_JWK_PATH",
            DEFAULT_SIG_PRIVATE_JWK_FILENAME,
            environ,
        ),
    )


def _subscriber_detail_context(
    submission_id: str,
    *,
    enc_jwk_path: Path,
    sig_jwk_path: Path,
    submission: DecryptedSubmission | None = None,
    detail_error: str | None = None,
    ack_error: str | None = None,
    local_record: SubmissionRecord | None = None,
) -> dict[str, Any]:
    pretty_data: str | None = None
    pretty_metadata: str | None = None
    if submission is not None:
        pretty_data = (
            json.dumps(submission.data_json, indent=2, ensure_ascii=False)
            if submission.data_json is not None
            else submission.data_raw_text
        )
        pretty_metadata = json.dumps(dict(submission.metadata), indent=2, ensure_ascii=False)

    return {
        "submission_id": submission_id,
        "submission": submission,
        "detail_error": detail_error,
        "ack_error": ack_error,
        "pretty_data": pretty_data,
        "pretty_metadata": pretty_metadata,
        "reject_problem_types": REJECT_PROBLEM_TYPES,
        "problem_instances": tuple(inst.value for inst in ProblemInstance),
        "enc_jwk_present": enc_jwk_path.is_file(),
        "sig_jwk_present": sig_jwk_path.is_file(),
        "enc_jwk_name": enc_jwk_path.name,
        "sig_jwk_name": sig_jwk_path.name,
        "local_record": local_record,
    }


def _fit_connect_readiness(
    fc_cfg: FitConnectConfig,
    environ: Mapping[str, str],
) -> dict[str, Any]:
    from_dest = environ.get("FIT_CONNECT_FROM_DESTINATION_ID", "").strip()
    target_dest = environ.get("FIT_CONNECT_DESTINATION_ID", "").strip()
    missing: list[str] = []
    if not fc_cfg.client_id:
        missing.append("FIT_CONNECT_CLIENT_ID")
    if not fc_cfg.client_secret:
        missing.append("FIT_CONNECT_CLIENT_SECRET")
    if not from_dest:
        missing.append("FIT_CONNECT_FROM_DESTINATION_ID")
    if not target_dest:
        missing.append("FIT_CONNECT_DESTINATION_ID")
    elif fc_cfg.client_id and target_dest == fc_cfg.client_id:
        missing.append("FIT_CONNECT_DESTINATION_ID must differ from FIT_CONNECT_CLIENT_ID")

    return {
        "fit_connect_configured": bool(fc_cfg.client_id and fc_cfg.client_secret),
        "fit_connect_live_ready": not missing,
        "fit_connect_missing": tuple(missing),
        "fit_connect_from_destination_id": from_dest,
        "fit_connect_destination_id": target_dest,
    }


def _resolve_mime_type(content_type: str | None, filename: str) -> str:
    cleaned = (content_type or "").split(";")[0].strip()
    if cleaned and "/" in cleaned:
        return cleaned
    guessed, _ = mimetypes.guess_type(filename)
    return guessed or "application/octet-stream"


def _extract_uploaded_attachments(
    slots: tuple[AttachmentSlot, ...],
    files: Mapping[str, Any],
) -> tuple[UploadedAttachment, ...]:
    uploads: list[UploadedAttachment] = []
    for slot in slots:
        uploaded = files.get(f"file__{slot.rule_id}")
        if uploaded is None:
            continue
        uploads.append(
            UploadedAttachment(
                source_path=slot.source_path,
                filename=uploaded.name,
                mime_type=_resolve_mime_type(getattr(uploaded, "content_type", None), uploaded.name),
                raw_bytes=uploaded.read(),
                attachment_id=str(uuid.uuid4()),
                override_attachment_id=True,
            )
        )
    return tuple(uploads)


def _parse_submission_mode(raw_mode: str | None) -> SubmissionMode:
    try:
        return SubmissionMode((raw_mode or "").strip())
    except ValueError:
        return SubmissionMode.DRY_RUN


def _status_badge_class(status: str) -> str:
    if status in {SubmissionStatus.VALIDATED, SubmissionStatus.SUBMITTED_TEST}:
        return "badge-ok"
    if status == SubmissionStatus.WASM_ESCALATED:
        return "badge-warn"
    if status in {SubmissionStatus.VALIDATION_FAILED, SubmissionStatus.FAILED}:
        return "badge-err"
    return ""


def _format_event(event: ParsedSetEvent) -> dict[str, Any]:
    issued_at_utc = (
        dt.datetime.fromtimestamp(event.iat, tz=dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        if event.iat is not None
        else None
    )
    return {
        "event_types": event.event_types,
        "iat": event.iat,
        "issued_at_utc": issued_at_utc,
        "iss": event.iss,
        "sub": event.sub,
        "jti": event.jti,
    }


def _submission_detail_context(
    record: SubmissionRecord,
    *,
    live_events: tuple[ParsedSetEvent, ...] = (),
    poll_error: str | None = None,
    polled: bool = False,
) -> dict[str, Any]:
    return {
        "record": record,
        "status_badge_class": _status_badge_class(record.status),
        "pretty_canonical": json.dumps(record.canonical_input, indent=2, ensure_ascii=False),
        "pretty_mapped": json.dumps(record.mapped_payload, indent=2, ensure_ascii=False),
        "pretty_metadata": json.dumps(record.fit_connect_metadata, indent=2, ensure_ascii=False),
        "pretty_escalations": (
            json.dumps(record.wasm_escalations, indent=2, ensure_ascii=False)
            if record.wasm_escalations
            else None
        ),
        "live_events": [_format_event(ev) for ev in live_events],
        "poll_error": poll_error,
        "polled": polled,
    }


def health(request: HttpRequest) -> JsonResponse:
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
        row = cursor.fetchone()
    return JsonResponse(
        {
            "status": "ok" if row == (1,) else "error",
            "database": connection.vendor,
        }
    )


def dashboard(request: HttpRequest) -> HttpResponse:
    fc_cfg = config_from_env()
    readiness = _fit_connect_readiness(fc_cfg, os.environ)
    context = {
        "schema_count": CanonicalSchema.objects.count(),
        "xdf2_count": CanonicalSchema.objects.filter(xdf_version="2.0").count(),
        "xdf3_count": CanonicalSchema.objects.filter(xdf_version="3.0.0").count(),
        "mappings": list(MappingConfig.objects.select_related("target_schema").all()),
        "recent_submissions": list(
            SubmissionRecord.objects.select_related("mapping")[:10]
        ),
        "fit_connect_submission_url": fc_cfg.submission_api_url,
        **readiness,
    }
    return render(request, "dashboard.html", context)


def schema_list(request: HttpRequest) -> HttpResponse:
    xdf_filter = request.GET.get("xdf", "").strip()
    query = request.GET.get("q", "").strip()
    qs = CanonicalSchema.objects.all()
    if xdf_filter in {"2.0", "3.0.0"}:
        qs = qs.filter(xdf_version=xdf_filter)
    if query:
        qs = qs.filter(name__icontains=query) | qs.filter(schema_id__icontains=query)
    return render(
        request,
        "schema_list.html",
        {
            "schemas": list(qs[:200]),
            "xdf_filter": xdf_filter,
            "query": query,
        },
    )


def schema_detail(request: HttpRequest, schema_pk) -> HttpResponse:
    schema = get_object_or_404(CanonicalSchema, pk=schema_pk)
    pretty_schema = json.dumps(schema.hybrid_json_schema, indent=2, ensure_ascii=False)
    return render(
        request,
        "schema_detail.html",
        {
            "schema": schema,
            "mappings": list(schema.mappings.all()),
            "pretty_schema": pretty_schema,
        },
    )


def mapping_dry_run(request: HttpRequest, mapping_pk) -> HttpResponse:
    mapping = get_object_or_404(
        MappingConfig.objects.select_related("target_schema"),
        pk=mapping_pk,
    )
    spec = parse_mapping_spec(mapping.spec_json)
    slots = attachment_slots_for_spec(spec)
    fc_cfg = config_from_env()
    readiness = _fit_connect_readiness(fc_cfg, os.environ)

    raw_input = json.dumps(DEFAULT_DRY_RUN_INPUT, indent=2, ensure_ascii=False)
    region = DEFAULT_REGION
    destination_id = readiness["fit_connect_destination_id"]
    record: SubmissionRecord | None = None
    parse_error: str | None = None

    if request.method == "POST":
        raw_input = request.POST.get("canonical_json", raw_input)
        region = request.POST.get("region", DEFAULT_REGION).strip()
        destination_id = request.POST.get("destination_id", destination_id).strip()
        mode = _parse_submission_mode(request.POST.get("mode"))

        try:
            canonical_data = json.loads(raw_input)
            if not isinstance(canonical_data, dict):
                raise ValueError("Canonical payload must be a JSON object")
        except (json.JSONDecodeError, ValueError) as exc:
            parse_error = str(exc)
        else:
            uploads = _extract_uploaded_attachments(slots, request.FILES)
            sender_ref = (
                f"LIVE-TEST-{mapping.name}"
                if mode is SubmissionMode.LIVE_TEST
                else f"DRYRUN-{mapping.name}"
            )
            prepared = prepare_submission(
                spec,
                canonical_data,
                target_schema=mapping.target_schema.hybrid_json_schema,
                uploaded_files=uploads,
                mode=mode,
                sender_reference=sender_ref,
            )
            outcome = execute_submission(
                prepared,
                mode=mode,
                config=fc_cfg,
                from_destination_id=readiness["fit_connect_from_destination_id"] or None,
                destination_id=destination_id or None,
                region=region or None,
                sender_reference=sender_ref,
            )
            persisted_errors = list(outcome.prepared.all_errors)
            if outcome.error_message:
                persisted_errors.append(outcome.error_message)

            record = SubmissionRecord.objects.create(
                mapping=mapping,
                status=outcome.status,
                canonical_input=dict(outcome.prepared.canonical_input),
                mapped_payload=dict(outcome.prepared.mapped.payload),
                fit_connect_metadata=dict(outcome.prepared.metadata),
                validation_errors=persisted_errors,
                wasm_escalations=[asdict(esc) for esc in outcome.prepared.mapped.escalations],
                fit_connect_submission_id=(
                    outcome.receipt.submission_id if outcome.receipt else None
                ),
                fit_connect_case_id=(
                    outcome.receipt.case_id if outcome.receipt else None
                ),
            )
            if outcome.status == SubmissionStatus.SUBMITTED_TEST:
                # Post/Redirect/Get prevents duplicate live submissions on browser refresh.
                return redirect("submission_detail", submission_pk=record.id)

    context = {
        "mapping": mapping,
        "attachment_slots": slots,
        "raw_input": raw_input,
        "region": region,
        "destination_id": destination_id,
        "parse_error": parse_error,
        "record": record,
        "status_badge_class": _status_badge_class(record.status) if record else "",
        "pretty_mapped": (
            json.dumps(record.mapped_payload, indent=2, ensure_ascii=False) if record else None
        ),
        "pretty_metadata": (
            json.dumps(record.fit_connect_metadata, indent=2, ensure_ascii=False) if record else None
        ),
        **readiness,
    }
    return render(request, "mapping_dry_run.html", context)


def submission_detail(request: HttpRequest, submission_pk) -> HttpResponse:
    record = get_object_or_404(
        SubmissionRecord.objects.select_related("mapping", "mapping__target_schema"),
        pk=submission_pk,
    )
    return render(request, "submission_detail.html", _submission_detail_context(record))


@require_POST
def submission_poll_events(request: HttpRequest, submission_pk) -> HttpResponse:
    record = get_object_or_404(
        SubmissionRecord.objects.select_related("mapping", "mapping__target_schema"),
        pk=submission_pk,
    )
    if not record.fit_connect_submission_id:
        return render(
            request,
            "submission_detail.html",
            _submission_detail_context(
                record,
                poll_error="This submission record has no FIT-Connect submission ID.",
                polled=True,
            ),
        )

    fc_cfg = config_from_env()
    try:
        events = fetch_submission_live_events(
            fc_cfg,
            str(record.fit_connect_submission_id),
        )
    except Exception as exc:
        return render(
            request,
            "submission_detail.html",
            _submission_detail_context(
                record,
                poll_error=redact_secrets(str(exc), (fc_cfg.client_secret,)),
                polled=True,
            ),
        )

    return render(
        request,
        "submission_detail.html",
        _submission_detail_context(
            record,
            live_events=events,
            polled=True,
        ),
    )


def subscriber_inbox(request: HttpRequest) -> HttpResponse:
    fc_cfg = config_from_env()
    readiness = _fit_connect_readiness(fc_cfg, os.environ)
    enc_jwk_path, sig_jwk_path = _subscriber_key_paths(os.environ)
    target_dest = readiness["fit_connect_destination_id"] or None

    submissions = ()
    inbox_error: str | None = None
    try:
        submissions = list_inbox_submissions(fc_cfg, destination_id=target_dest)
    except Exception as exc:
        inbox_error = _format_view_error(exc, fc_cfg.client_secret)

    return render(
        request,
        "subscriber_inbox.html",
        {
            "submissions": submissions,
            "inbox_error": inbox_error,
            "fit_connect_submission_url": fc_cfg.submission_api_url,
            "enc_jwk_present": enc_jwk_path.is_file(),
            "sig_jwk_present": sig_jwk_path.is_file(),
            "enc_jwk_name": enc_jwk_path.name,
            "sig_jwk_name": sig_jwk_path.name,
            **readiness,
        },
    )


def subscriber_submission_detail(request: HttpRequest, submission_id) -> HttpResponse:
    submission_id_str = str(submission_id)
    fc_cfg = config_from_env()
    enc_jwk_path, sig_jwk_path = _subscriber_key_paths(os.environ)
    local_record = SubmissionRecord.objects.filter(
        fit_connect_submission_id=submission_id
    ).first()

    submission: DecryptedSubmission | None = None
    detail_error: str | None = None
    enc_jwk: dict[str, Any] | None = None
    try:
        enc_jwk = _load_private_jwk(enc_jwk_path, "Encryption")
        submission = fetch_and_decrypt_submission(
            fc_cfg,
            submission_id_str,
            decryption_private_jwk=enc_jwk,
        )
    except Exception as exc:
        detail_error = _format_view_error(
            exc,
            fc_cfg.client_secret,
            *_jwk_secret_values(enc_jwk),
        )

    return render(
        request,
        "subscriber_detail.html",
        _subscriber_detail_context(
            submission_id_str,
            enc_jwk_path=enc_jwk_path,
            sig_jwk_path=sig_jwk_path,
            submission=submission,
            detail_error=detail_error,
            local_record=local_record,
        ),
    )


@require_POST
def subscriber_submission_ack(request: HttpRequest, submission_id) -> HttpResponse:
    submission_id_str = str(submission_id)
    fc_cfg = config_from_env()
    enc_jwk_path, sig_jwk_path = _subscriber_key_paths(os.environ)
    local_record = SubmissionRecord.objects.filter(
        fit_connect_submission_id=submission_id
    ).first()

    raw_decision = request.POST.get("decision", "").strip()
    try:
        decision = SetDecision(raw_decision)
    except ValueError:
        return render(
            request,
            "subscriber_detail.html",
            _subscriber_detail_context(
                submission_id_str,
                enc_jwk_path=enc_jwk_path,
                sig_jwk_path=sig_jwk_path,
                ack_error="Invalid acknowledgement decision. Expected 'accept' or 'reject'.",
                local_record=local_record,
            ),
        )

    enc_jwk: dict[str, Any] | None = None
    sig_jwk: dict[str, Any] | None = None
    decrypted: DecryptedSubmission | None = None
    try:
        sig_jwk = _load_private_jwk(sig_jwk_path, "Signing")
        if decision is SetDecision.ACCEPT:
            enc_jwk = _load_private_jwk(enc_jwk_path, "Encryption")
            decrypted = fetch_and_decrypt_submission(
                fc_cfg,
                submission_id_str,
                decryption_private_jwk=enc_jwk,
            )
            if decrypted.integrity_errors:
                return render(
                    request,
                    "subscriber_detail.html",
                    _subscriber_detail_context(
                        submission_id_str,
                        enc_jwk_path=enc_jwk_path,
                        sig_jwk_path=sig_jwk_path,
                        submission=decrypted,
                        ack_error=(
                            "Cannot send accept-submission while integrity checks fail. "
                            "Review the errors below or send reject-submission."
                        ),
                        local_record=local_record,
                    ),
                )
            attachment_auth_tags = {
                att.attachment_id: att.auth_tag for att in decrypted.attachments
            }
            ack_result = acknowledge_submission(
                fc_cfg,
                decision=SetDecision.ACCEPT,
                destination_id=decrypted.destination_id,
                submission_id=decrypted.submission_id,
                case_id=decrypted.case_id,
                signing_private_jwk=sig_jwk,
                metadata_auth_tag=decrypted.metadata_auth_tag,
                data_auth_tag=decrypted.data_auth_tag,
                attachment_auth_tags=attachment_auth_tags or None,
            )
        else:
            problem_type = request.POST.get("problem_type", "").strip()
            problem_title = request.POST.get("problem_title", "").strip() or None
            problem_detail = request.POST.get("problem_detail", "").strip() or None
            problem_instance = (
                request.POST.get("problem_instance", ProblemInstance.SUBMISSION.value).strip()
                or ProblemInstance.SUBMISSION.value
            )
            envelope = fetch_submission_envelope(fc_cfg, submission_id_str)
            ack_result = acknowledge_submission(
                fc_cfg,
                decision=SetDecision.REJECT,
                destination_id=envelope.destination_id,
                submission_id=envelope.submission_id,
                case_id=envelope.case_id,
                signing_private_jwk=sig_jwk,
                problem_type=problem_type,
                problem_title=problem_title,
                problem_detail=problem_detail,
                problem_instance=problem_instance,
            )
    except Exception as exc:
        return render(
            request,
            "subscriber_detail.html",
            _subscriber_detail_context(
                submission_id_str,
                enc_jwk_path=enc_jwk_path,
                sig_jwk_path=sig_jwk_path,
                submission=decrypted,
                ack_error=_format_view_error(
                    exc,
                    fc_cfg.client_secret,
                    *_jwk_secret_values(enc_jwk),
                    *_jwk_secret_values(sig_jwk),
                ),
                local_record=local_record,
            ),
        )

    issued_at_utc = dt.datetime.fromtimestamp(
        ack_result.iat,
        tz=dt.timezone.utc,
    ).strftime("%Y-%m-%d %H:%M:%S UTC")

    return render(
        request,
        "subscriber_ack_result.html",
        {
            "ack_result": ack_result,
            "issued_at_utc": issued_at_utc,
            "pretty_set_payload": json.dumps(
                dict(ack_result.set_payload),
                indent=2,
                ensure_ascii=False,
            ),
            "local_record": local_record,
        },
    )
