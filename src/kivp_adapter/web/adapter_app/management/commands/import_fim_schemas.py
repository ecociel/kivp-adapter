"""Idempotently import FIM XDF schemas and YAML mapping specs into PostgreSQL."""
from __future__ import annotations

from pathlib import Path

import yaml
from django.core.management.base import BaseCommand

from kivp_adapter.canonical import identify_baukasten_field, normalize_fim_id_to_xdf3
from kivp_adapter.mapping import parse_mapping_spec
from kivp_adapter.parse_xdf import parse_xdf_file
from kivp_adapter.schema_gen import generate_hybrid_json_schema
from kivp_adapter.web.adapter_app.models import CanonicalSchema, MappingConfig


class Command(BaseCommand):
    help = "Import FIM XDF schemas (with generated Hybrid JSON Schema) and YAML mappings into PostgreSQL."

    def add_arguments(self, parser) -> None:
        parser.add_argument("--schemas-dir", type=Path, default=Path("fim-schemas"))
        parser.add_argument("--mappings-dir", type=Path, default=Path("mappings"))
        parser.add_argument("--only", help="Import a single schema folder name")

    def handle(self, *args, **options) -> None:
        schemas_dir: Path = options["schemas_dir"]
        mappings_dir: Path = options["mappings_dir"]
        only: str | None = options.get("only")

        folders = [
            d for d in sorted(schemas_dir.iterdir()) if d.is_dir() and (d / "xdf.xml").exists()
        ]
        if only:
            folders = [d for d in folders if d.name == only]

        imported_schemas = 0
        for folder in folders:
            parsed = parse_xdf_file(folder / "xdf.xml")
            hybrid = generate_hybrid_json_schema(parsed)
            baukasten_names = sorted(
                {
                    b.semantic_name
                    for fid in parsed.fields
                    if (b := identify_baukasten_field(fid.id)) is not None
                }
            )
            sid = parsed.schema_id or folder.name
            ver = parsed.version or "0"
            CanonicalSchema.objects.update_or_create(
                schema_id=sid,
                version=ver,
                defaults={
                    "schema_id_xdf3": normalize_fim_id_to_xdf3(sid),
                    "xdf_version": parsed.xdf_version or "",
                    "name": parsed.name or sid,
                    "field_count": len(parsed.fields),
                    "group_count": len(parsed.groups),
                    "rule_count": len(parsed.regeln),
                    "max_depth": parsed.max_nesting_depth,
                    "leistungsschluessel": list(parsed.leistungsschluessel_in_xml),
                    "baukasten_fields": baukasten_names,
                    "hybrid_json_schema": hybrid,
                },
            )
            imported_schemas += 1

        imported_mappings = 0
        if mappings_dir.exists():
            for yaml_path in sorted(mappings_dir.glob("*.yaml")):
                spec_yaml = yaml_path.read_text(encoding="utf-8")
                raw = yaml.safe_load(spec_yaml)
                spec = parse_mapping_spec(raw)
                target = CanonicalSchema.objects.filter(
                    schema_id=spec.target_schema_id,
                    version=spec.target_schema_version,
                ).first()
                if target is None:
                    continue
                MappingConfig.objects.update_or_create(
                    name=spec.name,
                    version=spec.version,
                    defaults={
                        "target_schema": target,
                        "public_service_urn": spec.public_service_urn,
                        "public_service_name": spec.public_service_name,
                        "spec_yaml": spec_yaml,
                        "spec_json": raw,
                        "is_active": True,
                    },
                )
                imported_mappings += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Imported {imported_schemas} canonical schema(s) and {imported_mappings} mapping config(s)."
            )
        )
