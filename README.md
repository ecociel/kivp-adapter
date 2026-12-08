# KIVP-adapter

A generic Python FIT-Connect adapter that maps a FIM-seeded canonical schema to provider-specific schemas using declarative mapping rules, escalating non-declarative transforms to sandboxed WebAssembly modules, serving the Deutschland App.

Hard project rules live in [AGENTS.md](AGENTS.md). Primary FIT-Connect, PVOG, and FIM specifications live in [docs/reference/](docs/reference/).

## Current capabilities

1. **FIM XDF 2.0 and 3.0.0 XML parser** (`src/kivp_adapter/parse_xdf.py`). Parses all 50 committed FIM Stammdatenschemata with full group nesting, cardinalities, nested rules, inline value lists, `praezisierung` constraints, code-list URNs, and LeiKa keys.
2. **Offline Hybrid JSON Schema generator** (`src/kivp_adapter/schema_gen.py`). Generates valid JSON Schema Draft 2020-12 with `x-kivp-*` Baukasten, XDF2/XDF3 ID, code-list, and FIT-Connect attachment annotations for all 50 schemas, including the 9 where the `fimportal.de` online converter fails.
3. **Pure declarative mapping engine** (`src/kivp_adapter/mapping.py`). Maps canonical citizen payloads to target FIM schemas via YAML or Python mapping rules, handling Baukasten fields, direct FIM IDs, partial-date decomposition, code-list tables, and FIT-Connect file attachments, while explicitly flagging non-declarative rules for WASM escalation.
4. **Thin FIT-Connect v3 REST and JOSE client** (`src/kivp_adapter/fit_connect/`). Targets FIT-Connect TEST only, blocks production hosts at config validation, performs RFC 7516 JWE encryption (`RSA-OAEP-256` and `A256GCM` with 4096-bit RSA key enforcement), builds schema-validated v3 metadata, verifies `PS512` JWS and HMAC callbacks, and includes a live TEST probe CLI (`kivp-fitconnect-probe`).
5. **Django and PostgreSQL vertical slice** (`src/kivp_adapter/web/`, `manage.py`, `docker-compose.yml`). Server-side rendered Django templates and function-based views backed exclusively by PostgreSQL.

## Canonical schema evaluation summary

Experiments across all 50 real FIM Stammdatenschemata (33 XDF 2.0 and 17 XDF 3.0.0, 3,864 field occurrences) are documented in [docs/evaluation.md](docs/evaluation.md) and stored in [experiment_results.json](experiment_results.json).

- **Hybrid JSON Schema generation.** 50 of 50 schemas produce valid Draft 2020-12 schemas offline.
- **FIM field ID reuse with XDF2/XDF3 normalization.** 61.0% of field occurrences (2,358 of 3,864) appear in 2 or more schemas, 28.4% (1,097) appear in 5 or more, and 39.0% (1,506) are unique to a single schema.
- **Baukasten common fields.** 19.2% (743 of 3,864) map to the 21 high-frequency BOB person, address, and contact fields.
- **XDF2 to XDF3 pair correspondence.** Inserting `000` after the two-digit Nummernkreis yields 100% XDF3 field overlap on both sampled pairs (170 of 170 on Wohngeld Mietzuschuss, 18 of 18 on Schwerbehindertenausweis).
- **Rules, code lists, and files.** All 1,039 rules contain prose definitions with 0 non-empty script bodies. Only 7 of 187 canonical code-list URNs appear in multiple versions. All 291 file fields across 44 schemas map to FIT-Connect attachment UUID references.

## Quick start

```bash
uv sync
docker compose up -d postgres
uv run python manage.py migrate
uv run python manage.py import_fim_schemas
uv run pytest
```

Run the canonical schema experiments or generate Hybrid JSON Schemas directly.

```bash
uv run run-experiments
uv run kivp-generate-schemas --only S00000000138_1.2.0
uv run profile-fim-schemas
```

To probe FIT-Connect TEST after registering credentials at `https://portal.auth-testing.fit-connect.fitko.dev`, copy `.env.example` to `.env`, set `FIT_CONNECT_CLIENT_ID` and `FIT_CONNECT_CLIENT_SECRET`, and run the probe command.

```bash
cp .env.example .env
uv run kivp-fitconnect-probe
```

## Project structure

- `src/kivp_adapter/parse_xdf.py` parses XDF 2.0 and 3.0.0 XML into immutable dataclasses.
- `src/kivp_adapter/canonical.py` defines canonical types, 21 Baukasten fields, and XDF2/XDF3 ID normalization.
- `src/kivp_adapter/schema_gen.py` generates Draft 2020-12 Hybrid JSON Schemas directly from XDF XML.
- `src/kivp_adapter/cross_schema_analysis.py` and `experiments.py` run cross-schema coverage and blind-spot audits.
- `src/kivp_adapter/mapping.py` executes pure config-first declarative mappings and reports WASM escalations.
- `src/kivp_adapter/fit_connect/` implements the TEST-only FIT-Connect v3 REST client, JOSE crypto, metadata builder, and probe CLI.
- `src/kivp_adapter/web/` implements the Django and PostgreSQL vertical slice with function-based views and SSR templates.
- `fim-schemas/` holds the 50 committed FIM sample schemas (`xdf.xml`, `meta.json`, and 41 portal `schema.json` files) plus `selection.json`.
- `docs/reference/` holds the mirrored FIT-Connect, PVOG, and FIM OpenAPI and JSON Schema specs.
