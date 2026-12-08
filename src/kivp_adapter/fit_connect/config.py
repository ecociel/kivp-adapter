"""FIT-Connect environment configuration with an allowlist blocking production."""
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Mapping
from urllib.parse import urlparse

ALLOWED_EXACT_HOSTS = frozenset({
    "localhost",
    "127.0.0.1",
    "stage.fit-connect.fitko.net",
    "auth-stage.fit-connect.fitko.net",
    "routing-api-stage.fit-connect.fitko.net",
})
ALLOWED_HOST_SUFFIXES = (".fit-connect.fitko.dev",)


class ProductionEnvironmentBlockedError(ValueError):
    """Raised whenever a FIT-Connect production or non-allowlisted URL is configured."""


LOCAL_HOSTS = frozenset({"localhost", "127.0.0.1"})


def assert_non_production_url(url: str) -> str:
    parsed = urlparse(url)
    scheme = (parsed.scheme or "").lower()
    host = (parsed.hostname or "").lower()
    if not host or scheme not in {"http", "https"}:
        raise ProductionEnvironmentBlockedError(f"Invalid FIT-Connect URL: {url!r}")
    if "prod" in host:
        raise ProductionEnvironmentBlockedError(
            f"FIT-Connect production host is blocked by policy: {host}"
        )
    if host in LOCAL_HOSTS:
        return url.rstrip("/")
    if scheme != "https":
        raise ProductionEnvironmentBlockedError(
            f"Remote FIT-Connect URL must use https, got {scheme!r}: {url!r}"
        )
    if host in ALLOWED_EXACT_HOSTS or any(host.endswith(suffix) for suffix in ALLOWED_HOST_SUFFIXES):
        return url.rstrip("/")
    raise ProductionEnvironmentBlockedError(
        f"Host {host!r} is not in the non-production FIT-Connect allowlist"
    )


@dataclass(frozen=True)
class FitConnectConfig:
    token_url: str = "https://auth-testing.fit-connect.fitko.dev/token"
    submission_api_url: str = "https://test.fit-connect.fitko.dev/submission-api"
    destination_api_url: str = "https://test.fit-connect.fitko.dev/destination-api"
    routing_api_url: str = "https://routing-api-testing.fit-connect.fitko.dev"
    client_id: str | None = None
    client_secret: str | None = None
    timeout_seconds: float = 30.0
    user_agent: str = "KIVP-adapter/0.1 (FIT-Connect v3 TEST client)"

    def __post_init__(self) -> None:
        object.__setattr__(self, "token_url", assert_non_production_url(self.token_url))
        object.__setattr__(
            self, "submission_api_url", assert_non_production_url(self.submission_api_url)
        )
        object.__setattr__(
            self, "destination_api_url", assert_non_production_url(self.destination_api_url)
        )
        object.__setattr__(
            self, "routing_api_url", assert_non_production_url(self.routing_api_url)
        )


FIT_CONNECT_TEST_CONFIG = FitConnectConfig()


def config_from_env(environ: Mapping[str, str] | None = None) -> FitConnectConfig:
    env = os.environ if environ is None else environ
    return FitConnectConfig(
        token_url=env.get("FIT_CONNECT_TOKEN_URL", FIT_CONNECT_TEST_CONFIG.token_url),
        submission_api_url=env.get(
            "FIT_CONNECT_SUBMISSION_API_URL", FIT_CONNECT_TEST_CONFIG.submission_api_url
        ),
        destination_api_url=env.get(
            "FIT_CONNECT_DESTINATION_API_URL", FIT_CONNECT_TEST_CONFIG.destination_api_url
        ),
        routing_api_url=env.get(
            "FIT_CONNECT_ROUTING_API_URL", FIT_CONNECT_TEST_CONFIG.routing_api_url
        ),
        client_id=env.get("FIT_CONNECT_CLIENT_ID") or None,
        client_secret=env.get("FIT_CONNECT_CLIENT_SECRET") or None,
    )
