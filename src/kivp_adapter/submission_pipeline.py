"""Pure functional submission preparation, FIT-Connect TEST execution, and event decoding."""
from __future__ import annotations

import base64
import copy
import json
import uuid
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Mapping, Sequence

import requests

from kivp_adapter.fit_connect import (
    AttachmentMetaInput,
    FitConnectConfig,
    SubmissionAttachmentInput,
    SubmissionReceipt,
    build_submission_metadata,
    fetch_oauth_token,
    get_destination_key,
    get_destination_public,
    get_submission_events,
    submit_encrypted_submission,
    validate_fit_connect_metadata,
)
from kivp_adapter.mapping import MappingResult, MappingSpec, TransformKind, apply_mapping


class SubmissionMode(Enum):
    DRY_RUN = "dry_run"
    LIVE_TEST = "live_test"


@dataclass(frozen=True)
class AttachmentSlot:
    rule_id: str
    source_path: str
    description: str
    required: bool


@dataclass(frozen=True)
class UploadedAttachment:
    source_path: str
    filename: str
    mime_type: str
    raw_bytes: bytes
    attachment_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    override_attachment_id: bool = False

    def __post_init__(self) -> None:
        if not self.source_path.strip():
            raise ValueError("UploadedAttachment source_path must not be empty")
        uuid.UUID(self.attachment_id)


@dataclass(frozen=True)
class PreparedSubmission:
    canonical_input: Mapping[str, Any]
    mapped: MappingResult
    data_bytes: bytes
    schema_uri: str
    metadata: Mapping[str, Any]
    attachment_inputs: tuple[SubmissionAttachmentInput, ...]
    all_errors: tuple[str, ...]
    public_service_urn: str = ""
    public_service_name: str = ""

    @property
    def is_ready_to_send(self) -> bool:
        return not self.all_errors and not self.mapped.escalations


@dataclass(frozen=True)
class ExecutionOutcome:
    status: str
    prepared: PreparedSubmission
    receipt: SubmissionReceipt | None = None
    error_message: str | None = None


@dataclass(frozen=True)
class ParsedSetEvent:
    event_types: tuple[str, ...]
    iat: int | None
    iss: str | None
    sub: str | None
    jti: str | None


def redact_secrets(message: str, secrets: Sequence[str | None]) -> str:
    sanitized = message
    for secret in secrets:
        if secret and secret in sanitized:
            sanitized = sanitized.replace(secret, "[REDACTED]")
    return sanitized


def _format_exception(exc: Exception, secrets: Sequence[str | None]) -> str:
    base = str(exc)
    if isinstance(exc, requests.HTTPError) and exc.response is not None:
        body = (exc.response.text or "").strip()
        if body and body[:120] not in base:
            base = f"{base} | {body[:300]}"
    return redact_secrets(base, secrets)


