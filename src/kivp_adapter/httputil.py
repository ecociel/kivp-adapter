"""Polite, rate-limited HTTP client (<=1 req/s) for public FIM Portal API access."""
from __future__ import annotations

import time
from typing import Mapping, NamedTuple

import requests

DEFAULT_USER_AGENT = "KIVP-adapter/0.1 (public FIM catalog access; <=1 req/s)"
RETRYABLE_STATUSES = frozenset({429, 500, 502, 503, 504})


class HttpResponse(NamedTuple):
    status: int
    headers: tuple[tuple[str, str], ...]
    body: bytes

    def header(self, name: str) -> str | None:
        lower = name.lower()
        return next((v for k, v in self.headers if k == lower), None)


def throttled_request(
    url: str,
    *,
    method: str = "GET",
    headers: Mapping[str, str] | None = None,
    data: bytes | None = None,
    accept: str | None = None,
    timeout: float = 60.0,
    retries: int = 4,
    min_interval: float = 1.0,
    last_request_at: list[float] | None = None,
) -> HttpResponse:
    tracker = last_request_at if last_request_at is not None else [0.0]
    wait = min_interval - (time.monotonic() - tracker[0])
    if wait > 0:
        time.sleep(wait)

    req_headers: dict[str, str] = {"User-Agent": DEFAULT_USER_AGENT}
    if accept:
        req_headers["Accept"] = accept
    if headers:
        req_headers.update(headers)

    last_exc: Exception | None = None
    for attempt in range(retries):
        tracker[0] = time.monotonic()
        try:
            resp = requests.request(
                method=method,
                url=url,
                headers=req_headers,
                data=data,
                timeout=timeout,
            )
            if resp.status_code in RETRYABLE_STATUSES and attempt < retries - 1:
                time.sleep(min(30, 2 ** (attempt + 1)))
                continue
            return HttpResponse(
                status=resp.status_code,
                headers=tuple(sorted((k.lower(), v) for k, v in resp.headers.items())),
                body=resp.content,
            )
        except requests.RequestException as exc:
            last_exc = exc
            if attempt < retries - 1:
                time.sleep(min(30, 2 ** (attempt + 1)))
                continue
            raise

    raise RuntimeError(f"Request failed for {url}: {last_exc}")
