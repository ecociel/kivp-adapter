"""Thin boundary HTTP client for FIT-Connect v3 (TEST/STAGE only)."""
from __future__ import annotations

import base64
import json
from dataclasses import dataclass
from typing import Any, Mapping, Sequence

import requests

from .config import FitConnectConfig, assert_non_production_url
from .crypto import encrypt_jwe
from .metadata import AttachmentMetaInput, build_submission_metadata, validate_fit_connect_metadata


@dataclass(frozen=True)
class OAuthToken:
    access_token: str
    token_type: str
    expires_in: int | None
    scope: str | None


@dataclass(frozen=True)
class RouteInfo:
    destination_id: str
    destination_signature: str | None
    destination_name: str | None
    destination_short_name: str | None


@dataclass(frozen=True)
class DestinationPublic:
    destination_id: str
    encryption_kid: str | None
    status: str
    destination_type: str
    metadata_versions: tuple[str, ...]
    public_services: tuple[Mapping[str, Any], ...]


@dataclass(frozen=True)
class SubmissionAttachmentInput:
    attachment_id: str
    mime_type: str
    raw_bytes: bytes
    purpose: str = "attachment"
    filename: str | None = None
    description: str | None = None


@dataclass(frozen=True)
class SubmissionReceipt:
    submission_id: str
    case_id: str
    destination_id: str
    from_destination_id: str
    attachment_ids: tuple[str, ...]


@dataclass(frozen=True)
class PickupSubmissionSummary:
    submission_id: str
    case_id: str
    destination_id: str
    public_service_identifier: str | None
    public_service_name: str | None


def _http(session: requests.Session | None) -> requests.Session:
    return session if session is not None else requests.Session()


def _base_headers(config: FitConnectConfig, access_token: str | None = None) -> dict[str, str]:
    headers = {"User-Agent": config.user_agent, "Accept": "application/json"}
    if access_token:
        headers["Authorization"] = f"Bearer {access_token}"
    return headers


def _detect_destination_signature_jwt(secret: str) -> dict[str, Any] | None:
    parts = secret.strip().split(".")
    if len(parts) != 3:
        return None
    try:
        padded = parts[1] + "=" * (-len(parts[1]) % 4)
        payload = json.loads(base64.urlsafe_b64decode(padded))
    except Exception:
        return None
    if isinstance(payload, dict) and "destinationId" in payload and "submissionHost" in payload:
        return payload
    return None


def fetch_oauth_token(
    config: FitConnectConfig,
    *,
    session: requests.Session | None = None,
) -> OAuthToken:
    """Request an OAuth2 client-credentials token via client_secret_post (without scope per GAPS.md)."""
    if not config.client_id or not config.client_secret:
        raise ValueError("FIT_CONNECT_CLIENT_ID and FIT_CONNECT_CLIENT_SECRET are required")

    dest_sig = _detect_destination_signature_jwt(config.client_secret)
    if dest_sig is not None:
        same_as_dest = config.client_id == dest_sig.get("destinationId")
        extra = (
            " FIT_CONNECT_CLIENT_ID also matches that destinationId and belongs in "
            "FIT_CONNECT_FROM_DESTINATION_ID (for a Type-C sender destination) or "
            "FIT_CONNECT_DESTINATION_ID (for a Type-A receiver destination)."
            if same_as_dest
            else ""
        )
        raise ValueError(
            "FIT_CONNECT_CLIENT_SECRET contains a FIT-Connect DestinationSignature JWT, "
            "not an OAuth2 client_secret." + extra
        )

    assert_non_production_url(config.token_url)
    resp = _http(session).post(
        config.token_url,
        data={
            "grant_type": "client_credentials",
            "client_id": config.client_id,
            "client_secret": config.client_secret,
        },
        headers={
            "User-Agent": config.user_agent,
            "Accept": "application/json",
            "Content-Type": "application/x-www-form-urlencoded",
        },
        timeout=config.timeout_seconds,
    )
    if resp.status_code >= 400:
        detail = ""
        try:
            err_body = resp.json()
            if isinstance(err_body, dict):
                err = err_body.get("error")
                desc = err_body.get("error_description")
                if err or desc:
                    detail = f" ({err}: {desc})"
        except Exception:
            pass
        raise requests.HTTPError(
            f"OAuth2 token request failed with HTTP {resp.status_code}{detail}",
            response=resp,
        )
    body = resp.json()
    return OAuthToken(
        access_token=str(body["access_token"]),
        token_type=str(body.get("token_type", "Bearer")),
        expires_in=int(body["expires_in"]) if body.get("expires_in") is not None else None,
        scope=str(body["scope"]) if body.get("scope") is not None else None,
    )


