"""Pure functional declarative mapping engine from canonical payloads to target schemas."""
from __future__ import annotations

import copy
import re
import uuid
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from types import MappingProxyType
from typing import Any, Mapping, Sequence

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ISO_PARTIAL_DATE_RE = re.compile(r"^(\d{4})(?:-(\d{2})(?:-(\d{2}))?)?$")


class TransformKind(Enum):
    DIRECT = "direct"
    CODELIST = "codelist"
    DATE_SPLIT = "date_split"
    DATE_COMPOSE = "date_compose"
    ATTACHMENT = "attachment"
    CONSTANT = "constant"
    WASM = "wasm"


@dataclass(frozen=True)
class Condition:
    source: tuple[str, ...]
    equals: Any


@dataclass(frozen=True)
class MappingRule:
    rule_id: str
    kind: TransformKind
    target: tuple[str, ...]
    source: tuple[str, ...] | None = None
    required: bool = False
    wrap_list: bool = False
    code_list: str | None = None
    value: Any = None
    day_target: tuple[str, ...] | None = None
    month_target: tuple[str, ...] | None = None
    year_target: tuple[str, ...] | None = None
    day_source: tuple[str, ...] | None = None
    month_source: tuple[str, ...] | None = None
    year_source: tuple[str, ...] | None = None
    attachment_purpose: str = "attachment"
    attachment_description: str | None = None
    wasm_module: str | None = None
    wasm_reason: str | None = None
    when: tuple[Condition, ...] = ()


@dataclass(frozen=True)
class MappingSpec:
    name: str
    version: str
    target_schema_id: str
    target_schema_version: str
    public_service_urn: str
    public_service_name: str
    rules: tuple[MappingRule, ...]
    code_lists: Mapping[str, Mapping[str, str]]


@dataclass(frozen=True)
class MappedAttachment:
    attachment_id: str
    filename: str
    mime_type: str
    purpose: str
    description: str | None
    content_base64: str | None = None
    sha512: str | None = None


@dataclass(frozen=True)
class WasmEscalation:
    rule_id: str
    wasm_module: str | None
    source: tuple[str, ...] | None
    target: tuple[str, ...]
    reason: str


@dataclass(frozen=True)
class MappingResult:
    payload: Mapping[str, Any]
    attachments: tuple[MappedAttachment, ...]
    escalations: tuple[WasmEscalation, ...]
    validation_errors: tuple[str, ...]

    @property
    def is_valid(self) -> bool:
        return not self.validation_errors and not self.escalations


def _unescape_json_pointer(token: str) -> str:
    return token.replace("~1", "/").replace("~0", "~")


def parse_path(raw: str | Sequence[str] | None, *, default_sep: str = "/") -> tuple[str, ...]:
    """Parse a JSON Pointer ('/a/b' or 'a/b'), dotted path, or segment list into immutable segments.

    Target FIM keys contain dots inside versions (e.g. G00000000855V1.0.0), so target paths
    use '/' (RFC 6901 JSON Pointer) or an explicit list of segments.
    """
    if raw is None or raw == "":
        return ()
    if not isinstance(raw, str):
        return tuple(str(seg) for seg in raw)
    if raw.startswith("/") or "/" in raw:
        stripped = raw[1:] if raw.startswith("/") else raw
        return tuple(_unescape_json_pointer(part) for part in stripped.split("/") if part != "")
    if default_sep == ".":
        return tuple(part for part in raw.split(".") if part != "")
    return (raw,)


def _get_path(data: Mapping[str, Any], path: tuple[str, ...]) -> tuple[bool, Any]:
    if not path:
        return False, None
    current: Any = data
    for segment in path:
        if isinstance(current, Mapping) and segment in current:
            current = current[segment]
        else:
            return False, None
    return True, current


def _set_path(target: dict[str, Any], path: tuple[str, ...], value: Any) -> dict[str, Any]:
    out = copy.deepcopy(target)
    cursor = out
    for segment in path[:-1]:
        existing = cursor.get(segment)
        if not isinstance(existing, dict):
            existing = {}
            cursor[segment] = existing
        cursor = existing
    cursor[path[-1]] = value
    return out


