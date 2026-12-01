# Sample collection tools

Polite, unauthenticated access to the public FIM Portal API (`https://fimportal.de`, OpenAPI 0.26.9). At most one request per second. No catalog uploads.

Run with `uv` only (no pip):

```bash
# Refresh the latest-schema catalog (already saved under samples/_work/)
uv run samples/tools/fetch_catalog.py

# Download the 50 schemas listed in selection.json
uv run samples/tools/fetch_samples.py --skip-existing

# Recompute SAMPLES.md and PROFILE.md from the downloaded xdf.xml files
uv run --with lxml samples/tools/profile_schemas.py
```

`fetch_samples.py` writes each schema to `samples/fim-schemas/<S-ID>_<version>/` (`xdf.xml`, `schema.json` when offered or when the public converter succeeds, plus `meta.json`). JSON Schema is taken from `json_schema_files` immutable URLs when the portal offers them; otherwise the script may POST the already-downloaded XDF to `/tools/xdf2-json-schema-converter` or `/tools/xdf3-json-schema-converter` (a conversion tool, not a catalog upload).
