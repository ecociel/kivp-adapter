#!/usr/bin/env python3
"""Profile downloaded FIM Stammdatenschemata and write SAMPLES.md + PROFILE.md.

All names, IDs and counts are taken from the downloaded xdf.xml files (and
meta.json for catalog/API metadata). Nothing is invented.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from parse_xdf import parse_xdf  # noqa: E402

ROOT = Path("/workspace/knowledge/fit-connect/samples")
SCHEMAS = ROOT / "fim-schemas"
TOOLS = Path(__file__).resolve().parent
TZ = ZoneInfo("Europe/Zurich")

# Hauptnummernkreis owners from FIM Datenfelder Fachkonzept 2019
# (cited in /workspace/knowledge/fit-connect/notes/fim.md).
NK_OWNER = {
    "00": "Bundesredaktion",
    "01": "Landesredaktion Schleswig-Holstein",
    "02": "Landesredaktion Hamburg",
    "03": "Landesredaktion Niedersachsen",
    "04": "Landesredaktion Bremen",
    "05": "Landesredaktion Nordrhein-Westfalen",
    "06": "Landesredaktion Hessen",
    "07": "Landesredaktion Rheinland-Pfalz",
    "08": "Landesredaktion Baden-Württemberg",
    "09": "Landesredaktion Bayern",
    "10": "Landesredaktion Saarland",
    "11": "Landesredaktion Berlin",
    "12": "Landesredaktion Brandenburg",
    "13": "Landesredaktion Mecklenburg-Vorpommern",
    "14": "Landesredaktion Sachsen",
    "15": "Landesredaktion Sachsen-Anhalt",
    "16": "Landesredaktion Thüringen",
    "17": "Virtuelle Landesredaktion (Bottom-Up)",
    "60": "FIM-Bausteine / BOB",
    "80": "Testsystem: Schulungssystem",
    "81": "Testsystem: OZG-Referenzsystem",
    "82": "Testsystem: Testrepository",
    "98": "Server-lokale IDs",
    "99": "Dokument-lokale IDs / KATE (Dokumentsteckbriefe)",
}


def owner_for(nummernkreis: str | None, fim_id: str | None) -> str:
    haupt = None
    if nummernkreis and len(nummernkreis) >= 2:
        haupt = nummernkreis[:2]
    elif fim_id and len(fim_id) >= 3:
        haupt = fim_id[1:3]
    if not haupt:
        return "(unknown)"
    label = NK_OWNER.get(haupt, f"Nummernkreis {haupt} (not in 2019 Fachkonzept table)")
    return f"{haupt} — {label}"


def load_rows() -> list[dict]:
    selection = json.loads((TOOLS / "selection.json").read_text(encoding="utf-8"))
    by = {(i["fim_id"], i["fim_version"]): i for i in selection["items"]}
    rows = []
    for folder in sorted(SCHEMAS.iterdir()):
        if not folder.is_dir():
            continue
        meta_p = folder / "meta.json"
        xdf_p = folder / "xdf.xml"
        if not meta_p.exists():
            continue
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        slim_p = folder / "api-slim.json"
        if slim_p.exists():
            slim = json.loads(slim_p.read_text(encoding="utf-8"))
            if "stichwort" in slim and "stichwort" not in meta:
                meta["stichwort"] = slim.get("stichwort")
        parsed = None
        parse_error = None
        if xdf_p.exists():
            try:
                parsed = parse_xdf(xdf_p)
            except Exception as e:  # noqa: BLE001
                parse_error = repr(e)
        sel = by.get((meta.get("fim_id"), meta.get("fim_version")), {})
        lsl = list(meta.get("leistungsschluessel") or [])
        unlabeled = []
        if parsed:
            for x in parsed.leistungsschluessel_in_xml:
                if x not in lsl:
                    lsl.append(x)
            unlabeled = [x for x in parsed.leistungsschluessel_unlabeled if x not in lsl]
        rows.append({
            "folder": folder,
            "meta": meta,
            "parsed": parsed,
            "parse_error": parse_error,
            "selection": sel,
            "leistungsschluessel": lsl,
            "leistungsschluessel_unlabeled": unlabeled,
            "has_schema_json": (folder / "schema.json").exists(),
            "has_xdf": xdf_p.exists(),
            "xdf_bytes": xdf_p.stat().st_size if xdf_p.exists() else 0,
            "schema_json_bytes": (folder / "schema.json").stat().st_size if (folder / "schema.json").exists() else 0,
        })
    return rows


def md_cell(val) -> str:
    if val is None or val == "":
        return "—"
    if isinstance(val, list):
        if not val:
            return "—"
        return ", ".join(str(x) for x in val)
    s = str(val).replace("|", "\\|").replace("\n", " ")
    return s


def write_samples(rows: list[dict]) -> None:
    lines = []
    lines.append("# FIM Stammdatenschema samples")
    lines.append("")
    lines.append(f"Fetched {datetime.now(TZ).strftime('%Y-%m-%d')} (Europe/Zurich) from the public FIM Portal API at https://fimportal.de (OpenAPI 0.26.9).")
    lines.append("Each row is one downloaded Stammdatenschema. Field/group/depth counts are computed from `xdf.xml` by `samples/tools/profile_schemas.py` (via `parse_xdf.py`); they are not guessed.")
    lines.append("")
    lines.append("Selection criteria and the full candidate list live in `samples/tools/selection.json`. The catalog dump used to choose them is `samples/_work/schema-catalog.json` (`GET /api/v1/schemas?is_latest=true`, 1384 latest schemas).")
    lines.append("")
    lines.append("Source URL is the XDatenfelder download: `https://fimportal.de/api/v1/schemas/{S-ID}/{version}/xdf`.")
    lines.append("")
    lines.append("| S-ID | version | name | Leistungsschlüssel | Nummernkreis owner | XDF | fields | groups | max depth | source URL | fetch date |")
    lines.append("| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |")
    for r in rows:
        m = r["meta"]
        p = r["parsed"]
        name = (p.name if p and p.name else None) or m.get("name") or m.get("bezeichnung")
        nk = m.get("nummernkreis")
        owner = owner_for(nk, m.get("fim_id"))
        if nk:
            owner = f"{nk} ({owner})"
        xdf = m.get("xdf_version") or (p.xdf_version_guess if p else "—")
        fc = p.field_count if p else "err"
        gc = p.group_count if p else "err"
        depth = p.max_nesting_depth if p else "err"
        url = (m.get("urls") or {}).get("xdf") or f"https://fimportal.de/api/v1/schemas/{m.get('fim_id')}/{m.get('fim_version')}/xdf"
        lines.append(
            "| "
            + " | ".join([
                md_cell(m.get("fim_id")),
                md_cell(m.get("fim_version")),
                md_cell(name),
                md_cell(r["leistungsschluessel"]),
                md_cell(owner),
                md_cell(xdf),
                md_cell(fc),
                md_cell(gc),
                md_cell(depth),
                md_cell(url),
                md_cell(m.get("fetched")),
            ])
            + " |"
        )
    lines.append("")
    lines.append("## Notes on columns")
    lines.append("")
    lines.append("- **Leistungsschlüssel:** taken from Dokumentsteckbrief → Prozesse (`prozesse[].id` when it is a 14-digit key) and from 14-digit tokens in the XDF XML that are explicitly labelled LeiKa-Nr. / Leistungsschlüssel (e.g. in `beschreibung`). Empty means no such link was present in those public sources. Unlabelled 14-digit tokens, if any, are not put in this column; see PROFILE.md.")
    lines.append("- **Nummernkreis owner:** the five-digit `nummernkreis` from the API, with the two-digit Hauptnummernkreis decoded from the 2019 Fachkonzept table (notes/fim.md). XDF3 Unternummernkreis is the remaining three digits.")
    lines.append("- **fields / groups:** unique F-IDs / G-IDs (id+version) appearing in the schema tree. **max depth:** deepest `struktur` nesting, where the Stammdatenschema itself is depth 1 (its direct children sit at depth 1).")
    lines.append("")
    # per-sample extras: json schema, errors
    lines.append("## JSON Schema and fetch issues")
    lines.append("")
    lines.append("| S-ID | version | schema.json | source | errors |")
    lines.append("| --- | --- | --- | --- | --- |")
    for r in rows:
        m = r["meta"]
        src = m.get("schema_json_source") or ("present" if r["has_schema_json"] else "missing")
        def short_err(e: str) -> str:
            if "413" in e and "Too Large" in e:
                return "POST converter -> 413 Request Entity Too Large (XDF body exceeded the portal nginx limit)"
            if e.startswith("POST converter -> 400:"):
                # keep the JSON detail, trim
                return e[:240] + ("…" if len(e) > 240 else "")
            return e[:300]
        err = "; ".join(short_err(e) for e in (m.get("errors") or [])) or "—"
        if r["parse_error"]:
            err = (err + "; " if err != "—" else "") + f"parse: {r['parse_error']}"
        lines.append(
            f"| {md_cell(m.get('fim_id'))} | {md_cell(m.get('fim_version'))} | "
            f"{'yes ('+str(r['schema_json_bytes'])+' B)' if r['has_schema_json'] else 'no'} | {md_cell(src)} | {md_cell(err)} |"
        )
    lines.append("")
    lines.append("## FIT-Connect metadata schema examples (reference, not FIM samples)")
    lines.append("")
    lines.append("Copied under `samples/fit-connect-metadata-schema/` from `sources/git.fitko.de/metadata-schema@5e5d98cae313/`.")
    lines.append("These are Antragsmetadaten JSON Schemas and example payloads (including templates named kindergeld, ummeldung, schwerbehindertenausweis). They are not Stammdatenschemata and are not counted in the 50.")
    lines.append("")
    (ROOT / "SAMPLES.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


# Recurrence of common concepts: match on names that actually appear, then report IDs.
# Patterns are used only to *select* which of the file-provided names to highlight.
CONCEPT_PATTERNS = {
    "name (Personenname / Familienname / Vorname)": re.compile(
        r"^(name|familienname|nachname|vorname|geburtsname|namensbestandteil)$"
        r"|familienname|nachname|vornamen?|geburtsname|namensbestandteil"
        r"|(?<![a-zäöüß])name(?![a-zäöüß])",
        re.I,
    ),
    "address / Anschrift": re.compile(r"anschrift|stra(ss|ß)e|hausnummer|postleitzahl|\bplz\b|ortsteil|wohnort|\bAdresse\b", re.I),
    "birth date / Geburtsdatum": re.compile(r"geburtsdatum|geburtszeit|geboren|geburtsort|geburtsland", re.I),
    "contact / Kontakt": re.compile(r"telefon|e-?mail|telefax|mobilfunk|kontakt|ansprechpartner", re.I),
}


def _blob(names: dict, name: str | None) -> str:
    parts = [name or ""]
    for v in (names or {}).values():
        parts.append(v)
    return " | ".join(parts)


def write_profile(rows: list[dict]) -> None:
    ok = [r for r in rows if r["parsed"]]
    lines = []
    lines.append("# Profile of the FIM Stammdatenschema sample set")
    lines.append("")
    lines.append(f"Computed {datetime.now(TZ).strftime('%Y-%m-%d %H:%M')} (Europe/Zurich) by `samples/tools/profile_schemas.py` from the downloaded `xdf.xml` files under `samples/fim-schemas/`.")
    lines.append("Every identifier and name below appears in those files or in the accompanying `meta.json` (API). No field names were invented.")
    lines.append("")

    n = len(ok)
    lines.append(f"Parsed schemas: **{n}** of {len(rows)} selected.")
    if any(r["parse_error"] for r in rows):
        lines.append("Parse failures:")
        for r in rows:
            if r["parse_error"]:
                lines.append(f"- {r['meta'].get('fim_id')} {r['meta'].get('fim_version')}: `{r['parse_error']}`")
    lines.append("")

    # size mix
    sizes = sorted((r["parsed"].field_count, r["meta"].get("fim_id"), r["parsed"].name) for r in ok)
    xdf2 = [r for r in ok if (r["meta"].get("xdf_version") or r["parsed"].xdf_version_guess or "").startswith("2")]
    xdf3 = [r for r in ok if (r["meta"].get("xdf_version") or r["parsed"].xdf_version_guess or "").startswith("3")]
    lines.append("## Coverage of this set")
    lines.append("")
    lines.append(f"- XDF 2.0: {len(xdf2)}; XDF 3.0.0: {len(xdf3)}")
    nks = Counter((r["meta"].get("nummernkreis") or "")[:2] for r in ok)
    lines.append("- Hauptnummernkreis: " + ", ".join(f"{k or '?'} ({NK_OWNER.get(k, '?')})={v}" for k, v in sorted(nks.items())))
    lines.append(
        f"- Field-count range: {sizes[0][0]} ({sizes[0][1]} {sizes[0][2]}) … {sizes[-1][0]} ({sizes[-1][1]} {sizes[-1][2]})"
        if sizes else "- no sizes"
    )
    if sizes:
        mid = sizes[len(sizes)//2]
        lines.append(f"- Median field count: {mid[0]}")
        lines.append("- Smallest 5: " + "; ".join(f"{c} {i} ({n})" for c,i,n in sizes[:5]))
        lines.append("- Largest 5: " + "; ".join(f"{c} {i} ({n})" for c,i,n in sizes[-5:]))
    lines.append("")

    # data types
    lines.append("## Data types used (`datentyp`)")
    lines.append("")
    lines.append("Counts are unique fields per schema, then summed / in how many schemas the type appears.")
    lines.append("")
    type_fields = Counter()
    type_schemas = Counter()
    type_by_xdf = {"2.0": Counter(), "3.0.0": Counter()}
    for r in ok:
        typ = r["meta"].get("xdf_version") or r["parsed"].xdf_version_guess or "?"
        typ = "3.0.0" if typ.startswith("3") else ("2.0" if typ.startswith("2") else typ)
        seen = set()
        for f in r["parsed"].fields:
            dt = f.get("datentyp") or "(missing)"
            type_fields[dt] += 1
            seen.add(dt)
            type_by_xdf.setdefault(typ, Counter())[dt] += 1
        for dt in seen:
            type_schemas[dt] += 1
    lines.append("| datentyp | unique fields (sum) | schemas | of which in XDF2 fields | of which in XDF3 fields |")
    lines.append("| --- | ---: | ---: | ---: | ---: |")
    for dt, c in type_fields.most_common():
        lines.append(f"| `{dt}` | {c} | {type_schemas[dt]}/{n} | {type_by_xdf.get('2.0', Counter())[dt]} | {type_by_xdf.get('3.0.0', Counter())[dt]} |")
    lines.append("")

    feld_fields = Counter(); feld_schemas = Counter()
    for r in ok:
        seen=set()
        for f in r["parsed"].fields:
            fa = f.get("feldart") or "(missing)"
            feld_fields[fa]+=1
            seen.add(fa)
        for fa in seen:
            feld_schemas[fa]+=1
    lines.append("## Field kinds (`feldart`)")
    lines.append("")
    lines.append("| feldart | unique fields (sum) | schemas |")
    lines.append("| --- | ---: | ---: |")
    for fa,c in feld_fields.most_common():
        lines.append(f"| `{fa}` | {c} | {feld_schemas[fa]}/{n} |")
    lines.append("")

    # shared groups
    lines.append("## Most frequently reused field groups (G-IDs)")
    lines.append("")
    lines.append("A group is counted once per schema in which its G-ID appears (any version). The name shown is the most common `name` / `bezeichnungEingabe` / `bezeichnung` string attached to that ID in the files.")
    lines.append("")
    group_schemas = defaultdict(set)
    group_names = defaultdict(Counter)
    group_versions = defaultdict(set)
    for r in ok:
        sid = r["meta"].get("fim_id")
        for g in r["parsed"].groups:
            gid = g.get("id")
            if not gid:
                continue
            group_schemas[gid].add(sid)
            if g.get("name"):
                group_names[gid][g["name"]] += 1
            if g.get("version"):
                group_versions[gid].add(g["version"])
    top_g = sorted(group_schemas.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    lines.append("| G-ID | schemas | name(s) in files | versions seen |")
    lines.append("| --- | ---: | --- | --- |")
    for gid, sch in top_g[:40]:
        names = ", ".join(f"{nm} ({c})" for nm,c in group_names[gid].most_common(3)) or "—"
        vers = ", ".join(sorted(group_versions[gid])) or "—"
        lines.append(f"| `{gid}` | {len(sch)}/{n} | {md_cell(names)} | {md_cell(vers)} |")
    lines.append("")

    # shared fields
    lines.append("## Most frequently reused fields (F-IDs)")
    lines.append("")
    field_schemas = defaultdict(set)
    field_names = defaultdict(Counter)
    field_types = defaultdict(Counter)
    for r in ok:
        sid = r["meta"].get("fim_id")
        for f in r["parsed"].fields:
            fid = f.get("id")
            if not fid:
                continue
            field_schemas[fid].add(sid)
            if f.get("name"):
                field_names[fid][f["name"]] += 1
            if f.get("datentyp"):
                field_types[fid][f["datentyp"]] += 1
    top_f = sorted(field_schemas.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    lines.append("| F-ID | schemas | name(s) in files | datentyp |")
    lines.append("| --- | ---: | --- | --- |")
    for fid, sch in top_f[:40]:
        names = ", ".join(f"{nm} ({c})" for nm,c in field_names[fid].most_common(3)) or "—"
        dts = ", ".join(f"{dt}" for dt,_ in field_types[fid].most_common()) or "—"
        lines.append(f"| `{fid}` | {len(sch)}/{n} | {md_cell(names)} | {md_cell(dts)} |")
    lines.append("")

    # concept recurrence
    lines.append("## Recurrence of name / address / birth date / contact")
    lines.append("")
    lines.append("Patterns were applied only to names that already appear on F/G elements in the XDF files. Each bullet lists the IDs and file-provided names, plus how many schemas of this set contain at least one match.")
    lines.append("")
    for concept, rx in CONCEPT_PATTERNS.items():
        id_schemas = defaultdict(set)
        id_kind = {}
        id_names = defaultdict(Counter)
        schemas_hit = set()
        for r in ok:
            sid = r["meta"].get("fim_id")
            for kind, elems in (("G", r["parsed"].groups), ("F", r["parsed"].fields)):
                for e in elems:
                    blob = _blob(e.get("names") or {}, e.get("name"))
                    if not blob or not rx.search(blob):
                        continue
                    if concept.startswith("address") and re.search(r"e-?mail|de-mail|web\s+adresse", blob, re.I):
                        continue
                    eid = e.get("id")
                    if not eid:
                        continue
                    schemas_hit.add(sid)
                    id_schemas[eid].add(sid)
                    id_kind[eid] = kind
                    if e.get("name"):
                        id_names[eid][e["name"]] += 1
        lines.append(f"### {concept}")
        lines.append("")
        lines.append(f"Present in **{len(schemas_hit)}/{n}** schemas, across {len(id_schemas)} distinct IDs.")
        lines.append("")
        ranked = sorted(id_schemas.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        lines.append("| ID | kind | schemas | name(s) in files |")
        lines.append("| --- | --- | ---: | --- |")
        for eid, sch in ranked[:30]:
            names = ", ".join(f"{nm} ({c})" for nm,c in id_names[eid].most_common(3)) or "—"
            lines.append(f"| `{eid}` | {id_kind[eid]} | {len(sch)}/{n} | {md_cell(names)} |")
        if len(ranked) > 30:
            lines.append(f"| … | | | {len(ranked)-30} further IDs with at least one match |")
        lines.append("")

    # code lists
    lines.append("## Code-list usage")
    lines.append("")
    cl_schemas = 0
    werte_schemas = 0
    cl_ids = defaultdict(set)
    cl_label = {}
    fields_cl = fields_werte = 0
    for r in ok:
        if r["parsed"].fields_with_codeliste:
            cl_schemas += 1
        if r["parsed"].fields_with_werte:
            werte_schemas += 1
        fields_cl += r["parsed"].fields_with_codeliste
        fields_werte += r["parsed"].fields_with_werte
        for cl in r["parsed"].code_lists:
            key = cl.get("canonicalIdentification") or cl.get("canonicalVersionUri") or cl.get("kennung") or cl.get("uri") or json.dumps(cl, sort_keys=True, ensure_ascii=False)
            cl_ids[key].add(r["meta"].get("fim_id"))
            cl_label[key] = cl
    lines.append(f"- Fields with `codelisteReferenz` / `codeliste`: {fields_cl} unique-field occurrences; in {cl_schemas}/{n} schemas.")
    lines.append(f"- Fields with inline `werte` lists: {fields_werte} unique-field occurrences; in {werte_schemas}/{n} schemas.")
    lines.append(f"- Distinct code-list identifications: {len(cl_ids)}.")
    lines.append("")
    if cl_ids:
        lines.append("| code list identification | schemas | other keys from the file |")
        lines.append("| --- | ---: | --- |")
        for key, sch in sorted(cl_ids.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:30]:
            extra = {k: v for k, v in cl_label[key].items() if k not in {"canonicalIdentification"} and k != key}
            extra_s = ", ".join(f"{k}={v}" for k,v in list(extra.items())[:4]) or "—"
            lines.append(f"| `{md_cell(key)}` | {len(sch)}/{n} | {md_cell(extra_s)} |")
        lines.append("")

    # rules
    rule_counts = [r["parsed"].rule_count for r in ok]
    with_rules = sum(1 for c in rule_counts if c)
    lines.append("## Rules")
    lines.append("")
    lines.append(f"- Schemas with at least one unique Regel (R-ID): {with_rules}/{n}.")
    if rule_counts:
        lines.append(f"- Regeln per schema: min {min(rule_counts)}, median {sorted(rule_counts)[len(rule_counts)//2]}, max {max(rule_counts)}.")
    # top rules
    rule_sch = defaultdict(set)
    rule_names = defaultdict(Counter)
    for r in ok:
        for rule in r["parsed"].rules:
            rid = rule.get("id")
            if not rid:
                continue
            rule_sch[rid].add(r["meta"].get("fim_id"))
            if rule.get("name"):
                rule_names[rid][rule["name"]] += 1
    if rule_sch:
        lines.append("")
        lines.append("| R-ID | schemas | name(s) in files |")
        lines.append("| --- | ---: | --- |")
        for rid, sch in sorted(rule_sch.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:20]:
            names = ", ".join(f"{nm} ({c})" for nm,c in rule_names[rid].most_common(3)) or "—"
            lines.append(f"| `{rid}` | {len(sch)}/{n} | {md_cell(names)} |")
    lines.append("")

    # cardinality
    lines.append("## Repetition / cardinality (`anzahl` on `struktur`)")
    lines.append("")
    lines.append("Each `struktur` entry (a use of a field or group, including repeated uses of the same ID) contributes one `anzahl` value of the form `min:max` (`*` = unbounded), as in the XDatenfelder AnzahlString type.")
    lines.append("")
    anz = Counter(); anz_schemas = Counter()
    anz2 = Counter(); anz3 = Counter()
    for r in ok:
        typ = r["meta"].get("xdf_version") or ""
        is3 = typ.startswith("3")
        for a,c in r["parsed"].anzahl.items():
            anz[a]+=c
            anz_schemas[a]+=1
            (anz3 if is3 else anz2)[a]+=c
    lines.append("| anzahl | struktur uses | schemas | XDF2 uses | XDF3 uses |")
    lines.append("| --- | ---: | ---: | ---: | ---: |")
    for a,c in anz.most_common():
        lines.append(f"| `{a}` | {c} | {anz_schemas[a]}/{n} | {anz2[a]} | {anz3[a]} |")
    lines.append("")

    # XDF2 vs XDF3
    lines.append("## Differences observed between XDF 2.0 and XDF 3.0.0 in this set")
    lines.append("")
    def id_lens(rs, kind):
        lens=Counter()
        for r in rs:
            elems = r["parsed"].fields if kind=="F" else r["parsed"].groups
            for e in elems:
                if e.get("id"):
                    lens[len(e["id"])]+=1
        return lens
    def ver_shapes(rs):
        c=Counter()
        for r in rs:
            v=r["parsed"].schema_version or r["meta"].get("fim_version") or ""
            parts=v.split(".")
            c[f"{len(parts)}-part ({v}) if false"]  # placeholder not used
            c[f"{len(parts)}-part"] += 1
        return c
    lines.append(f"- Schema identifier length: XDF2 S-IDs in this set have length {sorted({len(r['meta']['fim_id']) for r in xdf2}) or '—'}; XDF3 S-IDs have length {sorted({len(r['meta']['fim_id']) for r in xdf3}) or '—'}. This matches the documented XDF2 (type + 2-digit NK + 6-digit running number) vs XDF3 (type + 2-digit Haupt-NK + 3-digit Unter-NK + 6-digit running number) forms.")
    if xdf2 and xdf3:
        v2=Counter(len((r['parsed'].schema_version or r['meta'].get('fim_version') or '').split('.')) for r in xdf2)
        v3=Counter(len((r['parsed'].schema_version or r['meta'].get('fim_version') or '').split('.')) for r in xdf3)
        lines.append(f"- Version part counts (from the XDF `identifikation/version` or, if missing, the API version): XDF2 {dict(v2)}; XDF3 {dict(v3)}.")
    # pairs
    lines.append("- Explicit pairs in the selection (same service, both XDF versions):")
    lines.append("  - Wohngeld Mietzuschuss Erstantrag: `S00000159` (XDF2) and `S00000000159` (XDF3).")
    lines.append("  - Schwerbehindertenausweis: `S00000138` (XDF2) and `S00000000138` (XDF3).")
    def describe_pair(a_id, a_ver, b_id, b_ver):
        A=next((r for r in ok if r["meta"].get("fim_id")==a_id and r["meta"].get("fim_version")==a_ver), None)
        B=next((r for r in ok if r["meta"].get("fim_id")==b_id and r["meta"].get("fim_version")==b_ver), None)
        if not A or not B:
            return f"  - Pair {a_id}/{a_ver} vs {b_id}/{b_ver}: one or both failed to parse."
        pa,pb=A["parsed"],B["parsed"]
        fa,fb=set(f["id"] for f in pa.fields if f.get("id")), set(f["id"] for f in pb.fields if f.get("id"))
        # map xdf2 9-char ids to xdf3 style? Don't guess mapping beyond exact string equality and prefix correspondence
        # Report exact ID overlap and counts only.
        return (
            f"  - `{a_id}` v{a_ver}: {pa.field_count} fields, {pa.group_count} groups, {pa.rule_count} rules, depth {pa.max_nesting_depth}, datentyp={dict(pa.datentyp)}.\n"
            f"  - `{b_id}` v{b_ver}: {pb.field_count} fields, {pb.group_count} groups, {pb.rule_count} rules, depth {pb.max_nesting_depth}, datentyp={dict(pb.datentyp)}.\n"
            f"  - Exact F-ID string overlap: {len(fa & fb)} (XDF2-only IDs {len(fa-fb)}, XDF3-only IDs {len(fb-fa)}). "
            f"Exact ID overlap is expected to be low because XDF3 IDs are longer."
        )
    lines.append(describe_pair("S00000159","1.4","S00000000159","2.1.0"))
    lines.append(describe_pair("S00000138","1.0","S00000000138","1.2.0"))
    # datentyp only in one version
    t2=set(type_by_xdf.get("2.0", Counter()))
    t3=set(type_by_xdf.get("3.0.0", Counter()))
    lines.append(f"- `datentyp` values seen only in XDF2 files of this set: {sorted(t2-t3) or 'none'}.")
    lines.append(f"- `datentyp` values seen only in XDF3 files of this set: {sorted(t3-t2) or 'none'}.")
    # namespaces
    nss=Counter(r["parsed"].xdf_namespace for r in ok)
    lines.append("- XML namespaces observed: " + "; ".join(f"`{k}` ({v})" for k,v in nss.items()) + ".")
    # stichwort XDF3 only per API docs
    with_stich = sum(1 for r in ok if r["meta"].get("stichwort"))
    lines.append(f"- API `stichwort` present for {with_stich}/{n} schemas (the API documents this as empty for XDF2).")
    lines.append("")

    unlabeled_any = [(r, r.get("leistungsschluessel_unlabeled") or []) for r in rows if r.get("leistungsschluessel_unlabeled")]
    lines.append("## Unlabelled 14-digit tokens in XDF text")
    lines.append("")
    if not unlabeled_any:
        lines.append("None in this set. Every 14-digit token found in the XDF files was labelled LeiKa-Nr. / Leistungsschlüssel, or already came from the Dokumentsteckbrief process list.")
    else:
        lines.append("These tokens were not labelled LeiKa-Nr. / Leistungsschlüssel and were not a Prozess id from the Dokumentsteckbrief API, so they are not recorded as Leistungsschlüssel.")
        for r, toks in unlabeled_any:
            lines.append(f"- {r['meta'].get('fim_id')} {r['meta'].get('fim_version')}: {', '.join(toks)}")
    lines.append("")

    lines.append("## Gaps relevant to a canonical schema")
    lines.append("")
    lines.append("- No public Stammdatenschema in the 1384-item latest catalog had 'Kindergeld' or 'Elterngeld' in its name/bezeichnung/beschreibung. The Familie slice therefore uses Unterhaltsvorschuss, Kindertagesbetreuung, Kinderreisepass and Mutterschutz. A Kindergeld *example payload* exists only in the FIT-Connect metadata templates (reference copy under `samples/fit-connect-metadata-schema/templates/kindergeld.example.json`).")
    lines.append("- Latest schemas were absent from the public catalog for Hauptnummernkreis 04, 08, 09, 10, 11, 14, 15 and 16 (Bremen, Baden-Württemberg, Bayern, Saarland, Berlin, Sachsen, Sachsen-Anhalt, Thüringen).")
    lines.append("- SH (01) had only Entwurf schemas; Hessen (06) had no gold/silber schemas (the two included are methodisch freigegeben and Entwurf).")
    lines.append("- JSON Schema was taken from `json_schema_files` when the portal offered an immutable URL; otherwise from the public converter, or marked as not offered. See SAMPLES.md.")
    lines.append("")

    (ROOT / "PROFILE.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    rows = load_rows()
    if not rows:
        print("no samples found", file=sys.stderr)
        return 1
    write_samples(rows)
    write_profile(rows)
    ok = sum(1 for r in rows if r["parsed"])
    print(f"wrote SAMPLES.md and PROFILE.md for {ok}/{len(rows)} parsed schemas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
