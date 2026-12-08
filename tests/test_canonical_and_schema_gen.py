"""Tests for canonical ID normalization, cross-schema metrics, and Hybrid JSON Schema generation."""
from __future__ import annotations

from pathlib import Path

from jsonschema import Draft202012Validator

from kivp_adapter.canonical import (
    BAUKASTEN_FIELDS,
    fim_id_variants,
    identify_baukasten_field,
    match_semantic_concept,
    normalize_fim_id_to_xdf3,
    to_xdf2_fim_id,
)
from kivp_adapter.cross_schema_analysis import (
    analyze_xdf2_xdf3_pairs,
    compute_concept_frequencies_baukasten,
    compute_cross_schema_stats,
)
from kivp_adapter.parse_xdf import parse_xdf_file
from kivp_adapter.schema_gen import generate_hybrid_json_schema


def test_mechanical_xdf2_xdf3_id_normalization():
    assert normalize_fim_id_to_xdf3("F60000227") == "F60000000227"
    assert normalize_fim_id_to_xdf3("F60000227V1.1") == "F60000000227"
    assert normalize_fim_id_to_xdf3("F60000000227V1.1.0") == "F60000000227"
    assert to_xdf2_fim_id("F60000000227") == "F60000227"
    assert to_xdf2_fim_id("F05001000227") is None
    assert fim_id_variants("S00000138") == ("S00000138", "S00000000138")


def test_all_baukasten_fields_have_both_xdf2_and_xdf3_ids():
    assert len(BAUKASTEN_FIELDS) == 21
    for field in BAUKASTEN_FIELDS:
        assert field.id_xdf2 is not None
        assert field.id_xdf3 is not None
        assert identify_baukasten_field(field.id_xdf2) == field
        assert identify_baukasten_field(field.id_xdf3) == field


def test_semantic_concept_matching_handles_edge_cases():
    assert match_semantic_concept("Ort").id == "address.city"  # type: ignore[union-attr]
    assert match_semantic_concept("Hausnummerzusatz").id == "address.house_number_ext"  # type: ignore[union-attr]
    assert match_semantic_concept("Hausnummer").id == "address.house_number"  # type: ignore[union-attr]
    assert match_semantic_concept("De-Mail-Adresse").id == "contact.demail"  # type: ignore[union-attr]
    assert match_semantic_concept("E-Mail").id == "contact.email"  # type: ignore[union-attr]
    assert match_semantic_concept("Doktorgrade").id == "person.name.title"  # type: ignore[union-attr]


def test_pair_analysis_achieves_full_normalized_overlap():
    schemas = [
        parse_xdf_file(Path("fim-schemas/S00000138_1.0/xdf.xml")),
        parse_xdf_file(Path("fim-schemas/S00000000138_1.2.0/xdf.xml")),
        parse_xdf_file(Path("fim-schemas/S00000159_1.4/xdf.xml")),
        parse_xdf_file(Path("fim-schemas/S00000000159_2.1.0/xdf.xml")),
    ]
    pairs = analyze_xdf2_xdf3_pairs(schemas)

    assert pairs["Wohngeld Mietzuschuss"]["baukasten_overlap_pct"] == 100.0
    assert pairs["Wohngeld Mietzuschuss"]["common_baukasten_concepts"] == 21
    assert pairs["Wohngeld Mietzuschuss"]["normalized_id_xdf3_coverage_pct"] == 100.0
    assert pairs["Schwerbehindertenausweis"]["normalized_id_overlap"] == 18
    assert pairs["Schwerbehindertenausweis"]["normalized_id_xdf3_coverage_pct"] == 100.0


def test_cross_schema_stats_reports_true_total_schemas_and_unmapped():
    schemas = [
        parse_xdf_file(Path("fim-schemas/S00000138_1.0/xdf.xml")),
        parse_xdf_file(Path("fim-schemas/S00000159_1.4/xdf.xml")),
    ]
    freqs = compute_concept_frequencies_baukasten(schemas)
    total_fields = sum(len(s.fields) for s in schemas)
    stats = compute_cross_schema_stats(freqs, total_fields, total_schemas=len(schemas))

    assert stats.total_schemas == 2
    assert stats.mapped_occurrences + stats.unmapped_occurrences == total_fields
    assert stats.unmapped_occurrences > 0


def test_hybrid_schema_generator_handles_portal_converter_failures():
    # S00000000159_2.1.0 and S05000001296_3.2.0 failed the fimportal.de online converter.
    for folder in ("S00000000159_2.1.0", "S05000001296_3.2.0", "S00000000138_1.2.0"):
        parsed = parse_xdf_file(Path("fim-schemas") / folder / "xdf.xml")
        doc = generate_hybrid_json_schema(parsed)
        Draft202012Validator.check_schema(doc)
        assert doc["$schema"] == "https://json-schema.org/draft/2020-12/schema"
        data_fields = [f for f in parsed.fields.values() if f.feldart not in {"label", "locked"}]
        assert len(doc["$defs"]) >= len(data_fields)

    label_schema = generate_hybrid_json_schema(
        parse_xdf_file(Path("fim-schemas/S00000000140_1.4.0/xdf.xml"))
    )
    assert "F00000001432V1.0.0" not in label_schema["$defs"]
    assert "F00000001432V1.0.0" not in label_schema.get("required", [])

    wohngeld_doc = generate_hybrid_json_schema(
        parse_xdf_file(Path("fim-schemas/S00000000159_2.1.0/xdf.xml"))
    )
    familienname_def = next(
        v for k, v in wohngeld_doc["$defs"].items() if k.startswith("F60000000227")
    )
    assert familienname_def["x-kivp-baukasten-id"] == "familienname"
    assert familienname_def["x-kivp-fim-id-xdf2"] == "F60000227"
    assert familienname_def["x-kivp-fim-id-xdf3"] == "F60000000227"

    schwb_doc = generate_hybrid_json_schema(
        parse_xdf_file(Path("fim-schemas/S00000000138_1.2.0/xdf.xml"))
    )
    file_defs = [
        v for v in schwb_doc["$defs"].values() if v.get("x-kivp-datentyp") == "file"
    ]
    assert len(file_defs) == 3
    assert all(d["format"] == "uuid" and d["x-kivp-file-strategy"] == "fit-connect-attachment" for d in file_defs)