def find_routes(
    config: FitConnectConfig,
    *,
    leika_key: str,
    ars: str | None = None,
    ags: str | None = None,
    area_id: str | None = None,
    session: requests.Session | None = None,
) -> tuple[RouteInfo, ...]:
    """Query FIT-Connect Routing API v2 (/v2/routes; v1 was discontinued in 2026)."""
    region_params = [(k, v) for k, v in (("ars", ars), ("ags", ags), ("areaId", area_id)) if v]
    if len(region_params) != 1:
        raise ValueError("Exactly one of ars, ags, or area_id must be provided")
    params = {"leikaKey": leika_key, region_params[0][0]: region_params[0][1]}
    url = f"{config.routing_api_url}/v2/routes"
    assert_non_production_url(url)
    resp = _http(session).get(
        url,
        params=params,
        headers=_base_headers(config),
        timeout=config.timeout_seconds,
    )
    resp.raise_for_status()
    body = resp.json()
    return tuple(
        RouteInfo(
            destination_id=str(item["destinationId"]),
            destination_signature=item.get("destinationSignature"),
            destination_name=item.get("destinationName"),
            destination_short_name=item.get("destinationShortName"),
        )
        for item in body.get("routes", ())
    )


def get_submission_api_info(
    config: FitConnectConfig,
    *,
    session: requests.Session | None = None,
) -> dict[str, Any]:
    url = f"{config.submission_api_url}/v3/info"
    assert_non_production_url(url)
    resp = _http(session).get(
        url,
        headers=_base_headers(config),
        timeout=config.timeout_seconds,
    )
    resp.raise_for_status()
    return dict(resp.json())


def get_destination_public(
    config: FitConnectConfig,
    destination_id: str,
    *,
    session: requests.Session | None = None,
) -> DestinationPublic:
    url = f"{config.submission_api_url}/v3/destinations/{destination_id}"
    assert_non_production_url(url)
    resp = _http(session).get(
        url,
        headers=_base_headers(config),
        timeout=config.timeout_seconds,
    )
    resp.raise_for_status()
    body = resp.json()
    return DestinationPublic(
        destination_id=str(body["destinationId"]),
        encryption_kid=body.get("encryptionKid"),
        status=str(body["status"]),
        destination_type=str(body["type"]),
        metadata_versions=tuple(body.get("metadataVersions", ())),
        public_services=tuple(body.get("publicServices", ())),
    )


def get_destination_key(
    config: FitConnectConfig,
    destination_id: str,
    key_id: str,
    *,
    session: requests.Session | None = None,
) -> dict[str, Any]:
    url = f"{config.submission_api_url}/v3/destinations/{destination_id}/keys/{key_id}"
    assert_non_production_url(url)
    resp = _http(session).get(
        url,
        headers=_base_headers(config),
        timeout=config.timeout_seconds,
    )
    resp.raise_for_status()
    return dict(resp.json())


def list_my_destinations(
    config: FitConnectConfig,
    access_token: str,
    *,
    session: requests.Session | None = None,
) -> dict[str, Any]:
    url = f"{config.destination_api_url}/v3/destinations"
    assert_non_production_url(url)
    resp = _http(session).get(
        url,
        headers=_base_headers(config, access_token),
        timeout=config.timeout_seconds,
    )
    resp.raise_for_status()
    return dict(resp.json())


