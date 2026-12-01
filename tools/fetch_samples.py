#!/usr/bin/env python3
"""Download selected FIM Stammdatenschemata (XDF + JSON Schema if offered).

Public GET only against fimportal.de (and immutable schema.fim.fitko.net URLs
from API responses). Optional public converter POST is used only when the
portal does not already offer a JSON Schema file. No authentication, no
catalog uploads. At most 1 request per second.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from httputil import request  # noqa: E402

BASE = "https://fimportal.de"
ROOT = Path("/workspace/knowledge/fit-connect/samples")
SCHEMAS = ROOT / "fim-schemas"
WORK = ROOT / "_work"
SELECTION = Path(__file__).resolve().parent / "selection.json"
TZ = ZoneInfo("Europe/Zurich")
META_SRC = Path(
    "/workspace/knowledge/fit-connect/sources/git.fitko.de/metadata-schema@5e5d98cae313"
)


def today() -> str:
    return datetime.now(TZ).date().isoformat()


def folder_for(fim_id: str, version: str) -> Path:
    return SCHEMAS / f"{fim_id}_{version}"


def get_json(url: str) -> tuple[int, dict | list | None, bytes]:
    status, hdrs, body = request(url, accept="application/json")
    if status != 200:
        return status, None, body
    try:
        return status, json.loads(body), body
    except json.JSONDecodeError:
        return status, None, body


def slim_schema(full: dict) -> dict:
    keep = [
        "fim_id", "fim_version", "nummernkreis", "name", "bezeichnung",
        "beschreibung", "definition", "freigabe_status", "freigabe_status_label",
        "status_gesetzt_am", "status_gesetzt_durch", "gueltig_ab", "gueltig_bis",
        "steckbrief_id", "steckbrief_name", "xdf_version", "bezug", "stichwort",
        "versionshinweis", "veroeffentlichungsdatum", "letzte_aenderung",
        "last_update", "is_latest", "regeln", "relation", "json_schema_files",
        "xsd_files", "uploads",
    ]
    out = {k: full.get(k) for k in keep}
    out["datenfelder_count"] = len(full.get("datenfelder") or [])
    out["datenfeldgruppen_count"] = len(full.get("datenfeldgruppen") or [])
    out["children_count"] = len(full.get("children") or [])
    return out


def latest_steckbrief_version(fim_id: str) -> tuple[str | None, list]:
    status, data, _ = get_json(f"{BASE}/api/v1/document-profiles/{fim_id}")
    if status != 200 or data is None:
        return None, [{"error": f"GET document-profiles/{fim_id} -> {status}"}]
    # The endpoint may return a list or a wrapper. Accept both.
    items = data if isinstance(data, list) else data.get("items") or data.get("versions") or [data]
    if not items:
        return None, []
    def ver_key(it: dict) -> tuple:
        latest = 1 if it.get("is_latest") else 0
        return (latest, it.get("fim_version") or "")
    best = max(items, key=ver_key)
    return best.get("fim_version"), items


def extract_leistungsschluessel(steckbrief: dict | None) -> list[dict]:
    if not steckbrief:
        return []
    found = []
    for p in steckbrief.get("prozesse") or []:
        pid = p.get("id") or p.get("prozess_id") or p.get("leistungsschluessel")
        rec = {"process": p, "leistungsschluessel": None}
        if isinstance(pid, str) and pid.isdigit() and len(pid) == 14:
            rec["leistungsschluessel"] = pid
        found.append(rec)
    return found


def convert_to_json_schema(xdf_path: Path, xdf_version: str) -> tuple[int, bytes, str]:
    """POST the already-downloaded XDF to the public converter (not a catalog upload)."""
    import uuid
    boundary = "----KivpBoundary" + uuid.uuid4().hex
    filename = xdf_path.name
    raw = xdf_path.read_bytes()
    parts = [
        f"--{boundary}\r\n".encode(),
        (
            f'Content-Disposition: form-data; name="schema"; filename="{filename}"\r\n'
            "Content-Type: application/xml\r\n\r\n"
        ).encode(),
        raw,
        b"\r\n",
        f"--{boundary}--\r\n".encode(),
    ]
    body = b"".join(parts)
    if xdf_version.startswith("3"):
        url = f"{BASE}/tools/xdf3-json-schema-converter"
    else:
        url = f"{BASE}/tools/xdf2-json-schema-converter"
    status, hdrs, resp = request(
        url,
        method="POST",
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        data=body,
        timeout=180,
    )
    ctype = hdrs.get("content-type", "")
    return status, resp, ctype


def copy_metadata_examples() -> None:
    dest = ROOT / "fit-connect-metadata-schema"
    dest.mkdir(parents=True, exist_ok=True)
    readme = dest / "README.md"
    readme.write_text(
        "# FIT-Connect metadata schema examples (reference)\n\n"
        "Copied from the already-fetched tree\n"
        "`/workspace/knowledge/fit-connect/sources/git.fitko.de/metadata-schema@5e5d98cae313/`\n"
        "(git.fitko.de commit 5e5d98cae313). These are FIT-Connect Antragsmetadaten\n"
        "examples and JSON Schemas, not FIM Stammdatenschemata. They are included as\n"
        "reference only and are not part of the 50-sample FIM set.\n",
        encoding="utf-8",
    )
    for rel in [
        "README.md",
        "schema/antragsmetadaten.schema.json",
        "schema/datasets/reply-channel.schema.json",
        "schema/datasets/process.schema.json",
        "templates/foerdermittelantrag.example.json",
        "templates/ummeldung.example.json",
        "templates/schwerbehindertenausweis.example.json",
        "templates/kindergeld.example.json",
        "templates/contact-information.example.json",
        "templates/fachdaten-als-attachment.example.json",
    ]:
        src = META_SRC / rel
        if not src.exists():
            print(f"WARN missing metadata example: {src}", flush=True)
            continue
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target)


def fetch_one(item: dict, *, convert: bool) -> dict:
    fim_id = item["fim_id"]
    ver = item["fim_version"]
    dest = folder_for(fim_id, ver)
    dest.mkdir(parents=True, exist_ok=True)
    log: dict = {
        "fim_id": fim_id,
        "fim_version": ver,
        "domain_tag": item.get("domain_tag"),
        "reason": item.get("reason"),
        "fetched": today(),
        "fetched_at": datetime.now(TZ).isoformat(),
        "errors": [],
        "urls": {},
    }
    schema_url = f"{BASE}/api/v1/schemas/{fim_id}/{ver}"
    xdf_url = f"{schema_url}/xdf"
    log["urls"]["schema_json_api"] = schema_url
    log["urls"]["xdf"] = xdf_url

    status, full, raw = get_json(schema_url)
    log["schema_api_status"] = status
    if status != 200 or not isinstance(full, dict):
        log["errors"].append(f"GET {schema_url} -> {status}")
        (dest / "meta.json").write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return log
    (dest / "api-slim.json").write_text(
        json.dumps(slim_schema(full), ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    log["name"] = full.get("name")
    log["bezeichnung"] = full.get("bezeichnung")
    log["nummernkreis"] = full.get("nummernkreis")
    log["xdf_version"] = full.get("xdf_version")
    log["freigabe_status_label"] = full.get("freigabe_status_label")
    log["steckbrief_id"] = full.get("steckbrief_id")
    log["steckbrief_name"] = full.get("steckbrief_name")
    log["json_schema_files"] = full.get("json_schema_files") or []
    log["xsd_files"] = full.get("xsd_files") or []

    st, _, xdf_body = request(xdf_url, accept="application/xml")
    log["xdf_status"] = st
    if st == 200 and xdf_body.startswith(b"<") or (st == 200 and b"<" in xdf_body[:200]):
        (dest / "xdf.xml").write_bytes(xdf_body)
        log["xdf_bytes"] = len(xdf_body)
    else:
        log["errors"].append(f"GET {xdf_url} -> {st}")
        (dest / "xdf-error.bin").write_bytes(xdf_body[:2000])

    # JSON Schema: prefer portal-offered immutable file
    schema_saved = False
    for js in log["json_schema_files"]:
        url = js.get("url")
        if not url:
            continue
        log["urls"]["json_schema_offered"] = url
        st, hdrs, body = request(url, accept="application/json, application/schema+json, */*")
        log["json_schema_offered_status"] = st
        if st == 200 and body:
            (dest / "schema.json").write_bytes(body)
            log["schema_json_source"] = "portal-immutable-url"
            log["schema_json_url"] = url
            log["schema_json_bytes"] = len(body)
            schema_saved = True
            break
        log["errors"].append(f"GET offered JSON Schema {url} -> {st}")

    if not schema_saved:
        log["schema_json_source"] = "not-offered"
        if convert and (dest / "xdf.xml").exists():
            st, body, ctype = convert_to_json_schema(dest / "xdf.xml", log.get("xdf_version") or "")
            log["converter_status"] = st
            log["converter_content_type"] = ctype
            if st == 200:
                # might be raw JSON or a wrapper
                try:
                    parsed = json.loads(body)
                    (dest / "schema.json").write_text(
                        json.dumps(parsed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
                    )
                except json.JSONDecodeError:
                    (dest / "schema.json").write_bytes(body)
                log["schema_json_source"] = "public-converter"
                log["schema_json_bytes"] = (dest / "schema.json").stat().st_size
                schema_saved = True
            else:
                log["errors"].append(
                    f"POST converter -> {st}: {body[:300].decode('utf-8', 'replace')}"
                )
                log["converter_error_excerpt"] = body[:500].decode("utf-8", "replace")

    # Dokumentsteckbrief -> Prozesse (Leistungsschlüssel, when the process id is 14 digits)
    steck_id = full.get("steckbrief_id")
    if steck_id:
        ver_s, versions = latest_steckbrief_version(steck_id)
        log["steckbrief_versions_seen"] = [
            {"fim_version": v.get("fim_version"), "is_latest": v.get("is_latest"), "name": v.get("name")}
            if isinstance(v, dict) else v
            for v in (versions or [])[:12]
        ]
        if ver_s:
            surl = f"{BASE}/api/v1/document-profiles/{steck_id}/{ver_s}"
            log["urls"]["steckbrief"] = surl
            st, sfull, _ = get_json(surl)
            log["steckbrief_status"] = st
            if st == 200 and isinstance(sfull, dict):
                links = extract_leistungsschluessel(sfull)
                log["steckbrief_prozesse"] = links
                log["leistungsschluessel"] = sorted(
                    {x["leistungsschluessel"] for x in links if x.get("leistungsschluessel")}
                )
            else:
                log["errors"].append(f"GET {surl} -> {st}")
                log["leistungsschluessel"] = []
        else:
            log["leistungsschluessel"] = []
    else:
        log["leistungsschluessel"] = []

    (dest / "meta.json").write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return log


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-convert", action="store_true", help="Do not call the public JSON Schema converter")
    parser.add_argument("--skip-existing", action="store_true", help="Skip items that already have xdf.xml")
    parser.add_argument("--only", help="Fetch a single S-ID (optional version after /)")
    args = parser.parse_args()
    selection = json.loads(SELECTION.read_text(encoding="utf-8"))
    items = selection["items"]
    if args.only:
        if "/" in args.only:
            sid, ver = args.only.split("/", 1)
            items = [i for i in items if i["fim_id"] == sid and i["fim_version"] == ver]
        else:
            items = [i for i in items if i["fim_id"] == args.only]
        if not items:
            print("no matching selection item", file=sys.stderr)
            return 1

    SCHEMAS.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    copy_metadata_examples()

    results = []
    convert = not args.no_convert
    if args.skip_existing:
        kept = []
        for item in items:
            if (folder_for(item["fim_id"], item["fim_version"]) / "xdf.xml").exists():
                print(f"skip existing {item['fim_id']} {item['fim_version']}", flush=True)
                meta_p = folder_for(item["fim_id"], item["fim_version"]) / "meta.json"
                if meta_p.exists():
                    results.append(json.loads(meta_p.read_text(encoding="utf-8")))
            else:
                kept.append(item)
        items = kept
    for i, item in enumerate(items, 1):
        print(f"[{i}/{len(items)}] {item['fim_id']} {item['fim_version']} …", flush=True)
        try:
            log = fetch_one(item, convert=convert)
        except Exception as e:  # noqa: BLE001
            log = {**item, "errors": [f"exception: {e!r}"], "fetched": today()}
            print(f"  EXCEPTION {e!r}", flush=True)
        else:
            err = f" errors={log['errors']}" if log.get("errors") else ""
            print(
                f"  xdf={log.get('xdf_status')} schema_json={log.get('schema_json_source')} "
                f"lsl={log.get('leistungsschluessel')}{err}",
                flush=True,
            )
        results.append(log)

    summary = {
        "fetched": today(),
        "count": len(results),
        "ok_xdf": sum(1 for r in results if (folder_for(r["fim_id"], r["fim_version"]) / "xdf.xml").exists()),
        "ok_schema_json": sum(1 for r in results if (folder_for(r["fim_id"], r["fim_version"]) / "schema.json").exists()),
        "with_errors": sum(1 for r in results if r.get("errors")),
        "results": results,
    }
    (WORK / "fetch-results.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"done: {summary['ok_xdf']}/{summary['count']} xdf, "
        f"{summary['ok_schema_json']} schema.json, {summary['with_errors']} with errors"
    )
    expect = summary["count"]
    return 0 if summary["ok_xdf"] == expect and expect else 1


if __name__ == "__main__":
    raise SystemExit(main())
