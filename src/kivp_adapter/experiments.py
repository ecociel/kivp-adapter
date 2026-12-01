"""Experiments measuring canonical schema mapping coverage.

Updated to measure true canonicalization: how many field occurrences map to
concepts shared across >=2 and >=5 schemas, vs provider-specific fields.

Parses all 50 XDF files directly (not dependent on JSON Schema converter).
"""
from __future__ import annotations

import json
from pathlib import Path

from .cross_schema_analysis import (
    analyze_xdf2_xdf3_pairs,
    compute_concept_frequencies_baukasten,
    compute_concept_frequencies_jsonschema,
    compute_concept_frequencies_vocabulary,
    compute_cross_schema_stats,
    parse_all_schemas,
)


def main():
    """Run all experiments and report results."""
    schemas_dir = Path("fim-schemas")
    
    print("Parsing all XDF files...")
    parsed_schemas = parse_all_schemas(schemas_dir)
    
    if not parsed_schemas:
        print("No XDF files found!")
        return
    
    print(f"Parsed {len(parsed_schemas)} schemas")
    
    # Compute total field occurrences across all schemas
    total_field_occurrences = sum(len(s.fields) for s in parsed_schemas)
    
    print(f"Total field occurrences: {total_field_occurrences}")
    print()
    
    # Compute concept frequencies for each design
    print("Computing concept frequencies...")
    
    baukasten_freqs = compute_concept_frequencies_baukasten(parsed_schemas)
    concept_freqs = compute_concept_frequencies_vocabulary(parsed_schemas)
    jsonschema_freqs = compute_concept_frequencies_jsonschema(parsed_schemas)
    
    # Compute cross-schema statistics
    baukasten_stats = compute_cross_schema_stats(baukasten_freqs, total_field_occurrences)
    concept_stats = compute_cross_schema_stats(concept_freqs, total_field_occurrences)
    jsonschema_stats = compute_cross_schema_stats(jsonschema_freqs, total_field_occurrences)
    
    # Analyze XDF2/XDF3 pairs
    print("Analyzing XDF2/XDF3 pair consistency...")
    pair_analysis = analyze_xdf2_xdf3_pairs(parsed_schemas)
    
    # Print summary
    print()
    print("=" * 80)
    print("CANONICAL SCHEMA MAPPING EXPERIMENTS - RESULTS")
    print("=" * 80)
    print()
    print(f"Schemas analyzed: {len(parsed_schemas)}")
    print(f"Total field occurrences: {total_field_occurrences}")
    print()
    
    print("Cross-Schema Canonicalization Coverage:")
    print("-" * 80)
    print()
    
    print("BAUKASTEN (FIM Group-Based):")
    print(f"  Shared by ≥2 schemas: {baukasten_stats.shared_2plus:4d} ({baukasten_stats.shared_2plus_pct:5.1f}%)")
    print(f"  Shared by ≥5 schemas: {baukasten_stats.shared_5plus:4d} ({baukasten_stats.shared_5plus_pct:5.1f}%)")
    print(f"  Provider-specific:    {baukasten_stats.provider_specific:4d} ({baukasten_stats.provider_specific_pct:5.1f}%)")
    print()
    
    print("CONCEPT VOCABULARY (Semantic):")
    print(f"  Shared by ≥2 schemas: {concept_stats.shared_2plus:4d} ({concept_stats.shared_2plus_pct:5.1f}%)")
    print(f"  Shared by ≥5 schemas: {concept_stats.shared_5plus:4d} ({concept_stats.shared_5plus_pct:5.1f}%)")
    print(f"  Provider-specific:    {concept_stats.provider_specific:4d} ({concept_stats.provider_specific_pct:5.1f}%)")
    print()
    
    print("JSON-SCHEMA (Structural + Field ID Reuse):")
    print(f"  Shared by ≥2 schemas: {jsonschema_stats.shared_2plus:4d} ({jsonschema_stats.shared_2plus_pct:5.1f}%)")
    print(f"  Shared by ≥5 schemas: {jsonschema_stats.shared_5plus:4d} ({jsonschema_stats.shared_5plus_pct:5.1f}%)")
    print(f"  Provider-specific:    {jsonschema_stats.provider_specific:4d} ({jsonschema_stats.provider_specific_pct:5.1f}%)")
    print()
    
    print("XDF2/XDF3 Pair Consistency:")
    print("-" * 80)
    for name, data in pair_analysis.items():
        if "error" in data:
            print(f"\n{name}: {data['error']}")
            continue
        
        print(f"\n{name}:")
        print(f"  XDF2 ({data['xdf2_id']}): {data['xdf2_field_count']} fields, {data['xdf2_baukasten_concepts']} Baukasten concepts")
        print(f"  XDF3 ({data['xdf3_id']}): {data['xdf3_field_count']} fields, {data['xdf3_baukasten_concepts']} Baukasten concepts")
        print(f"  Common Baukasten concepts: {data['common_baukasten_concepts']}")
        print(f"  Baukasten overlap: {data['baukasten_overlap_pct']}%")
    
    print()
    print("=" * 80)
    
    # Write detailed results
    output = {
        "summary": {
            "schemas": len(parsed_schemas),
            "total_field_occurrences": total_field_occurrences,
            "baukasten": {
                "shared_2plus": baukasten_stats.shared_2plus,
                "shared_5plus": baukasten_stats.shared_5plus,
                "provider_specific": baukasten_stats.provider_specific,
                "shared_2plus_pct": baukasten_stats.shared_2plus_pct,
                "shared_5plus_pct": baukasten_stats.shared_5plus_pct,
                "provider_specific_pct": baukasten_stats.provider_specific_pct,
            },
            "concept": {
                "shared_2plus": concept_stats.shared_2plus,
                "shared_5plus": concept_stats.shared_5plus,
                "provider_specific": concept_stats.provider_specific,
                "shared_2plus_pct": concept_stats.shared_2plus_pct,
                "shared_5plus_pct": concept_stats.shared_5plus_pct,
                "provider_specific_pct": concept_stats.provider_specific_pct,
            },
            "jsonschema": {
                "shared_2plus": jsonschema_stats.shared_2plus,
                "shared_5plus": jsonschema_stats.shared_5plus,
                "provider_specific": jsonschema_stats.provider_specific,
                "shared_2plus_pct": jsonschema_stats.shared_2plus_pct,
                "shared_5plus_pct": jsonschema_stats.shared_5plus_pct,
                "provider_specific_pct": jsonschema_stats.provider_specific_pct,
            },
        },
        "xdf2_xdf3_pairs": pair_analysis,
        "concept_frequencies": {
            "baukasten": {
                concept: {
                    "schema_count": cf.schema_count,
                    "field_count": cf.field_count,
                }
                for concept, cf in sorted(baukasten_freqs.items(), key=lambda x: x[1].schema_count, reverse=True)
            },
            "top_shared_field_ids": {
                field_id: {
                    "schema_count": cf.schema_count,
                    "field_count": cf.field_count,
                }
                for field_id, cf in sorted(jsonschema_freqs.items(), key=lambda x: x[1].schema_count, reverse=True)[:50]
            },
        },
    }
    
    output_path = Path("experiment_results.json")
    with output_path.open("w") as f:
        json.dump(output, f, indent=2)
    
    print(f"Detailed results written to {output_path}")
    print()


if __name__ == "__main__":
    main()
