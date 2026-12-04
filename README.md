# KIVP-adapter

A generic FIT-Connect consumer (Python) that maps a canonical schema seeded from the FIM data-field vocabulary to provider-specific schemas, via config-first declarative mapping rules that escalate to sandboxed AI-generated WebAssembly modules when a transform can't be expressed declaratively, serving the Deutschland App.

Hard project rules are in [AGENTS.md](AGENTS.md). Source facts for FIT-Connect, PVOG and FIM live in [docs/reference/](docs/reference/).

## Canonical Schema Experiments

This repository includes experiments to determine the optimal canonical schema design for KIVP-adapter, based on analysis of 50 real FIM Stammdatenschemata.

**Key findings:**
- **Recommended approach:** Hybrid JSON-Schema + Baukasten
- **Coverage:** 100% structural (JSON Schema) + 22.6% semantic normalization (Baukasten common fields)
- **WASM escalation:** <1% intrinsic (date composition), plus provider-specific transforms

See [docs/evaluation.md](docs/evaluation.md) for the complete evaluation.

### Quick Start

```bash
# Install dependencies
uv sync

# Run experiments on sample schemas
uv run python -m kivp_adapter.experiments

# Results written to experiment_results.json
```

### Project Structure

```
src/kivp_adapter/
  __init__.py
  canonical.py        # Three candidate canonical schema designs
  experiments.py      # Coverage measurement experiments
  parse_xdf.py        # XDF XML parser (typed, immutable)
  httputil.py         # Rate-limited FIM Portal API access
  
tests/
  test_parse_xdf.py   # Parser tests

fim-schemas/          # 50 FIM sample schemas (41 with JSON Schema)
  S*/meta.json        # API metadata
  S*/schema.json      # JSON Schema (when available)

docs/
  evaluation.md       # Detailed evaluation report
```

### Sample Data

The `fim-schemas/` directory contains 50 FIM Stammdatenschemata samples:
- **33 XDF 2.0** + **17 XDF 3.0.0**
- **41 with JSON Schema** (9 excluded: converter failures)
- **Coverage:** Bundesredaktion + 9 Landesredaktionen
- **Domains:** Familie, Bauen, Meldewesen, Verkehr, Gewerbe, Sozialleistungen, etc.

Field inventory and frequency profile in [PROFILE.md](PROFILE.md).  
Sample manifest in [SAMPLES.md](SAMPLES.md).

XDF XML files (~106 MB) are **not included**. To fetch them:

```bash
# Requires public fimportal.de API access, ≤1 req/s
uv run python -m kivp_adapter.fetch_samples --skip-existing
```