def _conditions_met(data: Mapping[str, Any], conditions: tuple[Condition, ...]) -> bool:
    for cond in conditions:
        found, val = _get_path(data, cond.source)
        if not found or val != cond.equals:
            return False
    return True


def parse_mapping_spec(raw: Mapping[str, Any]) -> MappingSpec:
    for req_key in (
        "name",
        "version",
        "target_schema_id",
        "target_schema_version",
        "public_service_urn",
        "public_service_name",
        "rules",
    ):
        if req_key not in raw:
            raise ValueError(f"Mapping spec missing required key: {req_key}")

    raw_lists = raw.get("code_lists") or {}
    frozen_lists = MappingProxyType({
        str(list_name): MappingProxyType({str(k): str(v) for k, v in entries.items()})
        for list_name, entries in raw_lists.items()
    })

    rules: list[MappingRule] = []
    for idx, item in enumerate(raw["rules"]):
        kind = TransformKind(item.get("kind", "direct"))
        when_raw = item.get("when") or ()
        conditions = tuple(
            Condition(source=parse_path(c["source"], default_sep="."), equals=c["equals"])
            for c in when_raw
        )
        rules.append(
            MappingRule(
                rule_id=str(item.get("id") or f"rule_{idx + 1}"),
                kind=kind,
                target=parse_path(item.get("target"), default_sep="/"),
                source=parse_path(item.get("source"), default_sep=".") if item.get("source") is not None else None,
                required=bool(item.get("required", False)),
                wrap_list=bool(item.get("wrap_list", False)),
                code_list=str(item["code_list"]) if item.get("code_list") is not None else None,
                value=item.get("value"),
                day_target=parse_path(item.get("day_target"), default_sep="/") if item.get("day_target") else None,
                month_target=parse_path(item.get("month_target"), default_sep="/") if item.get("month_target") else None,
                year_target=parse_path(item.get("year_target"), default_sep="/") if item.get("year_target") else None,
                day_source=parse_path(item.get("day_source"), default_sep=".") if item.get("day_source") else None,
                month_source=parse_path(item.get("month_source"), default_sep=".") if item.get("month_source") else None,
                year_source=parse_path(item.get("year_source"), default_sep=".") if item.get("year_source") else None,
                attachment_purpose=str(item.get("attachment_purpose", "attachment")),
                attachment_description=item.get("attachment_description"),
                wasm_module=item.get("wasm_module"),
                wasm_reason=item.get("wasm_reason"),
                when=conditions,
            )
        )

    return MappingSpec(
        name=str(raw["name"]),
        version=str(raw["version"]),
        target_schema_id=str(raw["target_schema_id"]),
        target_schema_version=str(raw["target_schema_version"]),
        public_service_urn=str(raw["public_service_urn"]),
        public_service_name=str(raw["public_service_name"]),
        rules=tuple(rules),
        code_lists=frozen_lists,
    )


def load_mapping_spec(path: str | Path) -> MappingSpec:
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    if not isinstance(raw, Mapping):
        raise ValueError(f"Expected YAML mapping in {path}")
    return parse_mapping_spec(raw)


def _normalize_attachment(item: Mapping[str, Any], rule: MappingRule) -> MappedAttachment:
    raw_id = item.get("attachment_id")
    att_id = str(raw_id) if raw_id else str(uuid.uuid4())
    uuid.UUID(att_id)
    return MappedAttachment(
        attachment_id=att_id,
        filename=str(item.get("filename") or f"{att_id}.bin"),
        mime_type=str(item.get("mime_type") or "application/octet-stream"),
        purpose=str(item.get("purpose") or rule.attachment_purpose),
        description=item.get("description") or rule.attachment_description,
        content_base64=item.get("content_base64"),
        sha512=item.get("sha512"),
    )


