"""Download the public FIM Portal Stammdatenschema catalog (latest versions)."""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

from .httputil import throttled_request

FIM_BASE = "https://fimportal.de"
DEFAULT_OUTPUT = Path("fim-schemas/_work/schema-catalog.json")


def fetch_catalog(
    *,
    base_url: str = FIM_BASE,
    limit: int = 200,
    min_interval: float = 1.0,
) -> dict:
    items: list[dict] = []
    offset = 0
    total: int | None = None
    tracker = [0.0]

    while True:
        url = f"{base_url}/api/v1/schemas?is_latest=true&limit={limit}&offset={offset}"
        resp = throttled_request(
            url,
            accept="application/json",
            min_interval=min_interval,
            last_request_at=tracker,
        )
        print(f"{resp.status} offset={offset} {url}", flush=True)
        if resp.status != 200:
            raise RuntimeError(f"Catalog fetch failed with HTTP {resp.status}: {resp.body[:500]!r}")
        data = json.loads(resp.body)
        if total is None:
            total = int(data["total_count"])
            print(f"total_count={total}", flush=True)
        page = data["items"]
        items.extend(page)
        offset += int(data["count"])
        if offset >= total or not page:
            break

    return {
        "source": f"{base_url}/api/v1/schemas?is_latest=true",
        "fetched": date.today().isoformat(),
        "total_count": total,
        "items": items,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Download public FIM Portal schema catalog.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--limit", type=int, default=200)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        payload = fetch_catalog(limit=args.limit)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(payload['items'])} items to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
