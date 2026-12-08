"""FIT-Connect v3 metadata builder validated against docs/reference metadata schema."""
from __future__ import annotations

import json
import uuid
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Mapping, Sequence

from jsonschema import Draft202012Validator, FormatChecker

from .crypto import sha512_hex

METADATA_SCHEMA_URI_V3 = "https://schema.fitko.de/fit-connect/metadata/3.0.0/metadata.schema.json"
DEFAULT_REFERENCE_SCHEMA_PATH = Path(
    "docs/reference/openapi/fit-connect/metadata_latest.schema.json"
)


@dataclass(frozen=True)
class AttachmentMetaInput:
    attachment_id: str
    mime_type: str
    raw_bytes: bytes
    purpose: str = "attachment"
    filename: str | None = None
    description: str | None = None


@lru_cache(maxsize=4)
def _load_reference_metadata_schema(schema_path: str) -> dict[str, Any]:
    return json.loads(Path(schema_path).read_text(encoding="utf-8"))


def build_submission_metadata(
    *,
    data_bytes: bytes,
    schema_uri: str,
    data_mime_type: str = "application/json",
    attachments: Sequence[AttachmentMetaInput] = (),
    sender_reference: str | None = None,
    application_date: str | None = None,
    author_name: str = "KIVP-adapter",
    product_version: str = "0.1.0",
) -> dict[str, Any]:
    """Build a FIT-Connect v3 metadata object matching metadata_latest.schema.json."""
    attachment_entries: list[dict[str, Any]] = []
    for att in attachments:
        uuid.UUID(att.attachment_id)
        entry: dict[str, Any] = {
            "attachmentId": att.attachment_id,
            "purpose": att.purpose,
            "mimeType": att.mime_type,
            "hash": {
                "type": "sha512",
                "content": sha512_hex(att.raw_bytes),
            },
        }
        if att.filename:
            entry["filename"] = att.filename
        if att.description:
            entry["description"] = att.description
        attachment_entries.append(entry)

    metadata: dict[str, Any] = {
        "$schema": METADATA_SCHEMA_URI_V3,
        "contentStructure": {
            "data": {
                "submissionSchema": {
                    "schemaUri": schema_uri,
                    "mimeType": data_mime_type,
                },
                "hash": {
                    "type": "sha512",
                    "content": sha512_hex(data_bytes),
                },
            },
            "attachments": attachment_entries,
        },
        "author": {
            "name": author_name,
            "product": {
                "name": "kivp-adapter",
                "version": product_version,
                "manufacturer": "KIVP",
            },
        },
    }

    additional_ref: dict[str, Any] = {}
    if sender_reference:
        additional_ref["senderReference"] = sender_reference
    if application_date:
        additional_ref["applicationDate"] = application_date
    if additional_ref:
        metadata["additionalReferenceInfo"] = additional_ref

    return metadata


def validate_fit_connect_metadata(
    metadata: Mapping[str, Any],
    *,
    schema_path: Path = DEFAULT_REFERENCE_SCHEMA_PATH,
) -> tuple[str, ...]:
    schema = _load_reference_metadata_schema(str(schema_path.resolve()))
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = []
    for err in sorted(validator.iter_errors(dict(metadata)), key=lambda e: list(e.absolute_path)):
        loc = "/".join(str(p) for p in err.absolute_path) or "<root>"
        errors.append(f"{loc}: {err.message}")
    return tuple(errors)