def apply_mapping(
    spec: MappingSpec,
    canonical_payload: Mapping[str, Any],
    *,
    target_schema: Mapping[str, Any] | None = None,
) -> MappingResult:
    payload: dict[str, Any] = {}
    attachments: list[MappedAttachment] = []
    escalations: list[WasmEscalation] = []
    errors: list[str] = []

    for rule in spec.rules:
        if rule.when and not _conditions_met(canonical_payload, rule.when):
            continue

        if rule.kind is TransformKind.WASM:
            escalations.append(
                WasmEscalation(
                    rule_id=rule.rule_id,
                    wasm_module=rule.wasm_module,
                    source=rule.source,
                    target=rule.target,
                    reason=rule.wasm_reason or "Transform cannot be expressed declaratively",
                )
            )
            continue

        if rule.kind is TransformKind.CONSTANT:
            payload = _set_path(payload, rule.target, rule.value)
            continue

        if rule.kind is TransformKind.DATE_COMPOSE:
            found_y, year = _get_path(canonical_payload, rule.year_source or ())
            found_m, month = _get_path(canonical_payload, rule.month_source or ())
            found_d, day = _get_path(canonical_payload, rule.day_source or ())
            if not found_y or year is None:
                if rule.required:
                    errors.append(f"{rule.rule_id}: missing year source {rule.year_source}")
                continue
            if found_m and month is not None and found_d and day is not None:
                composed = f"{int(year):04d}-{int(month):02d}-{int(day):02d}"
            elif found_m and month is not None:
                composed = f"{int(year):04d}-{int(month):02d}"
            else:
                composed = f"{int(year):04d}"
            payload = _set_path(payload, rule.target, composed)
            continue

        if not rule.source:
            errors.append(f"{rule.rule_id}: source path is required for {rule.kind.value}")
            continue

        found, value = _get_path(canonical_payload, rule.source)
        if not found or value is None:
            if rule.required:
                errors.append(f"{rule.rule_id}: missing required canonical field '{'.'.join(rule.source)}'")
            continue

        if rule.kind is TransformKind.DIRECT:
            mapped_val = [value] if rule.wrap_list and not isinstance(value, list) else value
            payload = _set_path(payload, rule.target, mapped_val)

        elif rule.kind is TransformKind.CODELIST:
            if not rule.code_list or rule.code_list not in spec.code_lists:
                errors.append(f"{rule.rule_id}: unknown code_list '{rule.code_list}'")
                continue
            table = spec.code_lists[rule.code_list]
            if isinstance(value, list):
                translated: list[str] = []
                for elem in value:
                    key = str(elem)
                    if key not in table:
                        errors.append(f"{rule.rule_id}: value '{key}' not in code_list '{rule.code_list}'")
                    else:
                        translated.append(table[key])
                payload = _set_path(payload, rule.target, translated)
            else:
                key = str(value)
                if key not in table:
                    errors.append(f"{rule.rule_id}: value '{key}' not in code_list '{rule.code_list}'")
                    continue
                mapped_code: Any = [table[key]] if rule.wrap_list else table[key]
                payload = _set_path(payload, rule.target, mapped_code)

        elif rule.kind is TransformKind.DATE_SPLIT:
            match = ISO_PARTIAL_DATE_RE.match(str(value).strip())
            if not match:
                errors.append(f"{rule.rule_id}: invalid ISO date '{value}'")
                continue
            year_s, month_s, day_s = match.groups()
            if rule.year_target:
                payload = _set_path(payload, rule.year_target, int(year_s))
            if month_s and rule.month_target:
                payload = _set_path(payload, rule.month_target, int(month_s))
            if day_s and rule.day_target:
                payload = _set_path(payload, rule.day_target, int(day_s))

        elif rule.kind is TransformKind.ATTACHMENT:
            if isinstance(value, list):
                ids: list[str] = []
                for item in value:
                    att = _normalize_attachment(item, rule)
                    attachments.append(att)
                    ids.append(att.attachment_id)
                payload = _set_path(payload, rule.target, ids)
            elif isinstance(value, Mapping):
                att = _normalize_attachment(value, rule)
                attachments.append(att)
                target_val: Any = [att.attachment_id] if rule.wrap_list else att.attachment_id
                payload = _set_path(payload, rule.target, target_val)
            else:
                errors.append(f"{rule.rule_id}: attachment source must be object or list")

    if target_schema is not None:
        validator = Draft202012Validator(target_schema, format_checker=FormatChecker())
        for err in sorted(validator.iter_errors(payload), key=lambda e: list(e.absolute_path)):
            loc = "/".join(str(p) for p in err.absolute_path) or "<root>"
            errors.append(f"schema({loc}): {err.message}")

    return MappingResult(
        payload=payload,
        attachments=tuple(attachments),
        escalations=tuple(escalations),
        validation_errors=tuple(errors),
    )
