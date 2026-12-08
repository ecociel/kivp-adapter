"""Pure functional FIT-Connect TEST subscriber pickup, decryption, verification, and SET acknowledgement."""
from __future__ import annotations

import hmac
import json
import re
import time
import uuid
from dataclasses import dataclass
from enum import Enum
from typing import Any, Mapping, Sequence

from kivp_adapter.fit_connect import (
    FitConnectConfig,
    PickupSubmissionSummary,
    decrypt_jwe,
    download_submission_attachment,
    extract_jwe_auth_tag,
    fetch_oauth_token,
    get_submission,
    list_submissions_for_pickup,
    send_case_event,
    sha512_hex,
    sign_jws_ps512,
    validate_fit_connect_metadata,
)

SET_PAYLOAD_SCHEMA_URI = "https://schema.fitko.de/fit-connect/set-payload/1.2.2/set-payload.schema.json"
ACCEPT_SUBMISSION_EVENT_URI = "https://schema.fitko.de/fit-connect/events/accept-submission"
REJECT_SUBMISSION_EVENT_URI = "https://schema.fitko.de/fit-connect/events/reject-submission"

_PROBLEM_TYPE_RE = re.compile(
    r"^https://schema\.fitko\.de/fit-connect/events/problems/[-a-z]+$"
)
_PROBLEM_INSTANCE_RE = re.compile(
    r"^(?:data|metadata|submission|reply|other|"
    r"attachment:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-4[0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12})$"
)


class SetDecision(Enum):
    ACCEPT = "accept"
    REJECT = "reject"


class ProblemInstance(Enum):
    SUBMISSION = "submission"
    DATA = "data"
    METADATA = "metadata"
    OTHER = "other"


REJECT_PROBLEM_TYPES: tuple[tuple[str, str], ...] = (
    ("https://schema.fitko.de/fit-connect/events/problems/invalid-schema", "Invalid data schema"),
    ("https://schema.fitko.de/fit-connect/events/problems/invalid-metadata", "Invalid metadata"),
    ("https://schema.fitko.de/fit-connect/events/problems/missing-attachment", "Missing attachment"),
    ("https://schema.fitko.de/fit-connect/events/problems/hash-mismatch", "SHA-512 hash mismatch"),
    ("https://schema.fitko.de/fit-connect/events/problems/decryption-issue", "Decryption failed"),
)

_DEFAULT_PROBLEM_TITLES: Mapping[str, str] = dict(REJECT_PROBLEM_TYPES)


@dataclass(frozen=True)
class SubmissionEnvelope:
    submission_id: str
    case_id: str
    destination_id: str


@dataclass(frozen=True)
class DecryptedAttachment:
    attachment_id: str
    filename: str | None
    mime_type: str | None
    purpose: str | None
    description: str | None
    size_bytes: int
    actual_sha512: str
    expected_sha512: str | None
    hash_matches: bool
    auth_tag: str


@dataclass(frozen=True)
class DecryptedSubmission:
    submission_id: str
    case_id: str
    destination_id: str
    from_destination_id: str | None
    public_service_identifier: str | None
    public_service_name: str | None
    region: str | None
    metadata: Mapping[str, Any]
    metadata_errors: tuple[str, ...]
    data_json: Any
    data_raw_text: str | None
    data_sha512_matches: bool | None
    metadata_auth_tag: str
    data_auth_tag: str | None
    attachments: tuple[DecryptedAttachment, ...]
    integrity_errors: tuple[str, ...]


@dataclass(frozen=True)
class SetAckResult:
    decision: SetDecision
    submission_id: str
    case_id: str
    jti: str
    event_type_uri: str
    iat: int
    set_payload: Mapping[str, Any]


def _require_uuid(value: str, field_name: str) -> str:
    cleaned = value.strip() if isinstance(value, str) else ""
    try:
        uuid.UUID(cleaned)
    except (ValueError, TypeError, AttributeError) as exc:
        raise ValueError(f"{field_name} must be a valid UUID, got {value!r}") from exc
    return cleaned


def _require_non_empty(value: str | None, field_name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} must be a non-empty string")
    return value.strip()


def _extract_expected_sha512(entry: Mapping[str, Any] | None) -> str | None:
    if not isinstance(entry, Mapping):
        return None
    hash_obj = entry.get("hash")
    if not isinstance(hash_obj, Mapping):
        return None
    if str(hash_obj.get("type", "")).lower() != "sha512":
        return None
    content = hash_obj.get("content")
    if not isinstance(content, str) or not content.strip():
        return None
    return content.strip()


