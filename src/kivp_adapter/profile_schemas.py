"""Profile downloaded FIM Stammdatenschemata and summarize counts from parsed XML."""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from .parse_xdf import ParsedSchema, compute_stats, parse_xdf_file

DEFAULT_SCHEMAS_DIR = Path("fim-schemas")


@dataclass(frozen=True)
class SchemaProfileSummary:
    schema_count: int
    xdf2_count: int
    xdf3_count: int
    with_portal_json_schema: int
    total_field_occurrences: int
    total_group_occurrences: int
    total_rule_occurrences: int
    median_fields: float
    mean_fields: float
    max_depth: int
    fields_with_codelist: int
    fields_with_inline_werte: int
    datentyp_counts: tuple[tuple[str, int], ...]
    feldart_counts: tuple[tuple[str, int], ...]


def summarize_corpus(schemas_dir: Path) -> SchemaProfileSummary:
    parsed: list[ParsedSchema] = []
    with_json_schema = 0

    for folder in sorted(schemas_dir.iterdir()):
        if not folder.is_dir():
            continue
        xdf_path = folder / "xdf.xml"
        if not xdf_path.exists():
            continue
        parsed.append(parse_xdf_file(xdf_path))
        if (folder / "schema.json").exists():
            with_json_schema += 1

    if not parsed:
        raise ValueError(f"No xdf.xml files found in {schemas_dir}")

    field_counts = [len(s.fields) for s in parsed]
    datentyp_totals: Counter[str] = Counter()
    feldart_totals: Counter[str] = Counter()
    codelist_total = 0
    werte_total = 0

    for schema in parsed:
        st = compute_stats(schema)
        datentyp_totals.update(st["datentyp"])  # type: ignore[arg-type]
        feldart_totals.update(st["feldart"])  # type: ignore[arg-type]
        codelist_total += int(st["fields_with_codelist"])
        werte_total += int(st["fields_with_inline_werte"])

    return SchemaProfileSummary(
        schema_count=len(parsed),
        xdf2_count=sum(1 for s in parsed if s.xdf_version == "2.0"),
        xdf3_count=sum(1 for s in parsed if s.xdf_version == "3.0.0"),
        with_portal_json_schema=with_json_schema,
        total_field_occurrences=sum(field_counts),
        total_group_occurrences=sum(len(s.groups) for s in parsed),
        total_rule_occurrences=sum(len(s.regeln) for s in parsed),
        median_fields=float(statistics.median(field_counts)),
        mean_fields=round(statistics.mean(field_counts), 1),
        max_depth=max(s.max_nesting_depth for s in parsed),
        fields_with_codelist=codelist_total,
        fields_with_inline_werte=werte_total,
        datentyp_counts=tuple(datentyp_totals.most_common()),
        feldart_counts=tuple(feldart_totals.most_common()),
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Profile parsed FIM XDF schemas.")
    parser.add_argument("--schemas-dir", type=Path, default=DEFAULT_SCHEMAS_DIR)
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON summary")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        summary = summarize_corpus(args.schemas_dir)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    payload = {
        "schema_count": summary.schema_count,
        "xdf2_count": summary.xdf2_count,
        "xdf3_count": summary.xdf3_count,
        "with_portal_json_schema": summary.with_portal_json_schema,
        "total_field_occurrences": summary.total_field_occurrences,
        "total_group_occurrences": summary.total_group_occurrences,
        "total_rule_occurrences": summary.total_rule_occurrences,
        "median_fields": summary.median_fields,
        "mean_fields": summary.mean_fields,
        "max_depth": summary.max_depth,
        "fields_with_codelist": summary.fields_with_codelist,
        "fields_with_inline_werte": summary.fields_with_inline_werte,
        "datentyp": dict(summary.datentyp_counts),
        "feldart": dict(summary.feldart_counts),
    }

    if args.as_json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print(
            f"Profiled {summary.schema_count} schemas "
            f"(XDF2={summary.xdf2_count}, XDF3={summary.xdf3_count}, "
            f"portal JSON Schema={summary.with_portal_json_schema})"
        )
        print(
            f"Fields={summary.total_field_occurrences} "
            f"(median={summary.median_fields}, mean={summary.mean_fields}), "
            f"Groups={summary.total_group_occurrences}, "
            f"Rules={summary.total_rule_occurrences}, "
            f"MaxDepth={summary.max_depth}"
        )
        print(
            f"CodeLists={summary.fields_with_codelist}, "
            f"InlineWerte={summary.fields_with_inline_werte}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
