"""Cross-schema concept frequency and corpus blind-spot analysis."""
from __future__ import annotations

import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import NamedTuple

from .canonical import (
    identify_baukasten_field,
    match_semantic_concept,
    normalize_fim_id_to_xdf3,
)
from .parse_xdf import ParsedRule, ParsedSchema, parse_xdf_file


class ConceptFrequency(NamedTuple):
    concept_id: str
    schema_count: int
    field_count: int


@dataclass(frozen=True)
class CrossSchemaStats:
    total_schemas: int
    total_field_occurrences: int
    mapped_occurrences: int
    unmapped_occurrences: int
    shared_2plus: int
    shared_5plus: int
    provider_specific: int
    shared_2plus_pct: float
    shared_5plus_pct: float
    provider_specific_pct: float
    unmapped_pct: float


@dataclass(frozen=True)
class CorpusBlindSpotAudit:
    total_schemas: int
    portal_json_schema_count: int
    missing_portal_json_schema_ids: tuple[str, ...]
    total_rules: int
    rules_by_xdf3_type: tuple[tuple[str, int], ...]
    rules_with_non_empty_script: int
    rules_by_category: tuple[tuple[str, int], ...]
    unique_codelist_canonical_urns: int
    unique_codelist_versioned_urns: int
    codelists_with_multiple_versions: tuple[tuple[str, tuple[str, ...]], ...]
    schemas_with_file_fields: int
    total_file_field_occurrences: int
    file_field_cardinalities: tuple[tuple[str, int], ...]


def compute_concept_frequencies_baukasten(
    parsed_schemas: list[ParsedSchema],
) -> dict[str, ConceptFrequency]:
    concept_to_schemas: dict[str, set[str]] = defaultdict(set)
    concept_to_count: Counter[str] = Counter()

    for schema in parsed_schemas:
        schema_key = f"{schema.schema_id}_{schema.version}"
        for field_id in schema.fields:
            baukasten = identify_baukasten_field(field_id.id)
            if baukasten is not None:
                concept_to_schemas[baukasten.semantic_name].add(schema_key)
                concept_to_count[baukasten.semantic_name] += 1

    return {
        concept: ConceptFrequency(
            concept_id=concept,
            schema_count=len(schemas),
            field_count=concept_to_count[concept],
        )
        for concept, schemas in concept_to_schemas.items()
    }


def compute_concept_frequencies_vocabulary(
    parsed_schemas: list[ParsedSchema],
) -> dict[str, ConceptFrequency]:
    concept_to_schemas: dict[str, set[str]] = defaultdict(set)
    concept_to_count: Counter[str] = Counter()

    for schema in parsed_schemas:
        schema_key = f"{schema.schema_id}_{schema.version}"
        for field in schema.fields.values():
            concept = match_semantic_concept(field.name)
            if concept is not None:
                concept_to_schemas[concept.id].add(schema_key)
                concept_to_count[concept.id] += 1

    return {
        concept_id: ConceptFrequency(
            concept_id=concept_id,
            schema_count=len(schemas),
            field_count=concept_to_count[concept_id],
        )
        for concept_id, schemas in concept_to_schemas.items()
    }


def compute_concept_frequencies_jsonschema(
    parsed_schemas: list[ParsedSchema],
    *,
    normalize_xdf2_xdf3: bool = True,
) -> dict[str, ConceptFrequency]:
    field_id_to_schemas: dict[str, set[str]] = defaultdict(set)
    field_id_to_count: Counter[str] = Counter()

    for schema in parsed_schemas:
        schema_key = f"{schema.schema_id}_{schema.version}"
        for field_id in schema.fields:
            canonical_id = normalize_fim_id_to_xdf3(field_id.id) if normalize_xdf2_xdf3 else field_id.id
            field_id_to_schemas[canonical_id].add(schema_key)
            field_id_to_count[canonical_id] += 1

    return {
        fid: ConceptFrequency(
            concept_id=fid,
            schema_count=len(schemas),
            field_count=field_id_to_count[fid],
        )
        for fid, schemas in field_id_to_schemas.items()
    }


