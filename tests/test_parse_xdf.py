"""Tests for XDF parsing."""
from pathlib import Path

from kivp_adapter.parse_xdf import parse_xdf_file, compute_stats


def test_parse_xdf2_schema():
    """Parse an XDF 2.0 schema."""
    sample_path = Path("fim-schemas/S00000138_1.0/xdf.xml")
    if not sample_path.exists():
        return  # Skip if samples not downloaded
    
    schema = parse_xdf_file(str(sample_path))
    
    assert schema.schema_id == "S00000138"
    assert schema.version == "1.0"
    assert schema.xdf_version == "2.0"
    assert len(schema.fields) > 0
    assert len(schema.groups) >= 0
    
    stats = compute_stats(schema)
    assert stats["field_count"] == len(schema.fields)
    assert stats["max_depth"] > 0


def test_parse_xdf3_schema():
    """Parse an XDF 3.0.0 schema."""
    sample_path = Path("fim-schemas/S00000000138_1.2.0/xdf.xml")
    if not sample_path.exists():
        return  # Skip if samples not downloaded
    
    schema = parse_xdf_file(str(sample_path))
    
    assert schema.schema_id == "S00000000138"
    assert schema.version == "1.2.0"
    assert schema.xdf_version == "3.0.0"
    assert len(schema.fields) > 0
    assert len(schema.groups) >= 0
    
    stats = compute_stats(schema)
    assert stats["field_count"] == len(schema.fields)
    assert stats["max_depth"] > 0
