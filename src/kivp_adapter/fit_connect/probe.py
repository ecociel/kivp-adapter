"""CLI probe verifying FIT-Connect TEST connectivity and OAuth2 credentials."""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from .client import (
    fetch_oauth_token,
    find_routes,
    get_destination_key,
    get_destination_public,
    get_submission_api_info,
    list_my_destinations,
)
from .config import config_from_env
from .crypto import validate_encryption_jwk


def _load_dotenv(path: Path) -> dict[str, str]:
    merged = dict(os.environ)
    if not path.exists():
        return merged
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, val = line.partition("=")
        merged.setdefault(key.strip(), val.strip().strip('"').strip("'"))
    return merged


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Verify FIT-Connect TEST endpoints and optional SSP credentials."
    )
    parser.add_argument("--env-file", type=Path, default=Path(".env"))
    parser.add_argument("--destination-id", default=None, help="Optional TEST Destination UUID to inspect")
    parser.add_argument("--leika-key", default="99015004037000")
    parser.add_argument("--ars", default="110000000000")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    env = _load_dotenv(args.env_file)
    config = config_from_env(env)
    from_destination_id = env.get("FIT_CONNECT_FROM_DESTINATION_ID")
    destination_id = args.destination_id or env.get("FIT_CONNECT_DESTINATION_ID")

    print("1. Checking Submission API v3 info (public TEST)...")
    info = get_submission_api_info(config)
    print("   OK:", json.dumps(info))

    print(f"2. Checking Routing API v2 for LeiKa={args.leika_key}, ARS={args.ars}...")
    routes = find_routes(config, leika_key=args.leika_key, ars=args.ars)
    print(f"   OK: {len(routes)} route(s) returned")

    if config.client_id and config.client_secret:
        print("3. Requesting OAuth2 token from FIT-Connect TEST (client_secret_post)...")
        try:
            token = fetch_oauth_token(config)
        except Exception as exc:
            print(f"   ERROR: {exc}", file=sys.stderr)
            return 1
        print(f"   OK: token_type={token.token_type}, expires_in={token.expires_in}, scope={token.scope}")

        print("4. Listing destinations visible to this client (Destination API v3)...")
        try:
            dests = list_my_destinations(config, token.access_token)
            count = len(dests.get("destinations", []))
            print(f"   OK: {count} destination(s) returned")
        except Exception as exc:
            print(f"   Note: GET /v3/destinations returned {exc} (normal for sender-only clients without manage-destinations)")
    else:
        print("3. Skipped OAuth2 token check (FIT_CONNECT_CLIENT_ID / FIT_CONNECT_CLIENT_SECRET not set).")
        print("   Register TEST credentials at https://portal.auth-testing.fit-connect.fitko.dev")

    if from_destination_id:
        print(f"5. Inspecting sender C-destination {from_destination_id}...")
        src_dest = get_destination_public(config, from_destination_id)
        print(f"   OK: status={src_dest.status}, type={src_dest.destination_type}, metadataVersions={list(src_dest.metadata_versions)}")

    if destination_id:
        print(f"6. Inspecting target Destination {destination_id} public info and JWK...")
        if config.client_id and destination_id == config.client_id:
            print(
                "   ERROR: FIT_CONNECT_DESTINATION_ID matches FIT_CONNECT_CLIENT_ID. "
                "Set FIT_CONNECT_DESTINATION_ID to a Type-A receiver Destination UUID, not your OAuth client ID.",
                file=sys.stderr,
            )
            return 1
        try:
            dest = get_destination_public(config, destination_id)
        except Exception as exc:
            print(f"   ERROR: Could not fetch public Destination {destination_id}: {exc}", file=sys.stderr)
            return 1
        print(f"   OK: status={dest.status}, type={dest.destination_type}, encryptionKid={dest.encryption_kid}")
        if dest.encryption_kid:
            jwk_doc = get_destination_key(config, destination_id, dest.encryption_kid)
            validate_encryption_jwk(jwk_doc)
            print("   OK: RSA-OAEP-256 >= 4096-bit encryption JWK verified")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
