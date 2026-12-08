"""Download selected FIM Stammdatenschemata (XDF XML and optional JSON Schema)."""
from __future__ import annotations

import argparse
import json
import sys
import uuid
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from .httputil import throttled_request

FIM_BASE = "https://fimportal.de"
TZ = ZoneInfo("Europe/Zurich")
DEFAULT_SCHEMAS_DIR = Path("fim-schemas")
DEFAULT_SELECTION = Path("fim-schemas/selection.json")


def _today() -> str:
    return datetime.now(TZ).date().isoformat()


def _multipart_xml_payload(filename: str, raw: bytes) -> tuple[bytes, str]:
    boundary = "----KivpBoundary" + uuid.uuid4().hex
    parts = (
        f"--{boundary}\r\n".encode(),
        (
            f'Content-Disposition: form-data; name="schema"; filename="{filename}"\r\n'
            "Content-Type: application/xml\r\n\r\n"
        ).encode(),
        raw,
        b"\r\n",
        f"--{boundary}--\r\n".encode(),
    )
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


def _convert_to_json_schema(
    xdf_path: Path,
    xdf_version: str,
    *,
    base_url: str = FIM_BASE,
    tracker: list[float],
) -> tuple[int, bytes, str]:
    body, content_type = _multipart_xml_payload(xdf_path.name, xdf_path.read_bytes())
    endpoint = "xdf3-json-schema-converter" if xdf_version.startswith("3") else "xdf2-json-schema-converter"
    url = f"{base_url}/tools/{endpoint}"
    resp = throttled_request(
        url,
        method="POST",
        headers={"Content-Type": content_type},
        data=body,
        accept="application/json",
        timeout=180.0,
        last_request_at=tracker,
    )
    return resp.status, resp.body, url


def fetch_schema_item(
    item: dict,
    *,
    schemas_dir: Path,
    convert: bool = True,
    base_url: str = FIM_BASE,
    tracker: list[float],
) -> dict:
    fim_id = item["fim_id"]
    fim_ver = item["fim_version"]
    dest = schemas_dir / f"{fim_id}_{fim_ver}"
    dest.mkdir(parents=True, exist_ok=True)

    log: dict = {
        "fim_id": fim_id,
        "fim_version": fim_ver,
        "fetched": _today(),
        "urls": {},
        "errors": [],
    }

    xdf_url = f"{base_url}/api/v1/schemas/{fim_id}/{fim_ver}/xdf"
    log["urls"]["xdf"] = xdf_url
    resp = throttled_request(xdf_url, accept="application/xml", last_request_at=tracker)
    log["xdf_status"] = resp.status
    if resp.status == 200 and resp.body.lstrip().startswith(b"<"):
        xdf_path = dest / "xdf.xml"
        xdf_path.write_bytes(resp.body)
        log["xdf_bytes"] = len(resp.body)
    else:
        log["errors"].append(f"GET {xdf_url} -> {resp.status}")
        xdf_path = None

    if convert and xdf_path is not None:
        st, conv_body, conv_url = _convert_to_json_schema(
            xdf_path,
            str(item.get("xdf_version") or "2.0"),
            base_url=base_url,
            tracker=tracker,
        )
        log["urls"]["converter"] = conv_url
        if st == 200:
            try:
                json.loads(conv_body)
            except json.JSONDecodeError:
                log["errors"].append("Converter returned invalid JSON")
            else:
                (dest / "schema.json").write_bytes(conv_body)
                log["schema_json_source"] = "converter"
        else:
            log["errors"].append(f"POST {conv_url} -> {st}")

    (dest / "meta.json").write_text(
        json.dumps(log, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return log


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Fetch selected FIM schemas from fimportal.de.")
    parser.add_argument("--schemas-dir", type=Path, default=DEFAULT_SCHEMAS_DIR)
    parser.add_argument("--selection", type=Path, default=DEFAULT_SELECTION)
    parser.add_argument("--no-convert", action="store_true", help="Skip portal JSON Schema converter")
    parser.add_argument("--skip-existing", action="store_true", help="Skip folders with existing xdf.xml")
    parser.add_argument("--only", help="Fetch a single S-ID or S-ID/version")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    selection = json.loads(args.selection.read_text(encoding="utf-8"))
    items: list[dict] = selection["items"]

    if args.only:
        if "/" in args.only:
            sid, ver = args.only.split("/", 1)
            items = [i for i in items if i["fim_id"] == sid and i["fim_version"] == ver]
        else:
            items = [i for i in items if i["fim_id"] == args.only]
        if not items:
            print("No matching selection item", file=sys.stderr)
            return 1

    args.schemas_dir.mkdir(parents=True, exist_ok=True)
    tracker = [0.0]
    fetched_ok = 0

    for idx, item in enumerate(items, 1):
        folder = args.schemas_dir / f"{item['fim_id']}_{item['fim_version']}"
        if args.skip_existing and (folder / "xdf.xml").exists():
            print(f"[{idx}/{len(items)}] skip existing {item['fim_id']} {item['fim_version']}")
            fetched_ok += 1
            continue
        print(f"[{idx}/{len(items)}] fetching {item['fim_id']} {item['fim_version']}...", flush=True)
        log = fetch_schema_item(
            item,
            schemas_dir=args.schemas_dir,
            convert=not args.no_convert,
            tracker=tracker,
        )
        if not log["errors"]:
            fetched_ok += 1
        else:
            print(f"  errors: {log['errors']}", file=sys.stderr)

    print(f"Completed: {fetched_ok}/{len(items)} without errors")
    return 0 if fetched_ok == len(items) else 1


if __name__ == "__main__":
    raise SystemExit(main())