def create_destination(
    config: FitConnectConfig,
    access_token: str,
    payload: Mapping[str, Any],
    *,
    session: requests.Session | None = None,
) -> dict[str, Any]:
    url = f"{config.destination_api_url}/v3/destinations"
    assert_non_production_url(url)
    resp = _http(session).post(
        url,
        json=dict(payload),
        headers=_base_headers(config, access_token),
        timeout=config.timeout_seconds,
    )
    if resp.status_code >= 400:
        raise requests.HTTPError(
            f"Destination creation failed with HTTP {resp.status_code}: {resp.text[:500]}",
            response=resp,
        )
    return dict(resp.json())


def list_submissions_for_pickup(
    config: FitConnectConfig,
    access_token: str,
    *,
    destination_id: str | None = None,
    limit: int = 50,
    offset: int = 0,
    session: requests.Session | None = None,
) -> tuple[PickupSubmissionSummary, ...]:
    url = f"{config.submission_api_url}/v3/submissions"
    assert_non_production_url(url)
    params: dict[str, Any] = {"limit": limit, "offset": offset}
    if destination_id and destination_id.strip():
        params["destinationId"] = destination_id.strip()
    resp = _http(session).get(
        url,
        params=params,
        headers=_base_headers(config, access_token),
        timeout=config.timeout_seconds,
    )
    if resp.status_code >= 400:
        body_text = (getattr(resp, "text", "") or "")[:500]
        raise requests.HTTPError(
            f"Submission pickup list failed with HTTP {resp.status_code}: {body_text}",
            response=resp,
        )
    body = resp.json()
    raw_items = body.get("submissions", ())
    if not isinstance(raw_items, Sequence) or isinstance(raw_items, (str, bytes)):
        raise ValueError("FIT-Connect pickup response is missing a 'submissions' array")

    summaries: list[PickupSubmissionSummary] = []
    for item in raw_items:
        if not isinstance(item, Mapping):
            raise ValueError("FIT-Connect pickup entry must be a JSON object")
        public_service = (
            item.get("publicService")
            if isinstance(item.get("publicService"), Mapping)
            else {}
        )
        summaries.append(
            PickupSubmissionSummary(
                submission_id=str(item["submissionId"]),
                case_id=str(item["caseId"]),
                destination_id=str(item["destinationId"]),
                public_service_identifier=(
                    str(public_service["identifier"])
                    if public_service.get("identifier") is not None
                    else None
                ),
                public_service_name=(
                    str(public_service["name"])
                    if public_service.get("name") is not None
                    else None
                ),
            )
        )
    return tuple(summaries)


def send_case_event(
    config: FitConnectConfig,
    access_token: str,
    case_id: str,
    compact_set_jws: str,
    *,
    session: requests.Session | None = None,
) -> None:
    url = f"{config.submission_api_url}/v3/cases/{case_id}/events"
    assert_non_production_url(url)
    resp = _http(session).post(
        url,
        data=compact_set_jws.encode("ascii"),
        headers={**_base_headers(config, access_token), "Content-Type": "application/jose"},
        timeout=config.timeout_seconds,
    )
    if resp.status_code >= 400:
        body_text = (getattr(resp, "text", "") or "")[:500]
        raise requests.HTTPError(
            f"Case event submission failed with HTTP {resp.status_code}: {body_text}",
            response=resp,
        )


def get_submission(
    config: FitConnectConfig,
    access_token: str,
    submission_id: str,
    *,
    session: requests.Session | None = None,
) -> dict[str, Any]:
    url = f"{config.submission_api_url}/v3/submissions/{submission_id}"
    assert_non_production_url(url)
    resp = _http(session).get(
        url,
        headers=_base_headers(config, access_token),
        timeout=config.timeout_seconds,
    )
    resp.raise_for_status()
    return dict(resp.json())


def download_submission_attachment(
    config: FitConnectConfig,
    access_token: str,
    submission_id: str,
    attachment_id: str,
    *,
    session: requests.Session | None = None,
) -> str:
    url = f"{config.submission_api_url}/v3/submissions/{submission_id}/attachments/{attachment_id}"
    assert_non_production_url(url)
    resp = _http(session).get(
        url,
        headers={**_base_headers(config, access_token), "Accept": "application/jose"},
        timeout=config.timeout_seconds,
    )
    resp.raise_for_status()
    return resp.text


