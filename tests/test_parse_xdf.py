"""Tests for consolidated XDF 2.0 and 3.0.0 XML parsing and CLI entrypoints."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from kivp_adapter.parse_xdf import FieldId, compute_stats, parse_xdf_file


def test_parse_xdf2_schwerbehindertenausweis_exact():
    schema = parse_xdf_file(Path("fim-schemas/S00000138_1.0/xdf.xml"))

    assert schema.schema_id == "S00000138"
    assert schema.version == "1.0"
    assert schema.xdf_version == "2.0"

    stats = compute_stats(schema)
    assert stats["field_count"] == 18
    assert stats["group_count"] == 4
    assert stats["regel_count"] == 4
    assert stats["max_depth"] == 3
    assert len(schema.root_nodes) > 0

    family_name = schema.fields[FieldId("F00000013", "1.5")]
    assert family_name.praezisierung_dict() == {"maxLength": "120", "minLength": "1"}
    assert family_name.datentyp == "text"
    assert family_name.feldart == "input"


def test_parse_xdf3_schwerbehindertenausweis_exact():
    schema = parse_xdf_file(Path("fim-schemas/S00000000138_1.2.0/xdf.xml"))

    assert schema.schema_id == "S00000000138"
    assert schema.version == "1.2.0"
    assert schema.xdf_version == "3.0.0"

    stats = compute_stats(schema)
    assert stats["field_count"] == 18
    assert stats["group_count"] == 4
    assert stats["regel_count"] == 4
    assert stats["max_depth"] == 3

    family_name = schema.fields[FieldId("F00000000013", "1.5.0")]
    assert family_name.praezisierung_dict() == {"maxLength": "120", "minLength": "1"}
    assert all(r.rule_type == "K" for r in schema.regeln)
    assert all(r.definition for r in schema.regeln)


def test_parse_wohngeld_preserves_deep_nesting_and_nested_rules():
    schema = parse_xdf_file(Path("fim-schemas/S00000159_1.4/xdf.xml"))
    stats = compute_stats(schema)

    assert stats["field_count"] == 173
    assert stats["group_count"] == 107
    assert stats["regel_count"] == 119
    assert stats["max_depth"] == 10


def test_parse_inline_werte_extracts_codes_and_names():
    schema = parse_xdf_file(Path("fim-schemas/S00000000094_1.2.0/xdf.xml"))
    stats = compute_stats(schema)

    assert stats["fields_with_inline_werte"] == 3
    inline_fields = [f for f in schema.fields.values() if f.inline_werte]
    assert len(inline_fields) == 3
    first_codes = [v.code for v in inline_fields[0].inline_werte]
    assert first_codes == ["001", "002"]
    assert inline_fields[0].inline_werte[0].name is not None


def test_packaged_cli_scripts_accept_help():
    for module in (
        "kivp_adapter.fetch_catalog",
        "kivp_adapter.fetch_samples",
        "kivp_adapter.profile_schemas",
    ):
        proc = subprocess.run(
            [sys.executable, "-m", module, "--help"],
            capture_output=True,
            text=True,
            check=False,
        )
        assert proc.returncode == 0, f"{module} --help failed: {proc.stderr}"
