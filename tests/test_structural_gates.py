"""Structural guardrail tests encoding AGENTS.md and verified invariants."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from django.conf import settings

from kivp_adapter.fit_connect import FitConnectConfig, ProductionEnvironmentBlockedError


def test_no_sqlite_or_mysql_in_django_settings():
    for alias, cfg in settings.DATABASES.items():
        assert cfg["ENGINE"] == "django.db.backends.postgresql", (
            f"Database alias {alias!r} must use PostgreSQL, got {cfg['ENGINE']!r}"
        )


def test_fit_connect_production_hosts_cannot_be_configured():
    for prod_host in (
        "https://prod.fit-connect.fitko.net/submission-api",
        "https://prod.fit-connect.fitko.net/destination-api",
        "https://auth-prod.fit-connect.fitko.net/token",
        "https://routing-api-prod.fit-connect.fitko.net",
    ):
        try:
            FitConnectConfig(submission_api_url=prod_host)
        except ProductionEnvironmentBlockedError:
            pass
        else:
            raise AssertionError(f"Expected ProductionEnvironmentBlockedError for {prod_host}")


def test_no_duplicate_knowledge_dir_or_stray_workspace_package():
    assert not Path("knowledge").exists()
    assert not Path("src/workspace").exists()
    assert not Path("test_fetch_xdf.py").exists()
    assert not Path("fim-schemas/xdf.xml").exists()


def test_all_declared_cli_modules_accept_help():
    for module in (
        "kivp_adapter.fetch_catalog",
        "kivp_adapter.fetch_samples",
        "kivp_adapter.profile_schemas",
        "kivp_adapter.experiments",
        "kivp_adapter.schema_gen",
        "kivp_adapter.fit_connect.probe",
    ):
        proc = subprocess.run(
            [sys.executable, "-m", module, "--help"],
            capture_output=True,
            text=True,
            check=False,
        )
        assert proc.returncode == 0, f"{module} --help failed: {proc.stderr}"
