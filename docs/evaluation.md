# Canonical schema evaluation for KIVP-adapter

All measurements below come directly from running `uv run run-experiments` against all 50 committed XDF XML files in `fim-schemas/` (33 XDF 2.0 and 17 XDF 3.0.0, 3,864 total field occurrences, median 49 fields per schema, mean 77.3, max nesting depth 11). Exact machine-readable output lives in [experiment_results.json](../experiment_results.json).

## Executive summary

Recommended canonical architecture is **Hybrid JSON Schema plus Baukasten annotations**, generated directly from XDF XML with mechanical XDF2-to-XDF3 ID normalization.

1. **Offline Draft 2020-12 generation.** `src/kivp_adapter/schema_gen.py` generates and validates Draft 2020-12 JSON Schemas for all 50 of 50 schemas directly from XDF XML, closing the 9-schema (18%) failure gap in the `fimportal.de` online converter.
2. **Mechanical XDF2-to-XDF3 ID normalization.** Converting 9-character XDF 2.0 IDs (`F<NK><6d>`) to 12-character XDF 3.0.0 IDs (`F<NK>000<6d>`) raises cross-schema field ID reuse from 52.1% to 61.0% across 2 or more schemas, and reaches 100% field overlap on both XDF2/XDF3 pairs in the corpus.
3. **Baukasten normalization.** The 21 high-frequency BOB person, address, and contact fields cover 19.2% (743 of 3,864) of all field occurrences across 44 of 50 schemas, giving provider mappings stable semantic names across both XDF versions.
4. **Domain-specific tail.** The remaining 39.0% (1,506 of 3,864) of normalized field IDs appear in a single schema and reflect genuine administrative domain differences. Preserving them in the generated JSON Schema avoids inventing a lossy global vocabulary.

## Cross-schema canonicalization results

| Design | Shared >=2 schemas | Shared >=5 schemas | Unique to 1 schema | Unmapped |
|---|---:|---:|---:|---:|
| FIM-Baukasten (21 BOB fields, XDF2+XDF3) | 743 (19.2%) | 743 (19.2%) | 0 (0.0%) | 3,121 (80.8%) |
| Flat concept vocabulary (25 concepts) | 987 (25.5%) | 987 (25.5%) | 0 (0.0%) | 2,877 (74.5%) |
| FIM field ID reuse (raw unversioned IDs) | 2,014 (52.1%) | 993 (25.7%) | 1,850 (47.9%) | 0 (0.0%) |
| FIM field ID reuse (XDF2/XDF3 normalized) | 2,358 (61.0%) | 1,097 (28.4%) | 1,506 (39.0%) | 0 (0.0%) |

## XDF 2.0 to XDF 3.0.0 pair correspondence

Both XDF2/XDF3 pairs in the 50-schema corpus map cleanly once XDF 2.0 IDs are expanded to 12-character XDF 3.0.0 format.

| Procedure | XDF 2.0 | XDF 3.0.0 | Baukasten overlap | Normalized ID overlap |
|---|---|---|---:|---:|
| Wohngeld Mietzuschuss | `S00000159` v1.4 (173 fields) | `S00000000159` v2.1.0 (170 fields) | 21 of 21 (100.0%) | 170 of 170 XDF3 fields (100.0%, 3 XDF2-only) |
| Schwerbehindertenausweis | `S00000138` v1.0 (18 fields) | `S00000000138` v1.2.0 (18 fields) | 0 of 0 (uses Bundesredaktion `F00...` IDs) | 18 of 18 (100.0%) |

## Empirical closure of earlier blind spots

Parsing all 50 XDF XML files directly resolved four open questions from the initial evaluation.

### 1. Portal JSON Schema converter failures

Nine of the 50 schemas lacked a `schema.json` from `fimportal.de` due to missing code lists or HTTP 413 payload size limits (`S00000000159_2.1.0`, `S00000123_1.1`, `S01000000096_1.0.0`, `S03000364_1.0`, `S05000001296_3.2.0`, `S05000001297_2.2.0`, `S05000001307_1.0.0`, `S05000049_1.1`, `S06000358_1.0`). Generating Draft 2020-12 schemas directly from XDF XML in `src/kivp_adapter/schema_gen.py` produces valid schemas for all 50 schemas offline.

### 2. XDF Regeln (validation and dependency rules)

Across all 50 schemas there are **1,039 unique rules** (625 untyped XDF 2.0 rules and 414 XDF 3.0.0 type `K` Konsistenzregeln). Exactly **0 rules** contain a non-empty `<script>` body. Every XDF 2.0 `<script>` tag is an empty `function script() {}` stub. Rule text splits into 664 conditional field requirements, 229 UI visibility rules, 131 date validations, and 15 other business rules. KIVP therefore ignores UI visibility rules, expresses simple conditional requirements declaratively, and escalates cross-field business or calendar validations to WebAssembly only when a provider requires them.

### 3. Code-list versioning strategy

The corpus references **187 unique canonical code-list URNs** across **201 versioned URNs**. Only **7 canonical URNs** appear in more than one version across all 50 schemas (`staat`, `staatsangehoerigkeit`, `Vertretung`, `natuerliche-person-juristische-person-personenhandelsgesellschaft`, `verwandtschaftsverhältnis`, `handwerkskammern`, and `rechtsformen`). The hybrid schema pins each field's declared `canonical_version_uri` in `x-kivp-codelist` while allowing declarative mapping configs to key code-list lookup tables by canonical URN with version-specific overrides only where needed.

### 4. File upload strategy (`datentyp=file`)

File fields appear in **44 of 50 schemas** (291 unique field occurrences) with cardinalities `0:*` (184), `0:1` (121), `1:1` (112), and `1:*` (54). Per `docs/reference/openapi/fit-connect/metadata_latest.schema.json` and `fit-connect-metadata-schema/templates/schwerbehindertenausweis.example.json`, file fields are represented as UUIDv4 `attachmentId` strings inside Fachdaten (`"format": "uuid"`, `"x-kivp-file-strategy": "fit-connect-attachment"`) referencing encrypted attachments listed in `contentStructure.attachments`.

## Hybrid schema extension format

Each field definition in `$defs` carries normalized metadata so declarative mapping rules work identically across XDF 2.0 and XDF 3.0.0.

```json
"F60000000227V1.1.0": {
  "title": "Familienname",
  "type": "string",
  "x-kivp-fim-id": "F60000000227",
  "x-kivp-fim-version": "1.1.0",
  "x-kivp-fim-id-xdf2": "F60000227",
  "x-kivp-fim-id-xdf3": "F60000000227",
  "x-kivp-baukasten-id": "familienname",
  "x-kivp-concept": "person.name.family",
  "x-kivp-datentyp": "text",
  "x-kivp-feldart": "input"
}
```

## Remaining external gaps

- **Kindergeld and Elterngeld schemas.** Neither procedure appears in the 1,384-schema public `fimportal.de` latest catalog. Obtaining their Stammdatenschemata requires FITKO contact or Landesredaktion access.
- **Provider-specific WASM escalation rate.** Intrinsic date-component decomposition (`Tag`, `Monat`, `Jahr`) is handled declaratively in `src/kivp_adapter/mapping.py`. Real WASM escalation frequency can only be measured once concrete authority Fachverfahren schemas are mapped.
- **FIT-Connect TEST runtime checks.** Credential-gated checks (OAuth token lifetime, C-destination behavior, live v3 submission events, callbacks, and reply encryption keys) are cataloged in [docs/reference/GAPS.md](reference/GAPS.md).