def build_accept_set_payload(
    *,
    destination_id: str,
    submission_id: str,
    case_id: str,
    metadata_auth_tag: str,
    data_auth_tag: str | None = None,
    attachment_auth_tags: Mapping[str, str] | None = None,
    iat: int | None = None,
    jti: str | None = None,
) -> dict[str, Any]:
    dest_uuid = _require_uuid(destination_id, "destination_id")
    sub_uuid = _require_uuid(submission_id, "submission_id")
    case_uuid = _require_uuid(case_id, "case_id")
    resolved_jti = _require_uuid(jti, "jti") if jti is not None else str(uuid.uuid4())
    resolved_iat = int(time.time()) if iat is None else int(iat)

    auth_tags: dict[str, Any] = {
        "metadata": _require_non_empty(metadata_auth_tag, "metadata_auth_tag"),
    }
    if data_auth_tag is not None:
        auth_tags["data"] = _require_non_empty(data_auth_tag, "data_auth_tag")
    if attachment_auth_tags:
        auth_tags["attachments"] = {
            _require_uuid(str(att_id), "attachment_id"): _require_non_empty(
                str(tag), f"attachment_auth_tags[{att_id}]"
            )
            for att_id, tag in attachment_auth_tags.items()
        }

    return {
        "$schema": SET_PAYLOAD_SCHEMA_URI,
        "jti": resolved_jti,
        "iss": dest_uuid,
        "iat": resolved_iat,
        "sub": f"submission:{sub_uuid}",
        "txn": f"case:{case_uuid}",
        "events": {
            ACCEPT_SUBMISSION_EVENT_URI: {
                "authenticationTags": auth_tags,
            }
        },
    }


def build_reject_set_payload(
    *,
    destination_id: str,
    submission_id: str,
    case_id: str,
    problem_type: str,
    title: str,
    detail: str | None = None,
    instance: str | ProblemInstance = ProblemInstance.SUBMISSION.value,
    iat: int | None = None,
    jti: str | None = None,
) -> dict[str, Any]:
    dest_uuid = _require_uuid(destination_id, "destination_id")
    sub_uuid = _require_uuid(submission_id, "submission_id")
    case_uuid = _require_uuid(case_id, "case_id")
    resolved_jti = _require_uuid(jti, "jti") if jti is not None else str(uuid.uuid4())
    resolved_iat = int(time.time()) if iat is None else int(iat)

    cleaned_type = _require_non_empty(problem_type, "problem_type")
    if not _PROBLEM_TYPE_RE.match(cleaned_type):
        raise ValueError(
            f"Invalid FIT-Connect problem type URI: {cleaned_type!r}"
        )

    instance_str = (
        instance.value if isinstance(instance, ProblemInstance) else _require_non_empty(instance, "instance")
    )
    if not _PROBLEM_INSTANCE_RE.match(instance_str):
        raise ValueError(
            f"Invalid FIT-Connect problem instance: {instance_str!r}"
        )

    cleaned_title = _require_non_empty(title, "title")
    problem: dict[str, str] = {
        "type": cleaned_type,
        "title": cleaned_title,
        "instance": instance_str,
    }
    if detail is not None and detail.strip():
        problem["detail"] = detail.strip()

    return {
        "$schema": SET_PAYLOAD_SCHEMA_URI,
        "jti": resolved_jti,
        "iss": dest_uuid,
        "iat": resolved_iat,
        "sub": f"submission:{sub_uuid}",
        "txn": f"case:{case_uuid}",
        "events": {
            REJECT_SUBMISSION_EVENT_URI: {
                "problems": [problem],
            }
        },
    }


def sign_set_payload(
    payload: Mapping[str, Any],
    signing_private_jwk: Mapping[str, Any],
) -> str:
    if not signing_private_jwk.get("kid"):
        raise ValueError("Signing private JWK must include 'kid'")
    payload_bytes = json.dumps(
        dict(payload),
        ensure_ascii=False,
        separators=(",", ":"),
    ).encode("utf-8")
    return sign_jws_ps512(
        payload_bytes,
        signing_private_jwk,
        extra_headers={"typ": "secevent+jwt"},
    )


def list_inbox_submissions(
    config: FitConnectConfig,
    *,
    destination_id: str | None = None,
    limit: int = 50,
    offset: int = 0,
    session: Any = None,
) -> tuple[PickupSubmissionSummary, ...]:
    token = fetch_oauth_token(config, session=session)
    return list_submissions_for_pickup(
        config,
        token.access_token,
        destination_id=destination_id,
        limit=limit,
        offset=offset,
        session=session,
    )


def fetch_submission_envelope(
    config: FitConnectConfig,
    submission_id: str,
    *,
    session: Any = None,
) -> SubmissionEnvelope:
    token = fetch_oauth_token(config, session=session)
    fetched = get_submission(config, token.access_token, submission_id, session=session)
    return SubmissionEnvelope(
        submission_id=str(fetched.get("submissionId") or submission_id),
        case_id=str(fetched["caseId"]),
        destination_id=str(fetched["destinationId"]),
    )