def get_submission_events(
    config: FitConnectConfig,
    access_token: str,
    submission_id: str,
    *,
    session: requests.Session | None = None,
) -> dict[str, Any]:
    url = f"{config.submission_api_url}/v3/submissions/{submission_id}/events"
    assert_non_production_url(url)
    resp = _http(session).get(
        url,
        headers=_base_headers(config, access_token),
        timeout=config.timeout_seconds,
    )
    resp.raise_for_status()
    return dict(resp.json())


def submit_encrypted_submission(
    config: FitConnectConfig,
    access_token: str,
    *,
    from_destination_id: str,
    destination_id: str,
    public_service_urn: str,
    public_service_name: str,
    data_bytes: bytes,
    schema_uri: str,
    destination_jwk: Mapping[str, Any],
    data_mime_type: str = "application/json",
    region: str | None = None,
    attachments: Sequence[SubmissionAttachmentInput] = (),
    sender_reference: str | None = None,
    application_date: str | None = None,
    session: requests.Session | None = None,
) -> SubmissionReceipt:
    """Execute FIT-Connect v3 announce -> upload attachments -> submit flow."""
    meta = build_submission_metadata(
        data_bytes=data_bytes,
        schema_uri=schema_uri,
        data_mime_type=data_mime_type,
        attachments=tuple(
            AttachmentMetaInput(
                attachment_id=a.attachment_id,
                mime_type=a.mime_type,
                raw_bytes=a.raw_bytes,
                purpose=a.purpose,
                filename=a.filename,
                description=a.description,
            )
            for a in attachments
        ),
        sender_reference=sender_reference,
        application_date=application_date,
    )
    meta_errors = validate_fit_connect_metadata(meta)
    if meta_errors:
        raise ValueError(f"Generated FIT-Connect v3 metadata failed schema check: {meta_errors}")

    meta_bytes = json.dumps(meta, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    encrypted_metadata = encrypt_jwe(meta_bytes, destination_jwk, content_type="application/json")
    encrypted_data = encrypt_jwe(data_bytes, destination_jwk, content_type=data_mime_type)
    encrypted_attachments = [
        (att.attachment_id, encrypt_jwe(att.raw_bytes, destination_jwk, content_type=att.mime_type))
        for att in attachments
    ]

    http = _http(session)
    headers = _base_headers(config, access_token)

    announce_payload: dict[str, Any] = {
        "fromDestinationId": from_destination_id,
        "destinationId": destination_id,
        "announcedAttachments": [att.attachment_id for att in attachments],
        "publicService": {
            "identifier": public_service_urn,
            "name": public_service_name,
        },
    }
    if region:
        announce_payload["region"] = region

    announce_url = f"{config.submission_api_url}/v3/submissions"
    assert_non_production_url(announce_url)
    announce_resp = http.post(
        announce_url,
        json=announce_payload,
        headers=headers,
        timeout=config.timeout_seconds,
    )
    announce_resp.raise_for_status()
    created = announce_resp.json()
    submission_id = str(created["submissionId"])
    case_id = str(created["caseId"])

    for att_id, att_jwe in encrypted_attachments:
        att_url = f"{config.submission_api_url}/v3/submissions/{submission_id}/attachments/{att_id}"
        assert_non_production_url(att_url)
        att_resp = http.put(
            att_url,
            data=att_jwe.encode("ascii"),
            headers={**headers, "Content-Type": "application/jose"},
            timeout=config.timeout_seconds,
        )
        att_resp.raise_for_status()

    submit_url = f"{config.submission_api_url}/v3/submissions/{submission_id}"
    assert_non_production_url(submit_url)
    submit_resp = http.put(
        submit_url,
        json={
            "encryptedMetadata": encrypted_metadata,
            "encryptedData": encrypted_data,
        },
        headers=headers,
        timeout=config.timeout_seconds,
    )
    submit_resp.raise_for_status()

    return SubmissionReceipt(
        submission_id=submission_id,
        case_id=case_id,
        destination_id=destination_id,
        from_destination_id=from_destination_id,
        attachment_ids=tuple(att.attachment_id for att in attachments),
    )
