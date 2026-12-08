"""Tests for the pure declarative mapping engine against real generated FIM schemas."""
from __future__ import annotations

from pathlib import Path

from kivp_adapter.mapping import (
    apply_mapping,
    load_mapping_spec,
    parse_mapping_spec,
)
from kivp_adapter.parse_xdf import parse_xdf_file
from kivp_adapter.schema_gen import generate_hybrid_json_schema


def _schwb_schema() -> dict:
    parsed = parse_xdf_file(Path("fim-schemas/S00000000138_1.2.0/xdf.xml"))
    return generate_hybrid_json_schema(parsed)


def _sample_canonical_payload(*, with_proxy: bool = False) -> dict:
    payload: dict = {
        "applicant": {
            "familienname": "Musterfrau",
            "vornamen": "Erika",
            "geschlecht": "female",
            "geburtsdatum": "1984-07-19",
            "staatsangehoerigkeit": ["DE"],
            "address": {
                "strasse": "Lindenallee",
                "hausnummer": "42",
                "postleitzahl": "10115",
                "ort": "Berlin",
            },
        },
        "application": {
            "is_proxy": with_proxy,
            "mobility_exemption": False,
        },
        "attachments": {
            "feststellungsbescheid": {
                "attachment_id": "36a6f99b-b251-40b3-b20f-d32af8108351",
                "filename": "bescheid.pdf",
                "mime_type": "application/pdf",
            },
            "lichtbild": {
                "attachment_id": "82050376-a506-4d25-8fad-ebfbb74e2f10",
                "filename": "passbild.jpg",
                "mime_type": "image/jpeg",
            },
        },
    }
    if with_proxy:
        payload["proxy"] = {
            "familienname": "Vertreter",
            "vornamen": "Max",
            "vollmacht": {
                "attachment_id": "45413e64-6635-4836-a46f-162e5abe6731",
                "filename": "vollmacht.pdf",
                "mime_type": "application/pdf",
            },
            "address": {
                "strasse": "Hauptstraße",
                "postleitzahl": "20095",
                "ort": "Hamburg",
            },
        }
    return payload


def test_schwerbehindertenausweis_mapping_validates_against_generated_hybrid_schema():
    spec = load_mapping_spec(Path("mappings/schwerbehindertenausweis_s00000000138.yaml"))
    schema = _schwb_schema()

    result = apply_mapping(spec, _sample_canonical_payload(with_proxy=False), target_schema=schema)

    assert result.validation_errors == ()
    assert result.escalations == ()
    assert result.is_valid
    assert len(result.attachments) == 2

    applicant = result.payload["G00000000855V1.0.0"]
    assert applicant["F00000000013V1.5.0"] == "Musterfrau"
    assert applicant["F00000001750V1.5.0"] == "w"
    assert applicant["F00000000039V2.1.0"] == ["000"]
    assert applicant["G00000000234V1.8.0"] == {
        "F00000000440V1.3.0": 19,
        "F00000000441V1.2.0": 7,
        "F00000000204V1.2.0": 1984,
    }
    assert "G00000001288V1.0.0" not in result.payload


def test_conditional_proxy_group_maps_and_validates():
    spec = load_mapping_spec(Path("mappings/schwerbehindertenausweis_s00000000138.yaml"))
    schema = _schwb_schema()

    result = apply_mapping(spec, _sample_canonical_payload(with_proxy=True), target_schema=schema)

    assert result.validation_errors == ()
    assert result.is_valid
    assert len(result.attachments) == 3
    assert result.payload["G00000001288V1.0.0"]["F00000000013V1.5.0"] == "Vertreter"


def test_invalid_postal_code_fails_schema_validation():
    spec = load_mapping_spec(Path("mappings/schwerbehindertenausweis_s00000000138.yaml"))
    schema = _schwb_schema()
    bad = _sample_canonical_payload()
    bad["applicant"]["address"]["postleitzahl"] = "00000"

    result = apply_mapping(spec, bad, target_schema=schema)

    assert not result.is_valid
    assert any("F00000000054V1.3.0" in e for e in result.validation_errors)


def test_date_compose_and_wasm_escalation_seam():
    spec = parse_mapping_spec({
        "name": "provider_custom_demo",
        "version": "1.0.0",
        "target_schema_id": "CUSTOM",
        "target_schema_version": "1.0",
        "public_service_urn": "urn:de:fim:leika:leistung:99015004037000",
        "public_service_name": "Demo",
        "rules": [
            {
                "id": "compose_birth_date",
                "kind": "date_compose",
                "day_source": "birth.day",
                "month_source": "birth.month",
                "year_source": "birth.year",
                "target": "/applicant/birthDate",
                "required": True,
            },
            {
                "id": "custom_gdb_score",
                "kind": "wasm",
                "source": "medical.diagnoses",
                "target": "/provider/computedGdb",
                "wasm_module": "transforms/gdb_calculator.wasm",
                "wasm_reason": "Provider requires custom weighted scoring across multiple diagnoses",
            },
        ],
    })

    result = apply_mapping(spec, {"birth": {"day": 5, "month": 3, "year": 1990}})

    assert result.payload == {"applicant": {"birthDate": "1990-03-05"}}
    assert result.validation_errors == ()
    assert len(result.escalations) == 1
    assert result.escalations[0].wasm_module == "transforms/gdb_calculator.wasm"
    assert not result.is_valid
