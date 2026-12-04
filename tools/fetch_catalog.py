#!/usr/bin/env python3
"""Download the public FIM Portal Stammdatenschema catalog (latest versions only).

Polite: at most 1 request per second, no authentication, GET only.
Saves compact JSON to samples/_work/schema-catalog.json
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

BASE = "https://fimportal.de"
UA = "KIVP-adapter-research/1.0 (public catalog sample collection; <=1 req/s)"
LIMIT = 200
MIN_INTERVAL = 1.0
OUT = Path("/workspace/knowledge/fit-connect/samples/_work/schema-catalog.json")

_last = 0.0


def get(url: str, retries: int = 4) -> tuple[int, bytes]:
    global _last
    wait = MIN_INTERVAL - (time.monotonic() - _last)
    if wait > 0:
        time.sleep(wait)
    for attempt in range(retries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
        _last = time.monotonic()
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return resp.status, resp.read()
        except urllib.error.HTTPError as e:
            body = e.read() if e.fp else b""
            if e.code in {429, 500, 502, 503, 504} and attempt < retries - 1:
                time.sleep(min(30, 2 ** (attempt + 1)))
                continue
            return e.code, body
        except urllib.error.URLError as e:
            if attempt < retries - 1:
                time.sleep(min(30, 2 ** (attempt + 1)))
                continue
            raise
    raise RuntimeError(f"failed to GET {url}")


def main() -> int:
    items: list[dict] = []
    offset = 0
    total = None
    while True:
        url = f"{BASE}/api/v1/schemas?is_latest=true&limit={LIMIT}&offset={offset}"
        status, body = get(url)
        print(f"{status} offset={offset} {url}", flush=True)
        if status != 200:
            print(body[:500], file=sys.stderr)
            return 1
        data = json.loads(body)
        if total is None:
            total = data["total_count"]
            print(f"total_count={total}", flush=True)
        page = data["items"]
        items.extend(page)
        offset += data["count"]
        if offset >= total or not page:
            break
    OUT.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "source": f"{BASE}/api/v1/schemas?is_latest=true",
        "fetched": date.today().isoformat(),
        "total_count": total,
        "items": items,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"wrote {len(items)} items to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