def fetch_and_decrypt_submission(
    config: FitConnectConfig,
    submission_id: str,
    *,
    decryption_private_jwk: Mapping[str, Any],
    session: Any = None,
) -> DecryptedSubmission:
    token = fetch_oauth_token(config, session=session)
    fetched = get_submission(config, token.access_token, submission_id, session=session)

    resolved_submission_id = str(fetched.get("submissionId") or submission_id)
    case_id = str(fetched["caseId"])
    destination_id = str(fetched["destinationId"])
    from_destination_id = (
        str(fetched["fromDestinationId"])
        if fetched.get("fromDestinationId") is not None
        else None
    )
    public_service = (
        fetched.get("publicService")
        if isinstance(fetched.get("publicService"), Mapping)
        else {}
    )
    public_service_identifier = (
        str(public_service["identifier"])
        if public_service.get("identifier") is not None
        else None
    )
    public_service_name = (
        str(public_service["name"])
        if public_service.get("name") is not None
        else None
    )
    region = str(fetched["region"]) if fetched.get("region") is not None else None

    encrypted_metadata = fetched.get("encryptedMetadata")
    if not isinstance(encrypted_metadata, str) or not encrypted_metadata.strip():
        raise ValueError("Submission response is missing encryptedMetadata")

    metadata_auth_tag = extract_jwe_auth_tag(encrypted_metadata)
    metadata_bytes = decrypt_jwe(encrypted_metadata, decryption_private_jwk)
    metadata = json.loads(metadata_bytes.decode("utf-8"))
    if not isinstance(metadata, Mapping):
        raise ValueError("Decrypted FIT-Connect metadata must be a JSON object")

    metadata_errors = validate_fit_connect_metadata(metadata)
    integrity_errors: list[str] = [f"metadata: {err}" for err in metadata_errors]

    content_structure = (
        metadata.get("contentStructure")
        if isinstance(metadata.get("contentStructure"), Mapping)
        else {}
    )
    data_meta = (
        content_structure.get("data")
        if isinstance(content_structure.get("data"), Mapping)
        else None
    )
    raw_attachments_meta = content_structure.get("attachments")
    attachments_meta_seq = (
        raw_attachments_meta
        if isinstance(raw_attachments_meta, Sequence)
        and not isinstance(raw_attachments_meta, (str, bytes))
        else ()
    )
    meta_by_attachment_id: dict[str, Mapping[str, Any]] = {
        str(entry["attachmentId"]): entry
        for entry in attachments_meta_seq
        if isinstance(entry, Mapping) and entry.get("attachmentId")
    }

    encrypted_data = fetched.get("encryptedData")
    data_auth_tag: str | None = None
    data_json: Any = None
    data_raw_text: str | None = None
    data_sha512_matches: bool | None = None

    if isinstance(encrypted_data, str) and encrypted_data.strip():
        data_auth_tag = extract_jwe_auth_tag(encrypted_data)
        data_bytes = decrypt_jwe(encrypted_data, decryption_private_jwk)
        actual_data_sha512 = sha512_hex(data_bytes)
        expected_data_sha512 = _extract_expected_sha512(data_meta)
        if expected_data_sha512 is None:
            data_sha512_matches = False
            integrity_errors.append(
                "data: metadata is missing contentStructure.data.hash (sha512)"
            )
        else:
            data_sha512_matches = hmac.compare_digest(
                actual_data_sha512.lower(),
                expected_data_sha512.lower(),
            )
            if not data_sha512_matches:
                integrity_errors.append(
                    f"data: SHA-512 mismatch (expected {expected_data_sha512[:16]}..., got {actual_data_sha512[:16]}...)"
                )

        data_raw_text = data_bytes.decode("utf-8", errors="replace")
        try:
            data_json = json.loads(data_raw_text)
        except json.JSONDecodeError:
            data_json = None
    elif data_meta is not None:
        data_sha512_matches = False
        integrity_errors.append(
            "data: metadata declares contentStructure.data but submission has no encryptedData"
        )

    raw_attachment_ids = fetched.get("attachments", ())
    fetched_attachment_ids = (
        tuple(str(att_id) for att_id in raw_attachment_ids)
        if isinstance(raw_attachment_ids, Sequence)
        and not isinstance(raw_attachment_ids, (str, bytes))
        else ()
    )
    fetched_attachment_id_set = set(fetched_attachment_ids)
    for declared_id in meta_by_attachment_id:
        if declared_id not in fetched_attachment_id_set:
            integrity_errors.append(
                f"attachment({declared_id}): declared in metadata but missing from submission attachments"
            )

    decrypted_attachments: list[DecryptedAttachment] = []
    for att_id in fetched_attachment_ids:
        att_jwe = download_submission_attachment(
            config,
            token.access_token,
            resolved_submission_id,
            att_id,
            session=session,
        )
        att_auth_tag = extract_jwe_auth_tag(att_jwe)
        att_bytes = decrypt_jwe(att_jwe, decryption_private_jwk)
        actual_att_sha512 = sha512_hex(att_bytes)
        att_meta = meta_by_attachment_id.get(att_id)
        expected_att_sha512 = _extract_expected_sha512(att_meta)

        if att_meta is None:
            hash_matches = False
            integrity_errors.append(
                f"attachment({att_id}): present in submission but missing from metadata contentStructure.attachments"
            )
        elif expected_att_sha512 is None:
            hash_matches = False
            integrity_errors.append(
                f"attachment({att_id}): metadata entry is missing sha512 hash"
            )
        else:
            hash_matches = hmac.compare_digest(
                actual_att_sha512.lower(),
                expected_att_sha512.lower(),
            )
            if not hash_matches:
                integrity_errors.append(
                    f"attachment({att_id}): SHA-512 mismatch (expected {expected_att_sha512[:16]}..., got {actual_att_sha512[:16]}...)"
                )

        decrypted_attachments.append(
            DecryptedAttachment(
                attachment_id=att_id,
                filename=str(att_meta["filename"]) if att_meta and att_meta.get("filename") else None,
                mime_type=str(att_meta["mimeType"]) if att_meta and att_meta.get("mimeType") else None,
                purpose=str(att_meta["purpose"]) if att_meta and att_meta.get("purpose") else None,
                description=str(att_meta["description"]) if att_meta and att_meta.get("description") else None,
                size_bytes=len(att_bytes),
                actual_sha512=actual_att_sha512,
                expected_sha512=expected_att_sha512,
                hash_matches=hash_matches,
                auth_tag=att_auth_tag,
            )
        )

    return DecryptedSubmission(
        submission_id=resolved_submission_id,
        case_id=case_id,
        destination_id=destination_id,
        from_destination_id=from_destination_id,
        public_service_identifier=public_service_identifier,
        public_service_name=public_service_name,
        region=region,
        metadata=metadata,
        metadata_errors=metadata_errors,
        data_json=data_json,
        data_raw_text=data_raw_text,
        data_sha512_matches=data_sha512_matches,
        metadata_auth_tag=metadata_auth_tag,
        data_auth_tag=data_auth_tag,
        attachments=tuple(decrypted_attachments),
        integrity_errors=tuple(integrity_errors),
    )