def compute_cross_schema_stats(
    concept_frequencies: dict[str, ConceptFrequency],
    total_field_occurrences: int,
    *,
    total_schemas: int,
) -> CrossSchemaStats:
    mapped = sum(cf.field_count for cf in concept_frequencies.values())
    unmapped = max(total_field_occurrences - mapped, 0)
    shared_2plus = sum(cf.field_count for cf in concept_frequencies.values() if cf.schema_count >= 2)
    shared_5plus = sum(cf.field_count for cf in concept_frequencies.values() if cf.schema_count >= 5)
    provider_specific = sum(cf.field_count for cf in concept_frequencies.values() if cf.schema_count == 1)

    denom = total_field_occurrences or 1
    return CrossSchemaStats(
        total_schemas=total_schemas,
        total_field_occurrences=total_field_occurrences,
        mapped_occurrences=mapped,
        unmapped_occurrences=unmapped,
        shared_2plus=shared_2plus,
        shared_5plus=shared_5plus,
        provider_specific=provider_specific,
        shared_2plus_pct=round(100.0 * shared_2plus / denom, 1),
        shared_5plus_pct=round(100.0 * shared_5plus / denom, 1),
        provider_specific_pct=round(100.0 * provider_specific / denom, 1),
        unmapped_pct=round(100.0 * unmapped / denom, 1),
    )


def analyze_xdf2_xdf3_pairs(parsed_schemas: list[ParsedSchema]) -> dict[str, dict]:
    pairs = (
        ("S00000159", "S00000000159", "Wohngeld Mietzuschuss"),
        ("S00000138", "S00000000138", "Schwerbehindertenausweis"),
    )
    results: dict[str, dict] = {}

    for xdf2_id, xdf3_id, name in pairs:
        xdf2_schema = next((s for s in parsed_schemas if s.schema_id == xdf2_id), None)
        xdf3_schema = next((s for s in parsed_schemas if s.schema_id == xdf3_id), None)
        if xdf2_schema is None or xdf3_schema is None:
            results[name] = {"error": "Schema not found"}
            continue

        xdf2_baukasten = {
            b.semantic_name
            for fid in xdf2_schema.fields
            if (b := identify_baukasten_field(fid.id)) is not None
        }
        xdf3_baukasten = {
            b.semantic_name
            for fid in xdf3_schema.fields
            if (b := identify_baukasten_field(fid.id)) is not None
        }
        common_baukasten = xdf2_baukasten & xdf3_baukasten

        xdf2_norm_ids = {normalize_fim_id_to_xdf3(fid.id) for fid in xdf2_schema.fields}
        xdf3_norm_ids = {normalize_fim_id_to_xdf3(fid.id) for fid in xdf3_schema.fields}
        common_norm = xdf2_norm_ids & xdf3_norm_ids

        baukasten_union = xdf2_baukasten | xdf3_baukasten
        results[name] = {
            "xdf2_id": xdf2_id,
            "xdf3_id": xdf3_id,
            "xdf2_field_count": len(xdf2_schema.fields),
            "xdf3_field_count": len(xdf3_schema.fields),
            "xdf2_baukasten_concepts": len(xdf2_baukasten),
            "xdf3_baukasten_concepts": len(xdf3_baukasten),
            "common_baukasten_concepts": len(common_baukasten),
            "baukasten_overlap_pct": (
                round(100.0 * len(common_baukasten) / len(baukasten_union), 1)
                if baukasten_union
                else 0.0
            ),
            "normalized_id_overlap": len(common_norm),
            "normalized_id_xdf3_coverage_pct": round(
                100.0 * len(common_norm) / max(len(xdf3_norm_ids), 1), 1
            ),
            "xdf2_only_normalized_ids": len(xdf2_norm_ids - xdf3_norm_ids),
            "xdf3_only_normalized_ids": len(xdf3_norm_ids - xdf2_norm_ids),
        }

    return results


def _has_real_script_body(script: str | None) -> bool:
    if not script:
        return False
    stripped = re.sub(r"\s+", "", script)
    return stripped not in {"", "functionscript(){}", "functionscript(){return;}"}


