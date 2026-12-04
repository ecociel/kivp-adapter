"""Cross-schema concept frequency analysis.

Measures how many fields map to concepts shared across multiple schemas,
which is the true test of canonicalization (not preservation).
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import NamedTuple

from .canonical import BAUKASTEN_FIELDS, CONCEPT_VOCABULARY, identify_baukasten_field
from .parse_xdf import FieldId, ParsedSchema, parse_xdf_file


class ConceptFrequency(NamedTuple):
    """Frequency of a canonical concept across schemas."""
    concept_id: str
    schema_count: int  # Number of schemas containing this concept
    field_count: int   # Total field occurrences across all schemas


@dataclass(frozen=True)
class CrossSchemaStats:
    """Cross-schema canonicalization statistics."""
    total_schemas: int
    total_field_occurrences: int
    
    # Fields mapping to concepts shared by >= N schemas
    shared_2plus: int  # >= 2 schemas
    shared_5plus: int  # >= 5 schemas
    provider_specific: int  # Unique to 1 schema
    
    shared_2plus_pct: float
    shared_5plus_pct: float
    provider_specific_pct: float


def compute_concept_frequencies_baukasten(
    parsed_schemas: list[ParsedSchema],
) -> dict[str, ConceptFrequency]:
    """Compute how often each Baukasten concept appears across schemas."""
    concept_to_schemas: dict[str, set[str]] = defaultdict(set)
    concept_to_count: dict[str, int] = Counter()
    
    for schema in parsed_schemas:
        schema_id = f"{schema.schema_id}_{schema.version}"
        
        for field_id, field in schema.fields.items():
            # Try unversioned match
            unversioned = field_id.id
            
            baukasten = identify_baukasten_field(field_id.id)
            if baukasten is None:
                baukasten = identify_baukasten_field(unversioned)
            
            if baukasten:
                concept_to_schemas[baukasten.semantic_name].add(schema_id)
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
    """Compute how often each semantic concept appears across schemas."""
    concept_to_schemas: dict[str, set[str]] = defaultdict(set)
    concept_to_count: dict[str, int] = Counter()
    
    for schema in parsed_schemas:
        schema_id = f"{schema.schema_id}_{schema.version}"
        
        for field_id, field in schema.fields.items():
            # Semantic matching (heuristic)
            field_name = (field.name or "").lower()
            
            for concept in CONCEPT_VOCABULARY:
                concept_parts = concept.label_de.lower().split()
                if any(part in field_name for part in concept_parts if len(part) > 3):
                    concept_to_schemas[concept.id].add(schema_id)
                    concept_to_count[concept.id] += 1
                    break  # Take first match only
    
    return {
        concept: ConceptFrequency(
            concept_id=concept,
            schema_count=len(schemas),
            field_count=concept_to_count[concept],
        )
        for concept, schemas in concept_to_schemas.items()
    }


def compute_concept_frequencies_jsonschema(
    parsed_schemas: list[ParsedSchema],
) -> dict[str, ConceptFrequency]:
    """Compute concept frequency for JSON-Schema based design.
    
    For JSON Schema, a 'concept' is a field ID that appears in multiple schemas.
    This measures true canonicalization, not just preservation.
    """
    field_id_to_schemas: dict[str, set[str]] = defaultdict(set)
    field_id_to_count: dict[str, int] = Counter()
    
    for schema in parsed_schemas:
        schema_id = f"{schema.schema_id}_{schema.version}"
        
        for field_id, field in schema.fields.items():
            # Normalize to unversioned ID for cross-schema comparison
            unversioned = field_id.id
            
            field_id_to_schemas[unversioned].add(schema_id)
            field_id_to_count[unversioned] += 1
    
    return {
        field_id: ConceptFrequency(
            concept_id=field_id,
            schema_count=len(schemas),
            field_count=field_id_to_count[field_id],
        )
        for field_id, schemas in field_id_to_schemas.items()
    }


def compute_cross_schema_stats(
    concept_frequencies: dict[str, ConceptFrequency],
    total_field_occurrences: int,
) -> CrossSchemaStats:
    """Compute cross-schema statistics from concept frequencies."""
    shared_2plus = sum(
        cf.field_count for cf in concept_frequencies.values() if cf.schema_count >= 2
    )
    shared_5plus = sum(
        cf.field_count for cf in concept_frequencies.values() if cf.schema_count >= 5
    )
    provider_specific = sum(
        cf.field_count for cf in concept_frequencies.values() if cf.schema_count == 1
    )
    
    total_schemas = max(cf.schema_count for cf in concept_frequencies.values()) if concept_frequencies else 0
    
    return CrossSchemaStats(
        total_schemas=total_schemas,
        total_field_occurrences=total_field_occurrences,
        shared_2plus=shared_2plus,
        shared_5plus=shared_5plus,
        provider_specific=provider_specific,
        shared_2plus_pct=round(100 * shared_2plus / total_field_occurrences, 1) if total_field_occurrences else 0,
        shared_5plus_pct=round(100 * shared_5plus / total_field_occurrences, 1) if total_field_occurrences else 0,
        provider_specific_pct=round(100 * provider_specific / total_field_occurrences, 1) if total_field_occurrences else 0,
    )


def analyze_xdf2_xdf3_pairs(
    parsed_schemas: list[ParsedSchema],
) -> dict[str, dict]:
    """Analyze XDF2/XDF3 pair consistency for the two pairs in the sample."""
    pairs = [
        ("S00000159", "S00000000159", "Wohngeld Mietzuschuss"),
        ("S00000138", "S00000000138", "Schwerbehindertenausweis"),
    ]
    
    results = {}
    
    for xdf2_id, xdf3_id, name in pairs:
        xdf2_schema = next((s for s in parsed_schemas if s.schema_id == xdf2_id), None)
        xdf3_schema = next((s for s in parsed_schemas if s.schema_id == xdf3_id), None)
        
        if not xdf2_schema or not xdf3_schema:
            results[name] = {"error": "Schema not found"}
            continue
        
        # Compute Baukasten concept overlap
        xdf2_concepts = set()
        for field_id in xdf2_schema.fields:
            baukasten = identify_baukasten_field(field_id.id)
            if baukasten:
                xdf2_concepts.add(baukasten.semantic_name)
        
        xdf3_concepts = set()
        for field_id in xdf3_schema.fields:
            baukasten = identify_baukasten_field(field_id.id)
            if baukasten:
                xdf3_concepts.add(baukasten.semantic_name)
        
        common_concepts = xdf2_concepts & xdf3_concepts
        
        results[name] = {
            "xdf2_id": xdf2_id,
            "xdf3_id": xdf3_id,
            "xdf2_field_count": len(xdf2_schema.fields),
            "xdf3_field_count": len(xdf3_schema.fields),
            "xdf2_baukasten_concepts": len(xdf2_concepts),
            "xdf3_baukasten_concepts": len(xdf3_concepts),
            "common_baukasten_concepts": len(common_concepts),
            "baukasten_overlap_pct": round(
                100 * len(common_concepts) / max(len(xdf2_concepts | xdf3_concepts), 1), 1
            ),
        }
    
    return results


def parse_all_schemas(schemas_dir: Path) -> list[ParsedSchema]:
    """Parse all XDF files in the schemas directory."""
    parsed = []
    
    for schema_dir in sorted(schemas_dir.iterdir()):
        if not schema_dir.is_dir():
            continue
        
        xdf_path = schema_dir / "xdf.xml"
        if not xdf_path.exists():
            continue
        
        try:
            schema = parse_xdf_file(str(xdf_path))
            parsed.append(schema)
        except Exception as e:
            print(f"Warning: Failed to parse {schema_dir.name}: {e}")
            continue
    
    return parsed