def acknowledge_submission(
    config: FitConnectConfig,
    *,
    decision: SetDecision,
    destination_id: str,
    submission_id: str,
    case_id: str,
    signing_private_jwk: Mapping[str, Any],
    metadata_auth_tag: str | None = None,
    data_auth_tag: str | None = None,
    attachment_auth_tags: Mapping[str, str] | None = None,
    problem_type: str | None = None,
    problem_title: str | None = None,
    problem_detail: str | None = None,
    problem_instance: str = ProblemInstance.SUBMISSION.value,
    session: Any = None,
) -> SetAckResult:
    if decision is SetDecision.ACCEPT:
        payload = build_accept_set_payload(
            destination_id=destination_id,
            submission_id=submission_id,
            case_id=case_id,
            metadata_auth_tag=_require_non_empty(metadata_auth_tag, "metadata_auth_tag"),
            data_auth_tag=data_auth_tag,
            attachment_auth_tags=attachment_auth_tags,
        )
        event_type_uri = ACCEPT_SUBMISSION_EVENT_URI
    elif decision is SetDecision.REJECT:
        cleaned_problem_type = _require_non_empty(problem_type, "problem_type")
        resolved_title = (
            problem_title.strip()
            if isinstance(problem_title, str) and problem_title.strip()
            else _DEFAULT_PROBLEM_TITLES.get(cleaned_problem_type, "")
        )
        payload = build_reject_set_payload(
            destination_id=destination_id,
            submission_id=submission_id,
            case_id=case_id,
            problem_type=cleaned_problem_type,
            title=_require_non_empty(resolved_title, "problem_title"),
            detail=problem_detail,
            instance=problem_instance,
        )
        event_type_uri = REJECT_SUBMISSION_EVENT_URI
    else:
        raise ValueError(f"Unsupported SET decision: {decision!r}")

    compact_set_jws = sign_set_payload(payload, signing_private_jwk)
    token = fetch_oauth_token(config, session=session)
    send_case_event(
        config,
        token.access_token,
        case_id,
        compact_set_jws,
        session=session,
    )

    return SetAckResult(
        decision=decision,
        submission_id=str(submission_id),
        case_id=str(case_id),
        jti=str(payload["jti"]),
        event_type_uri=event_type_uri,
        iat=int(payload["iat"]),
        set_payload=payload,
    )
