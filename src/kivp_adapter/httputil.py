"""HTTP utilities for FIM Portal API access.

Polite, rate-limited access (≤1 req/s) to public endpoints only.
"""
from __future__ import annotations

import time
from typing import Any

import requests

_last_request_time: float = 0.0


def throttled_get(url: str, *, timeout: float = 30.0) -> requests.Response:
    """GET with ≥1s spacing between requests."""
    global _last_request_time
    now = time.time()
    elapsed = now - _last_request_time
    if elapsed < 1.0:
        time.sleep(1.0 - elapsed)
    
    response = requests.get(url, timeout=timeout)
    _last_request_time = time.time()
    response.raise_for_status()
    return response


def throttled_post(url: str, data: bytes, *, content_type: str = "application/xml", timeout: float = 30.0) -> requests.Response:
    """POST with ≥1s spacing between requests."""
    global _last_request_time
    now = time.time()
    elapsed = now - _last_request_time
    if elapsed < 1.0:
        time.sleep(1.0 - elapsed)
    
    response = requests.post(
        url,
        data=data,
        headers={"Content-Type": content_type},
        timeout=timeout,
    )
    _last_request_time = time.time()
    response.raise_for_status()
    return response
