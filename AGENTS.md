# Agent rules

Hard rules from Jan, 2026-12-01. These are constraints, not preferences.

## Web framework: Django only

Django is the only web framework. Any UI is server-side rendered Django templates. Use plain JavaScript only for small interactive touches. No React, no SPA or client-side rendering frameworks, and no Vue, Svelte, Angular, Next.js or similar.

## Package management: uv only

Use uv for resolving dependencies, virtual environments and installs (`uv init`, `uv add`, `uv sync`, `uv run`). Commit `uv.lock`. No pip, no pip-tools, no Poetry.

## Functional Python as far as possible

Prefer pure functions, `map`/`filter`/`reduce`, comprehensions, immutable data (frozen dataclasses, `NamedTuple`s, tuples) and function composition. Avoid classes and mutable state wherever a functional approach works. Where Django needs classes (models, forms, migrations, admin), keep them thin and put the logic in pure functions. Use function-based views only. Keep side effects (I/O, HTTP, database access) at the edges.

## Database: PostgreSQL only

Use PostgreSQL only, through Django's PostgreSQL backend. No SQLite and no MySQL anywhere, including tests, local development and CI — use a Postgres container or service. Design models for Postgres: `UUIDField`, `JSONField` (JSONB), timestamptz, `ArrayField` where it fits, indexes, and database-level constraints.

## Project rules

- Never commit credentials, client secrets or private keys.
- Never touch the FIT-Connect production environment.
- `docs/reference/` is the source of truth for FIT-Connect and PVOG facts. Do not invent API behaviour, endpoints or field names.
- No official FITKO Python SDK exists. Build a thin client on the documented REST APIs plus an established JOSE library. Do not hand-roll crypto.
