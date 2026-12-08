"""Pure functional XDF-to-Hybrid JSON Schema (Draft 2020-12) generator.

Generates valid JSON Schema directly from parsed XDF XML for all schemas,
including those where the fimportal.de online converter fails, and attaches
x-kivp-* canonical Baukasten, XDF2/XDF3 ID, code-list, and attachment metadata.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

from .canonical import (
    Cardinality,
    fim_id_variants,
    identify_baukasten_field,
    match_semantic_concept,
)
from .parse_xdf import ParsedField, ParsedGroup, ParsedSchema, StrukturNode, parse_xdf_file

JSON_SCHEMA_DRAFT_2020_12 = "https://json-schema.org/draft/2020-12/schema"


def _is_ecma_safe_pattern(pattern: str) -> bool:
    if r"\p{" in pattern or r"\P{" in pattern:
        return False
    try:
        re.compile(pattern)
    except re.error:
        return False
    return True


def _numeric_bound(raw: str) -> int | float | None:
    try:
        if "." in raw:
            return float(raw)
        return int(raw)
    except ValueError:
        return None


def _build_field_schema(field: ParsedField) -> dict[str, Any]:
    xdf2_id, xdf3_id = fim_id_variants(field.field_id.id)
    baukasten = identify_baukasten_field(field.field_id.id)
    concept = baukasten.concept_id if baukasten is not None else (
        c.id if (c := match_semantic_concept(field.name)) is not None else None
    )

    dt = field.datentyp or "text"
    schema: dict[str, Any] = {
        "title": field.name or str(field.field_id),
        "x-kivp-fim-id": field.field_id.id,
        "x-kivp-fim-version": field.field_id.version,
        "x-kivp-fim-id-xdf3": xdf3_id,
        "x-kivp-datentyp": dt,
    }
    if xdf2_id is not None:
        schema["x-kivp-fim-id-xdf2"] = xdf2_id
    if field.feldart is not None:
        schema["x-kivp-feldart"] = field.feldart
    if baukasten is not None:
        schema["x-kivp-baukasten-id"] = baukasten.semantic_name
    if concept is not None:
        schema["x-kivp-concept"] = concept

    if dt in {"text", "text_latin"}:
        schema["type"] = "string"
    elif dt == "num_int":
        schema["type"] = "integer"
    elif dt in {"num", "num_currency"}:
        schema["type"] = "number"
    elif dt == "date":
        schema["type"] = "string"
        schema["format"] = "date"
    elif dt == "bool":
        schema["type"] = "boolean"
    elif dt == "file":
        schema["type"] = "string"
        schema["format"] = "uuid"
        schema["x-kivp-file-strategy"] = "fit-connect-attachment"
    elif dt == "obj":
        schema["type"] = "object"
    else:
        schema["type"] = "string"

    p = field.praezisierung_dict()
    if schema.get("type") == "string":
        if "minLength" in p and p["minLength"].isdigit():
            schema["minLength"] = int(p["minLength"])
        if "maxLength" in p and p["maxLength"].isdigit():
            schema["maxLength"] = int(p["maxLength"])
        if "pattern" in p:
            if _is_ecma_safe_pattern(p["pattern"]):
                schema["pattern"] = p["pattern"]
            else:
                schema["x-kivp-fim-pattern"] = p["pattern"]
    elif schema.get("type") in {"integer", "number"}:
        if "minValue" in p and (val := _numeric_bound(p["minValue"])) is not None:
            schema["minimum"] = val
        if "maxValue" in p and (val := _numeric_bound(p["maxValue"])) is not None:
            schema["maximum"] = val

    if field.inline_werte:
        codes = [w.code for w in field.inline_werte]
        if schema.get("type") == "string":
            schema["enum"] = codes
        labels = {w.code: w.name for w in field.inline_werte if w.name}
        if labels:
            schema["x-kivp-enum-labels"] = labels

    if field.code_list is not None:
        cl = field.code_list_dict()
        schema["x-kivp-codelist"] = {
            "canonical_urn": cl.get("canonicalIdentification") or cl.get("kennung") or cl.get("uri"),
            "version": cl.get("version"),
            "canonical_version_uri": cl.get("canonicalVersionUri"),
        }

    return schema


def _wrap_cardinality(ref_key: str, card: Cardinality) -> dict[str, Any]:
    ref_obj: dict[str, Any] = {"$ref": f"#/$defs/{ref_key}"}
    if card.max is None or card.max > 1:
        arr: dict[str, Any] = {"type": "array", "items": ref_obj}
        if card.min > 0:
            arr["minItems"] = card.min
        if card.max is not None:
            arr["maxItems"] = card.max
        return arr
    return ref_obj


NON_DATA_FELDART = frozenset({"label", "locked"})


def _build_container_properties(
    nodes: tuple[StrukturNode, ...],
    schema: ParsedSchema,
    defs: dict[str, dict[str, Any]],
) -> tuple[dict[str, Any], list[str]]:
    properties: dict[str, Any] = {}
    required: list[str] = []

    for node in nodes:
        card = Cardinality.from_xdf(node.anzahl)
        if node.field_id is not None:
            parsed_field = schema.fields[node.field_id]
            if parsed_field.feldart in NON_DATA_FELDART:
                continue
            key = str(node.field_id)
            if key not in defs:
                defs[key] = _build_field_schema(parsed_field)
            properties[key] = _wrap_cardinality(key, card)
            if card.min >= 1 and key not in required:
                required.append(key)
        elif node.group_id is not None:
            key = str(node.group_id)
            group: ParsedGroup = schema.groups[node.group_id]
            if key not in defs:
                child_props, child_req = _build_container_properties(node.children, schema, defs)
                xdf2_id, xdf3_id = fim_id_variants(group.group_id.id)
                group_def: dict[str, Any] = {
                    "type": "object",
                    "title": group.name or key,
                    "x-kivp-fim-id": group.group_id.id,
                    "x-kivp-fim-version": group.group_id.version,
                    "x-kivp-fim-id-xdf3": xdf3_id,
                    "properties": child_props,
                }
                if xdf2_id is not None:
                    group_def["x-kivp-fim-id-xdf2"] = xdf2_id
                if child_req:
                    group_def["required"] = child_req
                defs[key] = group_def
            properties[key] = _wrap_cardinality(key, card)
            if card.min >= 1 and key not in required:
                required.append(key)

    return properties, required


def generate_hybrid_json_schema(schema: ParsedSchema) -> dict[str, Any]:
    """Generate a Draft 2020-12 JSON Schema augmented with x-kivp-* annotations."""
    defs: dict[str, dict[str, Any]] = {}
    properties, required = _build_container_properties(schema.root_nodes, schema, defs)

    sid = schema.schema_id or "unknown"
    ver = schema.version or "0"
    xdf2_id, xdf3_id = fim_id_variants(sid)

    doc: dict[str, Any] = {
        "$schema": JSON_SCHEMA_DRAFT_2020_12,
        "$id": f"urn:kivp:fim:schema:{sid}:{ver}",
        "title": schema.name or sid,
        "type": "object",
        "x-kivp-schema-id": sid,
        "x-kivp-schema-version": ver,
        "x-kivp-schema-id-xdf3": xdf3_id,
        "x-kivp-xdf-version": schema.xdf_version,
        "x-kivp-leistungsschluessel": list(schema.leistungsschluessel_in_xml),
        "properties": properties,
        "$defs": dict(sorted(defs.items())),
    }
    if xdf2_id is not None:
        doc["x-kivp-schema-id-xdf2"] = xdf2_id
    if required:
        doc["required"] = required

    Draft202012Validator.check_schema(doc)
    return doc


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate Draft 2020-12 Hybrid JSON Schemas from FIM XDF XML files."
    )
    parser.add_argument("--schemas-dir", type=Path, default=Path("fim-schemas"))
    parser.add_argument("--output-dir", type=Path, default=None, help="Optional directory to write *.hybrid.schema.json files")
    parser.add_argument("--only", help="Single schema folder name, e.g. S00000000138_1.2.0")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    folders = [d for d in sorted(args.schemas_dir.iterdir()) if d.is_dir() and (d / "xdf.xml").exists()]
    if args.only:
        folders = [d for d in folders if d.name == args.only]
    if not folders:
        print("No matching XDF folders found", file=sys.stderr)
        return 1

    if args.output_dir is not None:
        args.output_dir.mkdir(parents=True, exist_ok=True)

    generated = 0
    for folder in folders:
        parsed = parse_xdf_file(folder / "xdf.xml")
        doc = generate_hybrid_json_schema(parsed)
        generated += 1
        if args.output_dir is not None:
            out_path = args.output_dir / f"{folder.name}.hybrid.schema.json"
            out_path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"Generated and validated {generated}/{len(folders)} Hybrid JSON Schemas (Draft 2020-12)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
