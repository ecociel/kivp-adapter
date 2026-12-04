"""Polite, unauthenticated HTTP helper: at most 1 request per second."""
from __future__ import annotations

import time
import urllib.error
import urllib.request

UA = "KIVP-adapter-research/1.0 (public FIM catalog sample collection; <=1 req/s)"
MIN_INTERVAL = 1.0
_last = 0.0


def request(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    data: bytes | None = None,
    timeout: int = 120,
    retries: int = 4,
    accept: str | None = None,
) -> tuple[int, dict[str, str], bytes]:
    global _last
    wait = MIN_INTERVAL - (time.monotonic() - _last)
    if wait > 0:
        time.sleep(wait)
    hdrs = {"User-Agent": UA}
    if accept:
        hdrs["Accept"] = accept
    if headers:
        hdrs.update(headers)
    last_err: Exception | None = None
    for attempt in range(retries):
        req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
        _last = time.monotonic()
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, {k.lower(): v for k, v in resp.headers.items()}, resp.read()
        except urllib.error.HTTPError as e:
            body = e.read() if e.fp else b""
            hdr = {k.lower(): v for k, v in e.headers.items()} if e.headers else {}
            if e.code in {429, 500, 502, 503, 504} and attempt < retries - 1:
                time.sleep(min(30, 2 ** (attempt + 1)))
                continue
            return e.code, hdr, body
        except Exception as e:  # noqa: BLE001 — retry network failures
            last_err = e
            if attempt < retries - 1:
                time.sleep(min(30, 2 ** (attempt + 1)))
                continue
            raise
    raise RuntimeError(f"request failed: {url} ({last_err})")
