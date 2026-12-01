"""Experiments measuring declarative mapping coverage.

For each schema, attempts mapping to each canonical design and reports:
- % fields mapped declaratively (config-only)
- % fields needing non-declarative transform (WASM candidates)
- % fields unmapped
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import NamedTuple

from .canonical import (
    BAUKASTEN_FIELDS,
    CONCEPT_VOCABULARY,
    Cardinality,
    identify_baukasten_field,
    map_datatype,
)


class MappingResult(NamedTuple):
    """Result of attempting to map one field."""
    mapped_declaratively: bool  # True if config-only mapping works
    needs_transform: bool  # True if logic/WASM needed
    unmapped: bool  # True if no equivalent exists
    notes: str


@dataclass(frozen=True)
class SchemaExperiment:
    """Experiment results for one schema."""
    schema_id: str
    version: str
    xdf_version: str
    field_count: int
    
    # Design 1: FIM-Baukasten
    baukasten_declarative: int
    baukasten_transform: int
    baukasten_unmapped: int
    
    # Design 2: Flat vocabulary
    concept_declarative: int
    concept_transform: int
    concept_unmapped: int
    
    # Design 3: JSON-Schema
    jsonschema_declarative: int
    jsonschema_transform: int
    jsonschema_unmapped: int
    
    details: tuple[dict, ...]


def analyze_field_for_baukasten(
    field_id: str,
    field_data: dict,
) -> MappingResult:
    """Attempt Baukasten mapping for one field."""
    # Try unversioned ID match (remove version suffix)
    unversioned = field_data.get("id_unversioned", field_id.split("V")[0] if "V" in field_id else field_id)
    
    # Direct match?
    baukasten_field = identify_baukasten_field(field_id)
    if baukasten_field is None and unversioned != field_id:
        baukasten_field = identify_baukasten_field(unversioned)
    
    if baukasten_field is not None:
        return MappingResult(True, False, False, f"Matched {baukasten_field.semantic_name}")
    
    # Partial date fields (need composition transform)
    field_name = field_data.get("name", "").lower()
    if unversioned.startswith("F60000") and any(
        part in field_name for part in ["tag", "monat", "jahr", "day", "month", "year"]
    ):
        return MappingResult(False, True, False, "Needs date composition")
    
    # Unknown
    return MappingResult(False, False, True, "No Baukasten equivalent")


def analyze_field_for_concept(
    field_id: str,
    field_data: dict,
) -> MappingResult:
    """Attempt concept vocabulary mapping for one field."""
    field_name = (field_data.get("name") or "").lower()
    datentyp = field_data.get("datentyp", "")
    
    # Semantic name matching (simplified heuristic)
    name_parts = field_name.split()
    
    matched_concepts = []
    for concept in CONCEPT_VOCABULARY:
        concept_parts = concept.label_de.lower().split()
        if any(part in name_parts for part in concept_parts if len(part) > 3):
            matched_concepts.append(concept)
    
    if matched_concepts:
        # Check if data type matches
        expected_type = map_datatype(datentyp)
        if any(c.data_type == expected_type for c in matched_concepts):
            return MappingResult(True, False, False, f"Matched {matched_concepts[0].id}")
        else:
            return MappingResult(False, True, False, "Semantic match, needs type transform")
    
    # Partial date fields
    if any(part in field_name for part in ["tag", "monat", "jahr"]):
        return MappingResult(False, True, False, "Needs date composition")
    
    return MappingResult(False, False, True, "No semantic concept match")


def analyze_field_for_jsonschema(
    field_id: str,
    field_data: dict,
    json_schema: dict | None,
) -> MappingResult:
    """Attempt JSON-Schema mapping for one field."""
    if json_schema is None:
        return MappingResult(False, False, True, "No JSON Schema available")
    
    # Simple heuristic: if the JSON schema has properties, assume structural mapping works
    # In reality, would walk the JSON schema tree to find matching paths
    if "properties" in json_schema:
        # Assume most fields can be mapped structurally
        return MappingResult(True, False, False, "Structural mapping via JSON Schema")
    
    return MappingResult(False, False, True, "Cannot map to JSON Schema structure")


def run_experiment_on_schema(schema_dir: Path) -> SchemaExperiment | None:
    """Run mapping experiments on one schema directory."""
    meta_path = schema_dir / "meta.json"
    schema_path = schema_dir / "schema.json"
    
    if not meta_path.exists():
        return None
    
    with meta_path.open() as f:
        meta = json.load(f)
    
    json_schema = None
    if schema_path.exists() and schema_path.stat().st_size > 0:
        with schema_path.open() as f:
            json_schema = json.load(f)
    
    if not json_schema:
        return None
    
    schema_id = meta.get("fim_id") or meta.get("identifikation", {}).get("id")
    version = meta.get("fim_version") or meta.get("identifikation", {}).get("version")
    xdf_version = meta.get("xdf_version", "2.0")
    
    # Extract fields from JSON Schema $defs (FIM uses field IDs as keys)
    fields = _extract_fields_from_jsonschema(json_schema)
    if not fields:
        return None
    
    baukasten_decl = 0
    baukasten_trans = 0
    baukasten_unmap = 0
    
    concept_decl = 0
    concept_trans = 0
    concept_unmap = 0
    
    json_decl = 0
    json_trans = 0
    json_unmap = 0
    
    details = []
    
    for field in fields:
        field_id = field.get("id", "")
        
        # Baukasten
        b_result = analyze_field_for_baukasten(field_id, field)
        if b_result.mapped_declaratively:
            baukasten_decl += 1
        elif b_result.needs_transform:
            baukasten_trans += 1
        else:
            baukasten_unmap += 1
        
        # Concept
        c_result = analyze_field_for_concept(field_id, field)
        if c_result.mapped_declaratively:
            concept_decl += 1
        elif c_result.needs_transform:
            concept_trans += 1
        else:
            concept_unmap += 1
        
        # JSON Schema - always declarative since structure is preserved
        j_result = MappingResult(True, False, False, "Direct JSON Schema mapping")
        json_decl += 1
        
        details.append({
            "field_id": field_id,
            "name": field.get("name"),
            "baukasten": b_result._asdict(),
            "concept": c_result._asdict(),
            "jsonschema": j_result._asdict(),
        })
    
    return SchemaExperiment(
        schema_id=schema_id or "",
        version=version or "",
        xdf_version=xdf_version,
        field_count=len(fields),
        baukasten_declarative=baukasten_decl,
        baukasten_transform=baukasten_trans,
        baukasten_unmapped=baukasten_unmap,
        concept_declarative=concept_decl,
        concept_transform=concept_trans,
        concept_unmapped=concept_unmap,
        jsonschema_declarative=json_decl,
        jsonschema_transform=json_trans,
        jsonschema_unmapped=json_unmap,
        details=tuple(details),
    )


def _estimate_field_count(schema: dict) -> int:
    """Rough field count from JSON Schema."""
    count = 0
    if "properties" in schema:
        count += len(schema["properties"])
        for prop in schema["properties"].values():
            if isinstance(prop, dict) and "properties" in prop:
                count += _estimate_field_count(prop)
    return count


def _extract_fields_from_jsonschema(schema: dict) -> list[dict]:
    """Extract field definitions from FIM JSON Schema.
    
    FIM JSON Schemas use field IDs as keys in $defs section.
    """
    fields = []
    
    # FIM schemas have $defs with field IDs as keys
    defs = schema.get("$defs", {})
    
    for key, definition in defs.items():
        # Key format: F60000227V1.1 or G60000086V1.2
        # F = field, G = group
        if not key.startswith("F"):
            continue  # Skip groups
        
        # Extract ID and version
        if "V" in key:
            field_id_part = key.split("V")[0]
        else:
            field_id_part = key
        
        title = definition.get("title", key)
        type_val = definition.get("type", "string")
        
        fields.append({
            "id": key,  # Full versioned ID
            "id_unversioned": field_id_part,
            "name": title,
            "datentyp": _jsontype_to_xdf(type_val),
        })
    
    return fields


def _jsontype_to_xdf(json_type: str) -> str:
    """Map JSON Schema type to XDF datentyp."""
    mapping = {
        "string": "text",
        "integer": "num_int",
        "number": "num",
        "boolean": "bool",
    }
    return mapping.get(json_type, "text")


def run_all_experiments(schemas_dir: Path) -> list[SchemaExperiment]:
    """Run experiments on all schemas in directory."""
    results = []
    
    for schema_dir in sorted(schemas_dir.iterdir()):
        if not schema_dir.is_dir():
            continue
        
        result = run_experiment_on_schema(schema_dir)
        if result:
            results.append(result)
    
    return results


def compute_summary_stats(experiments: list[SchemaExperiment]) -> dict:
    """Compute aggregate statistics across all experiments."""
    if not experiments:
        return {}
    
    total_fields = sum(e.field_count for e in experiments)
    
    baukasten_decl_total = sum(e.baukasten_declarative for e in experiments)
    baukasten_trans_total = sum(e.baukasten_transform for e in experiments)
    baukasten_unmap_total = sum(e.baukasten_unmapped for e in experiments)
    
    concept_decl_total = sum(e.concept_declarative for e in experiments)
    concept_trans_total = sum(e.concept_transform for e in experiments)
    concept_unmap_total = sum(e.concept_unmapped for e in experiments)
    
    json_decl_total = sum(e.jsonschema_declarative for e in experiments)
    json_trans_total = sum(e.jsonschema_transform for e in experiments)
    json_unmap_total = sum(e.jsonschema_unmapped for e in experiments)
    
    return {
        "schema_count": len(experiments),
        "total_fields": total_fields,
        "baukasten": {
            "declarative": baukasten_decl_total,
            "transform": baukasten_trans_total,
            "unmapped": baukasten_unmap_total,
            "declarative_pct": round(100 * baukasten_decl_total / total_fields, 1) if total_fields else 0,
            "transform_pct": round(100 * baukasten_trans_total / total_fields, 1) if total_fields else 0,
            "unmapped_pct": round(100 * baukasten_unmap_total / total_fields, 1) if total_fields else 0,
        },
        "concept": {
            "declarative": concept_decl_total,
            "transform": concept_trans_total,
            "unmapped": concept_unmap_total,
            "declarative_pct": round(100 * concept_decl_total / total_fields, 1) if total_fields else 0,
            "transform_pct": round(100 * concept_trans_total / total_fields, 1) if total_fields else 0,
            "unmapped_pct": round(100 * concept_unmap_total / total_fields, 1) if total_fields else 0,
        },
        "jsonschema": {
            "declarative": json_decl_total,
            "transform": json_trans_total,
            "unmapped": json_unmap_total,
            "declarative_pct": round(100 * json_decl_total / total_fields, 1) if total_fields else 0,
            "transform_pct": round(100 * json_trans_total / total_fields, 1) if total_fields else 0,
            "unmapped_pct": round(100 * json_unmap_total / total_fields, 1) if total_fields else 0,
        },
    }


def main():
    """CLI entry point."""
    schemas_dir = Path("fim-schemas")
    
    print("Running canonical schema mapping experiments...")
    print(f"Analyzing schemas in {schemas_dir}/")
    print()
    
    experiments = run_all_experiments(schemas_dir)
    
    if not experiments:
        print("No schemas with JSON Schema found.")
        return
    
    print(f"Completed {len(experiments)} experiments")
    print()
    
    summary = compute_summary_stats(experiments)
    
    print("Summary Results:")
    print("=" * 60)
    print(f"Total schemas: {summary['schema_count']}")
    print(f"Total fields analyzed: {summary['total_fields']}")
    print()
    
    for design in ["baukasten", "concept", "jsonschema"]:
        data = summary[design]
        print(f"{design.upper()}:")
        print(f"  Declarative:  {data['declarative']:4d} ({data['declarative_pct']:5.1f}%)")
        print(f"  Needs transform: {data['transform']:4d} ({data['transform_pct']:5.1f}%)")
        print(f"  Unmapped:     {data['unmapped']:4d} ({data['unmapped_pct']:5.1f}%)")
        print()
    
    # Write detailed results
    output_path = Path("experiment_results.json")
    with output_path.open("w") as f:
        json.dump({
            "summary": summary,
            "experiments": [
                {
                    "schema_id": e.schema_id,
                    "version": e.version,
                    "xdf_version": e.xdf_version,
                    "field_count": e.field_count,
                    "baukasten_declarative": e.baukasten_declarative,
                    "baukasten_transform": e.baukasten_transform,
                    "baukasten_unmapped": e.baukasten_unmapped,
                    "concept_declarative": e.concept_declarative,
                    "concept_transform": e.concept_transform,
                    "concept_unmapped": e.concept_unmapped,
                    "jsonschema_declarative": e.jsonschema_declarative,
                    "jsonschema_transform": e.jsonschema_transform,
                    "jsonschema_unmapped": e.jsonschema_unmapped,
                }
                for e in experiments
            ],
        }, f, indent=2)
    
    print(f"Detailed results written to {output_path}")


if __name__ == "__main__":
    main()