def _classify_regel(rule: ParsedRule) -> str:
    text = f"{rule.name or ''} {rule.definition or ''}".lower()
    if any(tok in text for tok in ("datum", "geburtsdatum", "kalenderdatum", "monat", "jahr")):
        return "date_validation"
    if any(tok in text for tok in ("sichtbar", "angezeigt", "eingeblendet", "ausgeblendet", "hinweis")):
        return "ui_visibility"
    if any(tok in text for tok in ("summe", "berechn", "addier", "multipliz", "gesamtbetrag")):
        return "computed_value"
    if any(tok in text for tok in ("wenn", "falls", "sofern", "muss", "darf nicht", "pflicht")):
        return "conditional_requirement"
    return "other_business_rule"


def audit_corpus_blind_spots(
    parsed_schemas: list[ParsedSchema],
    schemas_dir: Path,
) -> CorpusBlindSpotAudit:
    missing_portal: list[str] = []
    portal_count = 0
    for schema in parsed_schemas:
        folder = Path(schema.path).parent
        if (folder / "schema.json").exists():
            portal_count += 1
        else:
            missing_portal.append(f"{schema.schema_id}_{schema.version}")

    rule_type_counts: Counter[str] = Counter()
    rule_categories: Counter[str] = Counter()
    non_empty_scripts = 0
    total_rules = 0

    canonical_urns: set[str] = set()
    versioned_urns: set[str] = set()
    urn_versions: dict[str, set[str]] = defaultdict(set)

    schemas_with_files = 0
    total_file_fields = 0
    file_cardinalities: Counter[str] = Counter()

    def collect_file_cardinalities(schema: ParsedSchema) -> None:
        def walk(nodes):
            for node in nodes:
                if node.field_id is not None:
                    f = schema.fields.get(node.field_id)
                    if f is not None and f.datentyp == "file":
                        file_cardinalities[node.anzahl] += 1
                if node.children:
                    walk(node.children)

        walk(schema.root_nodes)

    for schema in parsed_schemas:
        for rule in schema.regeln:
            total_rules += 1
            rule_type_counts[rule.rule_type or "untyped_xdf2"] += 1
            rule_categories[_classify_regel(rule)] += 1
            if _has_real_script_body(rule.script):
                non_empty_scripts += 1

        has_file = False
        for field in schema.fields.values():
            if field.datentyp == "file":
                has_file = True
                total_file_fields += 1
            if field.code_list is not None:
                cl = field.code_list_dict()
                can = cl.get("canonicalIdentification") or cl.get("kennung") or cl.get("uri")
                ver_uri = cl.get("canonicalVersionUri") or can
                ver = cl.get("version")
                if can:
                    canonical_urns.add(can)
                    if ver:
                        urn_versions[can].add(ver)
                if ver_uri:
                    versioned_urns.add(ver_uri)
        if has_file:
            schemas_with_files += 1
            collect_file_cardinalities(schema)

    multi_version = tuple(
        (urn, tuple(sorted(versions)))
        for urn, versions in sorted(urn_versions.items())
        if len(versions) > 1
    )

    return CorpusBlindSpotAudit(
        total_schemas=len(parsed_schemas),
        portal_json_schema_count=portal_count,
        missing_portal_json_schema_ids=tuple(sorted(missing_portal)),
        total_rules=total_rules,
        rules_by_xdf3_type=tuple(rule_type_counts.most_common()),
        rules_with_non_empty_script=non_empty_scripts,
        rules_by_category=tuple(rule_categories.most_common()),
        unique_codelist_canonical_urns=len(canonical_urns),
        unique_codelist_versioned_urns=len(versioned_urns),
        codelists_with_multiple_versions=multi_version,
        schemas_with_file_fields=schemas_with_files,
        total_file_field_occurrences=total_file_fields,
        file_field_cardinalities=tuple(file_cardinalities.most_common()),
    )


def parse_all_schemas(schemas_dir: Path) -> list[ParsedSchema]:
    parsed: list[ParsedSchema] = []
    for schema_dir in sorted(schemas_dir.iterdir()):
        if not schema_dir.is_dir():
            continue
        xdf_path = schema_dir / "xdf.xml"
        if not xdf_path.exists():
            continue
        parsed.append(parse_xdf_file(xdf_path))
    return parsed