def _is_valid_uuid(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        uuid.UUID(value)
    except (ValueError, TypeError, AttributeError):
        return False
    return True


def _get_nested(data: Mapping[str, Any], segments: tuple[str, ...]) -> tuple[bool, Any]:
    current: Any = data
    for segment in segments:
        if isinstance(current, Mapping) and segment in current:
            current = current[segment]
        else:
            return False, None
    return True, current


def _set_nested(target: dict[str, Any], segments: tuple[str, ...], value: Any) -> None:
    cursor = target
    for segment in segments[:-1]:
        existing = cursor.get(segment)
        if not isinstance(existing, dict):
            existing = {}
            cursor[segment] = existing
        cursor = existing
    cursor[segments[-1]] = value


def attachment_slots_for_spec(spec: MappingSpec) -> tuple[AttachmentSlot, ...]:
    return tuple(
        AttachmentSlot(
            rule_id=rule.rule_id,
            source_path=".".join(rule.source or ()),
            description=rule.attachment_description or rule.rule_id,
            required=rule.required,
        )
        for rule in spec.rules
        if rule.kind is TransformKind.ATTACHMENT and rule.source
    )


def merge_uploaded_attachments(
    canonical_payload: Mapping[str, Any],
    uploads: Sequence[UploadedAttachment],
) -> tuple[dict[str, Any], dict[str, bytes]]:
    merged: dict[str, Any] = copy.deepcopy(dict(canonical_payload))
    bytes_by_attachment_id: dict[str, bytes] = {}

    for upload in uploads:
        segments = tuple(part for part in upload.source_path.split(".") if part)
        if not segments:
            raise ValueError(f"Invalid attachment source_path: {upload.source_path!r}")

        found, existing = _get_nested(merged, segments)
        if (
            found
            and isinstance(existing, Mapping)
            and not upload.override_attachment_id
            and _is_valid_uuid(existing.get("attachment_id"))
        ):
            resolved_id = str(existing["attachment_id"])
            entry: dict[str, Any] = dict(existing)
        else:
            resolved_id = upload.attachment_id
            entry = dict(existing) if found and isinstance(existing, Mapping) else {}

        entry["attachment_id"] = resolved_id
        entry["filename"] = upload.filename
        entry["mime_type"] = upload.mime_type
        _set_nested(merged, segments, entry)
        bytes_by_attachment_id[resolved_id] = upload.raw_bytes

    return merged, bytes_by_attachment_id


def default_schema_uri(spec: MappingSpec) -> str:
    return f"https://schema.fitko.de/fim/{spec.target_schema_id.lower()}_{spec.target_schema_version}.schema.json"


def prepare_submission(
    spec: MappingSpec,
    canonical_payload: Mapping[str, Any],
    *,
    target_schema: Mapping[str, Any],
    uploaded_files: Sequence[UploadedAttachment] = (),
    mode: SubmissionMode = SubmissionMode.DRY_RUN,
    schema_uri: str | None = None,
    sender_reference: str | None = None,
    application_date: str | None = None,
) -> PreparedSubmission:
    merged_input, bytes_by_attachment_id = merge_uploaded_attachments(
        canonical_payload,
        uploaded_files,
    )
    mapped = apply_mapping(spec, merged_input, target_schema=target_schema)

    attachment_inputs: list[SubmissionAttachmentInput] = []
    attachment_meta_inputs: list[AttachmentMetaInput] = []
    attachment_errors: list[str] = []

    for att in mapped.attachments:
        raw = bytes_by_attachment_id.get(att.attachment_id)
        if raw is None or len(raw) == 0:
            if mode is SubmissionMode.LIVE_TEST:
                attachment_errors.append(
                    f"attachment({att.filename}): file upload is required for live FIT-Connect TEST submission"
                )
            effective_bytes = b""
        else:
            effective_bytes = raw

        attachment_inputs.append(
            SubmissionAttachmentInput(
                attachment_id=att.attachment_id,
                mime_type=att.mime_type,
                raw_bytes=effective_bytes,
                purpose=att.purpose,
                filename=att.filename,
                description=att.description,
            )
        )
        attachment_meta_inputs.append(
            AttachmentMetaInput(
                attachment_id=att.attachment_id,
                mime_type=att.mime_type,
                raw_bytes=effective_bytes,
                purpose=att.purpose,
                filename=att.filename,
                description=att.description,
            )
        )

    data_bytes = json.dumps(mapped.payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    resolved_schema_uri = schema_uri or default_schema_uri(spec)
    metadata = build_submission_metadata(
        data_bytes=data_bytes,
        schema_uri=resolved_schema_uri,
        attachments=tuple(attachment_meta_inputs),
        sender_reference=sender_reference,
        application_date=application_date,
    )
    meta_errors = validate_fit_connect_metadata(metadata)
    all_errors = (
        *mapped.validation_errors,
        *attachment_errors,
        *(f"metadata: {err}" for err in meta_errors),
    )

    return PreparedSubmission(
        canonical_input=merged_input,
        mapped=mapped,
        data_bytes=data_bytes,
        schema_uri=resolved_schema_uri,
        metadata=metadata,
        attachment_inputs=tuple(attachment_inputs),
        all_errors=all_errors,
        public_service_urn=spec.public_service_urn,
        public_service_name=spec.public_service_name,
    )


def execute_submission(
    prepared: PreparedSubmission,
    *,
    mode: SubmissionMode,
    config: FitConnectConfig,
    from_destination_id: str | None = None,
    destination_id: str | None = None,
    region: str | None = "DE110000000000",
    sender_reference: str | None = None,
    application_date: str | None = None,
    session: Any = None,
) -> ExecutionOutcome:
    if prepared.all_errors:
        return ExecutionOutcome(status="validation_failed", prepared=prepared)
    if prepared.mapped.escalations:
        return ExecutionOutcome(status="wasm_escalated", prepared=prepared)
    if mode is SubmissionMode.DRY_RUN:
        return ExecutionOutcome(status="validated", prepared=prepared)

    if not config.client_id or not config.client_secret:
        return ExecutionOutcome(
            status="failed",
            prepared=prepared,
            error_message="FIT_CONNECT_CLIENT_ID and FIT_CONNECT_CLIENT_SECRET are required for live FIT-Connect TEST submission.",
        )

    from_dest = (from_destination_id or "").strip()
    target_dest = (destination_id or "").strip()
    if not from_dest:
        return ExecutionOutcome(
            status="failed",
            prepared=prepared,
            error_message="FIT_CONNECT_FROM_DESTINATION_ID is required for live FIT-Connect TEST submission.",
        )
    if not target_dest:
        return ExecutionOutcome(
            status="failed",
            prepared=prepared,
            error_message="FIT_CONNECT_DESTINATION_ID is required for live FIT-Connect TEST submission.",
        )
    if target_dest == config.client_id:
        return ExecutionOutcome(
            status="failed",
            prepared=prepared,
            error_message="destination_id matches FIT_CONNECT_CLIENT_ID. Provide a Type-A receiver Destination UUID instead.",
        )
    if not prepared.public_service_urn or not prepared.public_service_name:
        return ExecutionOutcome(
            status="failed",
            prepared=prepared,
            error_message="Prepared submission is missing public_service_urn or public_service_name.",
        )

    ref_info = prepared.metadata.get("additionalReferenceInfo")
    ref_map = ref_info if isinstance(ref_info, Mapping) else {}
    effective_sender_ref = (
        sender_reference if sender_reference is not None else ref_map.get("senderReference")
    )
    effective_app_date = (
        application_date if application_date is not None else ref_map.get("applicationDate")
    )

    access_token: str | None = None
    try:
        token = fetch_oauth_token(config, session=session)
        access_token = token.access_token
        destination = get_destination_public(config, target_dest, session=session)
        if not destination.encryption_kid:
            raise ValueError(f"Destination {target_dest} has no active encryptionKid")
        destination_jwk = get_destination_key(
            config,
            target_dest,
            destination.encryption_kid,
            session=session,
        )
        receipt = submit_encrypted_submission(
            config,
            access_token,
            from_destination_id=from_dest,
            destination_id=target_dest,
            public_service_urn=prepared.public_service_urn,
            public_service_name=prepared.public_service_name,
            data_bytes=prepared.data_bytes,
            schema_uri=prepared.schema_uri,
            destination_jwk=destination_jwk,
            region=(region or "").strip() or None,
            attachments=prepared.attachment_inputs,
            sender_reference=effective_sender_ref,
            application_date=effective_app_date,
            session=session,
        )
    except Exception as exc:
        return ExecutionOutcome(
            status="failed",
            prepared=prepared,
            error_message=_format_exception(exc, (config.client_secret, access_token)),
        )

    return ExecutionOutcome(
        status="submitted_test",
        prepared=prepared,
        receipt=receipt,
    )


def decode_set_event_jwt(compact_jwt: str) -> ParsedSetEvent:
    parts = compact_jwt.strip().split(".")
    if len(parts) != 3:
        raise ValueError("Invalid SET JWT: expected 3 dot-separated segments")
    payload_b64 = parts[1]
    padded = payload_b64 + "=" * (-len(payload_b64) % 4)
    try:
        payload = json.loads(base64.urlsafe_b64decode(padded))
    except Exception as exc:
        raise ValueError(f"Failed to decode SET JWT payload: {exc}") from exc
    if not isinstance(payload, Mapping):
        raise ValueError("SET JWT payload must decode to a JSON object")

    raw_events = payload.get("events")
    event_types = (
        tuple(str(key) for key in raw_events.keys())
        if isinstance(raw_events, Mapping)
        else ()
    )
    raw_iat = payload.get("iat")
    iat = (
        int(raw_iat)
        if isinstance(raw_iat, (int, float)) and not isinstance(raw_iat, bool)
        else None
    )
    return ParsedSetEvent(
        event_types=event_types,
        iat=iat,
        iss=str(payload["iss"]) if payload.get("iss") is not None else None,
        sub=str(payload["sub"]) if payload.get("sub") is not None else None,
        jti=str(payload["jti"]) if payload.get("jti") is not None else None,
    )


def fetch_submission_live_events(
    config: FitConnectConfig,
    submission_id: str,
    *,
    session: Any = None,
) -> tuple[ParsedSetEvent, ...]:
    token = fetch_oauth_token(config, session=session)
    response = get_submission_events(config, token.access_token, submission_id, session=session)
    raw_tokens = response.get("eventLog", ())
    if not isinstance(raw_tokens, Sequence) or isinstance(raw_tokens, (str, bytes)):
        raise ValueError("FIT-Connect event log response is missing an 'eventLog' array")
    return tuple(decode_set_event_jwt(str(token_str)) for token_str in raw_tokens)
