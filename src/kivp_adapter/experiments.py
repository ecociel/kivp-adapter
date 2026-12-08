"""Run FIM canonical-schema experiments, corpus blind-spot audit, and schema validation."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .cross_schema_analysis import (
    analyze_xdf2_xdf3_pairs,
    audit_corpus_blind_spots,
    compute_concept_frequencies_baukasten,
    compute_concept_frequencies_jsonschema,
    compute_concept_frequencies_vocabulary,
    compute_cross_schema_stats,
    parse_all_schemas,
)
from .schema_gen import generate_hybrid_json_schema


def run_experiments(schemas_dir: Path, *, output_path: Path | None = Path("experiment_results.json")) -> dict:
    parsed_schemas = parse_all_schemas(schemas_dir)
    if not parsed_schemas:
        raise ValueError(f"No XDF files found in {schemas_dir}")

    total_schemas = len(parsed_schemas)
    total_field_occurrences = sum(len(s.fields) for s in parsed_schemas)

    baukasten_freqs = compute_concept_frequencies_baukasten(parsed_schemas)
    concept_freqs = compute_concept_frequencies_vocabulary(parsed_schemas)
    raw_id_freqs = compute_concept_frequencies_jsonschema(parsed_schemas, normalize_xdf2_xdf3=False)
    norm_id_freqs = compute_concept_frequencies_jsonschema(parsed_schemas, normalize_xdf2_xdf3=True)

    baukasten_stats = compute_cross_schema_stats(baukasten_freqs, total_field_occurrences, total_schemas=total_schemas)
    concept_stats = compute_cross_schema_stats(concept_freqs, total_field_occurrences, total_schemas=total_schemas)
    raw_id_stats = compute_cross_schema_stats(raw_id_freqs, total_field_occurrences, total_schemas=total_schemas)
    norm_id_stats = compute_cross_schema_stats(norm_id_freqs, total_field_occurrences, total_schemas=total_schemas)

    pair_analysis = analyze_xdf2_xdf3_pairs(parsed_schemas)
    blind_spots = audit_corpus_blind_spots(parsed_schemas, schemas_dir)

    hybrid_valid_count = 0
    for schema in parsed_schemas:
        generate_hybrid_json_schema(schema)
        hybrid_valid_count += 1

    def _stats_dict(st) -> dict:
        return {
            "total_schemas": st.total_schemas,
            "mapped_occurrences": st.mapped_occurrences,
            "unmapped_occurrences": st.unmapped_occurrences,
            "shared_2plus": st.shared_2plus,
            "shared_5plus": st.shared_5plus,
            "provider_specific": st.provider_specific,
            "shared_2plus_pct": st.shared_2plus_pct,
            "shared_5plus_pct": st.shared_5plus_pct,
            "provider_specific_pct": st.provider_specific_pct,
            "unmapped_pct": st.unmapped_pct,
        }

    output = {
        "summary": {
            "schemas": total_schemas,
            "total_field_occurrences": total_field_occurrences,
            "hybrid_json_schemas_generated_and_valid": hybrid_valid_count,
            "baukasten": _stats_dict(baukasten_stats),
            "concept": _stats_dict(concept_stats),
            "jsonschema_raw_id": _stats_dict(raw_id_stats),
            "jsonschema_normalized_xdf3_id": _stats_dict(norm_id_stats),
        },
        "xdf2_xdf3_pairs": pair_analysis,
        "corpus_blind_spots": {
            "portal_json_schema_count": blind_spots.portal_json_schema_count,
            "missing_portal_json_schema_ids": list(blind_spots.missing_portal_json_schema_ids),
            "total_rules": blind_spots.total_rules,
            "rules_by_xdf3_type": dict(blind_spots.rules_by_xdf3_type),
            "rules_with_non_empty_script": blind_spots.rules_with_non_empty_script,
            "rules_by_category": dict(blind_spots.rules_by_category),
            "unique_codelist_canonical_urns": blind_spots.unique_codelist_canonical_urns,
            "unique_codelist_versioned_urns": blind_spots.unique_codelist_versioned_urns,
            "codelists_with_multiple_versions": {
                urn: list(vers) for urn, vers in blind_spots.codelists_with_multiple_versions
            },
            "schemas_with_file_fields": blind_spots.schemas_with_file_fields,
            "total_file_field_occurrences": blind_spots.total_file_field_occurrences,
            "file_field_cardinalities": dict(blind_spots.file_field_cardinalities),
        },
        "concept_frequencies": {
            "baukasten": {
                concept: {"schema_count": cf.schema_count, "field_count": cf.field_count}
                for concept, cf in sorted(baukasten_freqs.items(), key=lambda x: x[1].schema_count, reverse=True)
            },
            "top_shared_normalized_field_ids": {
                fid: {"schema_count": cf.schema_count, "field_count": cf.field_count}
                for fid, cf in sorted(norm_id_freqs.items(), key=lambda x: x[1].schema_count, reverse=True)[:50]
            },
        },
    }

    if output_path is not None:
        output_path.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    return output


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run KIVP canonical schema experiments.")
    parser.add_argument("--schemas-dir", type=Path, default=Path("fim-schemas"))
    parser.add_argument("--output", type=Path, default=Path("experiment_results.json"))
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    output = run_experiments(args.schemas_dir, output_path=args.output)
    summary = output["summary"]
    print(f"Schemas analyzed: {summary['schemas']}")
    print(f"Total field occurrences: {summary['total_field_occurrences']}")
    print(f"Hybrid JSON Schemas generated & valid: {summary['hybrid_json_schemas_generated_and_valid']}/{summary['schemas']}")
    for label, key in (
        ("Baukasten", "baukasten"),
        ("Concept Vocabulary", "concept"),
        ("FIM Field ID (raw)", "jsonschema_raw_id"),
        ("FIM Field ID (XDF2/XDF3 normalized)", "jsonschema_normalized_xdf3_id"),
    ):
        s = summary[key]
        print(
            f"  {label:36s} >=2: {s['shared_2plus']:4d} ({s['shared_2plus_pct']:5.1f}%) | "
            f">=5: {s['shared_5plus']:4d} ({s['shared_5plus_pct']:5.1f}%) | "
            f"unique: {s['provider_specific']:4d} ({s['provider_specific_pct']:5.1f}%) | "
            f"unmapped: {s['unmapped_occurrences']:4d} ({s['unmapped_pct']:5.1f}%)"
        )
    for pair_name, p in output["xdf2_xdf3_pairs"].items():
        print(
            f"  Pair {pair_name}: Baukasten {p['baukasten_overlap_pct']}% "
            f"({p['common_baukasten_concepts']}), Normalized ID {p['normalized_id_xdf3_coverage_pct']}% "
            f"({p['normalized_id_overlap']}/{p['xdf3_field_count']})"
        )
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
