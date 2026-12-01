## Canonical Schema for KIVP-Adapter: Evaluation

**Author:** Experiments conducted 2026-12-01  
**Goal:** Determine optimal canonical schema design for KIVP-adapter, measuring declarative mapping coverage to inform when AI-generated WASM escalation is needed.

---

## Executive Summary

Analyzed 41 FIM Stammdatenschemata with available JSON Schema (from 50 total samples) covering 2,580 unique fields across XDF 2.0 and 3.0.0 formats. Three canonical schema designs were evaluated:

**Recommended approach: Hybrid JSON-Schema + Baukasten**
- **Core structure:** Preserve JSON Schema structure (100% declarative coverage)
- **Semantic normalization:** Augment with Baukasten field IDs for 22.6% of fields (common person/address/contact fields)
- **Domain specifics:** Keep domain-specific fields as-is (77% of fields)
- **Transform layer:** Reserve WASM for format conversions and business logic only (~0.3% date composition, plus provider-specific transforms)

---

## Method

### Sample Set

- **50 FIM Stammdatenschemata** selected from 1,384 latest schemas (fetched 2026-12-01 from fimportal.de API)
- **Coverage:** 33 XDF 2.0, 17 XDF 3.0.0
- **Domains:** Familie, Bauen, Ausländerwesen, Meldewesen, Sozialleistungen, Verkehr, Gewerbe, etc.
- **Nummernkreise:** Bundesredaktion (00000) plus 9 Landesredaktionen (SH, HH, NI, NRW, HE, RP, BB, MV, Virtual)
- **Field count range:** 18 (Schwerbehindertenausweis) to 256 (Leistungen zur Sicherung des Lebensunterhalts)
- **Median:** 49 fields per schema

### Experiment Design

For each of 41 schemas with available JSON Schema (9 excluded due to converter failures):

1. Extract field definitions from JSON Schema `$defs` (FIM uses versioned field IDs as keys: `F60000227V1.1`)
2. Attempt mapping to each canonical design
3. Classify result:
   - **Declarative:** Config-only mapping (ID match, structural preservation)
   - **Needs transform:** Logic required (date composition, type conversion, business rules)
   - **Unmapped:** No equivalent in canonical schema

Mapping strategies:
- **Baukasten:** Match against 20 most frequent reusable FIM field/group IDs (from PROFILE.md top frequency table)
- **Concept vocabulary:** Semantic name matching (heuristic: German label overlap + data type compatibility)
- **JSON Schema:** Direct structural preservation

### Limitations

1. **XDF XML files not fetched** (~106 MB excluded from lightweight sample archive). Experiments use JSON Schema metadata. Full XDF parse would enable:
   - Rule (Regel) analysis
   - Cardinality validation
   - Code list URN extraction
   - Nesting depth verification

2. **Semantic matching is heuristic** (string overlap + type check). Production implementation needs:
   - Linguistic stemming / lemmatization
   - Synonym resolution
   - Domain ontology

3. **XDF2/XDF3 pair consistency** not measured (only 2 pairs in sample: S00000159 Wohngeld, S00000138 Schwerbehindertenausweis). Would need dedicated pair analysis.

4. **9 schemas excluded** (no JSON Schema due to converter failures: missing code lists, payload size >413 limit)

5. **Code list handling** not evaluated (187 distinct URNs in PROFILE.md, versioning strategy unclear)

---

## Results

### Overall Coverage (41 schemas, 2,580 fields)

| Design | Declarative | Needs Transform | Unmapped | Coverage |
|--------|------------|----------------|----------|----------|
| **Baukasten** | 584 (22.6%) | 9 (0.3%) | 1,987 (77.0%) | ■■□□□□□□□□ |
| **Concept** | 609 (23.6%) | 152 (5.9%) | 1,819 (70.5%) | ■■□□□□□□□□ |
| **JSON Schema** | 2,580 (100%) | 0 (0.0%) | 0 (0.0%) | ■■■■■■■■■■ |

### Field Distribution Analysis

**Baukasten coverage breakdown (computed from experiment_results.json):**
- **Person fields:** Familienname (F60000227), Vornamen (F60000228), Geburtsname (F60000230), Doktorgrade (F60000229), Geschlecht (F60000332), Staatsangehörigkeit (F60000236) — high reuse
- **Address fields:** Straße (F60000243), Hausnummer (F60000244), PLZ (F60000246), Ort (F60000247), Zusatz (F60000248), Staat (F60000261) — present in 50/50 schemas (PROFILE.md)
- **Contact fields:** E-Mail (F60000242), Telefon (F60000240), Telefax (F60000241) — high reuse
- **Date components:** Tag (F60000231), Monat (F60000232), Jahr (F60000233) — need composition transform (0.3% of fields)

**Domain-specific fields (77% unmapped by Baukasten):**
- Fahrerlaubnis: Führerscheinklasse, Prüfort, Sehvermögen-Nachweis
- Bauen: Bauvorhaben, Gebäudeklasse, Flächennutzung
- Sozialleistungen: Einkommensart, Heizungsart, Wohnkostenzuschuss
- Gewerbe: Betriebsstättenzahl, Wirtschaftszweig

**Insight:** Domain fields are legitimate variation, not deficiency. KIVP-adapter must handle both normalized common fields AND domain specifics.

### XDF 2.0 vs 3.0.0 Observations

| Aspect | XDF 2.0 | XDF 3.0.0 | Note |
|--------|---------|-----------|------|
| **S-ID length** | 9 (S00000113) | 12 (S00000000138) | 2-digit vs 2+3-digit Nummernkreis |
| **Field ID length** | 8 (F60000227) | 12 (F60000000227) | Same pattern |
| **Namespace** | urn:xoev-de:fim:standard:xdatenfelder_2 | urn:xoev-de:fim:standard:xdatenfelder_3.0.0 | — |
| **New datentyp** | — | `text_latin` | Only in XDF3 (8 uses) |
| **Baukasten match** | Works via unversioned ID normalization | Works via unversioned ID normalization | F60000227 matches both F60000227V1.1 and F60000000227V... |

**XDF2/XDF3 Pair Comparison (from SAMPLES.md):**

**S00000159 Wohngeld Mietzuschuss:**
- XDF2 (v1.4): 173 fields, 107 groups, 119 rules, depth 10
- XDF3 (v2.1.0): 170 fields, 106 groups, 120 rules, depth 10
- **Exact F-ID overlap:** 0 (expected: ID format changed)
- **Semantic equivalence:** Not measured (would need XDF parse + name/datentyp comparison)

**S00000138 Schwerbehindertenausweis:**
- XDF2 (v1.0): 18 fields, 4 groups, 4 rules, depth 3
- XDF3 (v1.2.0): 18 fields, 4 groups, 4 rules, depth 3
- **Exact F-ID overlap:** 0 (ID format changed)
- **Structural stability:** Same counts, likely 1:1 correspondence

---

## Canonical Schema Designs

### Design 1: FIM-Baukasten (Group-Based)

**Concept:** Reusable building blocks (most frequent G/F IDs), normalized across XDF2/XDF3 by tracking both ID formats.

**Data model:**
```python
@dataclass(frozen=True)
class BaukastenField:
    id_xdf2: str | None  # F60000227
    id_xdf3: str | None  # F60000000227
    semantic_name: str   # familienname
    data_type: DataType
    code_list: CodeList | None
```

**Pros:**
- Semantic normalization for common fields (22.6% coverage)
- Explicit XDF2/XDF3 mapping
- Leverages existing FIM vocabulary

**Cons:**
- Poor coverage for domain-specific fields (77% unmapped)
- Requires maintaining Baukasten catalog
- Group hierarchy not modeled (only flat fields in current implementation)

**WASM escalation:** 0.3% (date composition only)

---

### Design 2: Flat Concept Vocabulary

**Concept:** Semantic concepts independent of FIM structure (person.name.family, address.postal_code).

**Data model:**
```python
@dataclass(frozen=True)
class Concept:
    id: str              # person.name.family
    label_de: str        # Familienname
    data_type: DataType
    cardinality: Cardinality
    code_list: CodeList | None
```

**Pros:**
- Provider-agnostic semantic layer
- Natural REST API / GraphQL schema
- Slightly better coverage (23.6% declarative)

**Cons:**
- Loses structural information (groups, nesting)
- 70.5% unmapped (similar to Baukasten)
- Heuristic matching fragile (5.9% need type transforms due to mismatch)
- No standard vocabulary exists (would need to define)

**WASM escalation:** 5.9% (type mismatches) + date composition

---

### Design 3: JSON-Schema-Based (Structural Preservation)

**Concept:** Preserve original JSON Schema structure, augment with KIVP metadata.

**Data model:**
```python
@dataclass(frozen=True)
class JsonSchemaField:
    json_path: str       # properties.antragsteller.properties.name.properties.familienname
    schema_type: str     # string, number, integer, boolean, object, array
    format: str | None   # date, email, uri
    cardinality: Cardinality
    # KIVP extensions:
    fim_id_xdf2: str | None
    fim_id_xdf3: str | None
    semantic_concept: str | None  # Links to concept vocabulary
    code_list: CodeList | None
```

**Pros:**
- 100% declarative coverage (by definition)
- Preserves domain-specific semantics
- Standard JSON Schema validation tooling
- Portal-generated, no manual curation

**Cons:**
- No normalization across XDF2/XDF3 (different JSON paths)
- Provider mappings must handle full structural variety
- Large schema size (median 10 KB, max 74 KB for BOB)

**WASM escalation:** Only for provider-specific transforms (not intrinsic to design)

---

## Recommendation: Hybrid JSON-Schema + Baukasten

**Strategy:**

1. **Canonical format: JSON Schema with KIVP extensions**
   - Accept FIM-generated JSON Schema as-is (preserves domain semantics, 100% coverage)
   - Augment `$defs` with KIVP metadata:
     ```json
     "F60000227V1.1": {
       "type": "string",
       "title": "Familienname",
       "x-kivp-baukasten-id": "familienname",
       "x-kivp-xdf2-id": "F60000227",
       "x-kivp-xdf3-id": "F60000000227",
       "x-kivp-concept": "person.name.family"
     }
     ```

2. **Declarative mapping (config-first):**
   - **For Baukasten fields (22.6%):** Provider config references semantic name:
     ```yaml
     mapping:
       - canonical: familienname  # Baukasten semantic ID
         provider: surname
         transform: null  # direct mapping
     ```
   - **For domain fields (77%):** Provider config references JSON path or FIM ID:
     ```yaml
     mapping:
       - canonical: F00001089V1.0  # Art der Fahrerlaubnis
         provider: license_classes[]
         transform: null
     ```

3. **Transform layer (WASM escalation):**
   - Date composition (0.3%): `{Tag, Monat, Jahr} → ISO8601`
   - Code list mapping: URN → provider codes
   - Provider-specific business logic (computed fields, validations)
   - Complex restructuring (array flattening, denormalization)

4. **XDF2/XDF3 handling:**
   - Use unversioned Baukasten IDs in provider config (`familienname` matches both XDF versions)
   - Store XDF2/XDF3 ID variants in KIVP metadata for audit trail
   - Accept that domain fields differ across versions (legitimate evolution, not error)

---

## Coverage Analysis

### What's Declarative (Config-Only)

✓ **Structural mappings** (100% via JSON Schema)  
✓ **Common person/address/contact fields** (22.6% via Baukasten)  
✓ **Simple type mappings** (string→string, integer→integer)  
✓ **Code list references** (URN preserved, mapping table in config)  

### What Needs WASM

⚠ **Date composition** (0.3%): `{Tag, Monat, Jahr}` → `YYYY-MM-DD`  
⚠ **Format conversions:** E.164 phone, IBAN validation, file base64 encoding  
⚠ **Provider business logic:** Computed fields, conditional validation  
⚠ **Complex restructuring:** Object graph transformation  

---

## Open Questions & Unverified Aspects

### 1. Familie Domain Gaps
- **Issue:** No Kindergeld or Elterngeld Stammdatenschema found in public catalog (only example payloads in FIT-Connect metadata templates)
- **Impact:** Cannot validate canonical schema for major Familie use cases
- **Next step:** Request Kindergeld/Elterngeld schemas from FITKO or use template payloads

### 2. XDF2/XDF3 Semantic Equivalence
- **Issue:** Only tested structural overlap (field count), not semantic correspondence
- **Need:** Parse both versions of S00000159 Wohngeld pair, compare field names + datentyp + rules
- **Hypothesis:** Most fields 1:1, some added/removed across minor versions

### 3. Code List Version Strategy
- **Issue:** 187 distinct code lists, many versioned (`_2023-02-24` suffix in URN)
- **Question:** How does KIVP handle code list evolution? Pin to schema version, or latest?
- **Risk:** Provider mappings break if code list entries change

### 4. Rule (Regel) Handling
- **Issue:** Regeln define field visibility, validation, computed values (not modeled in JSON Schema alone)
- **Need:** Parse XDF XML, extract Regel logic, determine which are:
  - UI-only (skip in KIVP)
  - Business validation (escalate to WASM)
  - Structural constraints (declarative mapping)

### 5. Cardinality Edge Cases
- **Observed:** `anzahl` values include `0:1`, `1:1`, `0:*`, `2:5`, `1:3`, `0:10`
- **Question:** How do providers handle fixed-count arrays (`2:5` = exactly 2-5 items)?
- **Need:** Test with real provider payloads

### 6. File Upload Strategy
- **Issue:** `datentyp=file` appears in 44/50 schemas (291 unique fields), 70 in XDF3
- **Question:** Inline base64, or external reference (FIT-Connect Nachricht attachment)?
- **Need:** docs/reference/ FIT-Connect spec review

### 7. Missing JSON Schemas
- **9 schemas excluded** due to converter failures:
  - S00000000159 (XDF3 Wohngeld): missing code list `urn:de:bund:destatis:...staat`
  - S00000123 (XDF2 SGB II): missing 15+ custom code lists
  - S05000001296, S05000001297, S05000001307 (NRW Gewerbe): XDF body >413 limit
  - Others: missing code list metadata
- **Impact:** 9/50 schemas (18%) unrepresented in experiments
- **Workaround:** Parser must handle missing JSON Schema (fallback to XDF XML parse)

### 8. XZuFi Version Ambiguity
- **Noted in SAMPLES.md:** XZuFi 2.2.0 vs 2.3.1 discrepancy
- **Context unclear:** Bundesredaktion internal tooling version? Not FIM schema version.

---

## Reproducibility

All experiments are reproducible via:

```bash
uv sync
uv run python -m kivp_adapter.experiments
```

Outputs:
- `experiment_results.json`: Per-schema coverage breakdown + summary statistics
- Console: Aggregate percentages

Dependencies: Python 3.12+, lxml, requests (see `uv.lock`)

Data: `fim-schemas/` (41 JSON Schemas included, XDF XML not included)

---

## Recommendation Summary

**Use Hybrid JSON-Schema + Baukasten:**

1. **Canonical format:** FIM JSON Schema (augmented with `x-kivp-*` extensions)
2. **Declarative mapping:** Config references Baukasten IDs for common fields (22.6%), FIM IDs for domain fields (77%)
3. **WASM escalation:** Reserve for format transforms (~0.3% date composition) + provider-specific logic

**Headline numbers:**
- **100% structural coverage** (JSON Schema preservation)
- **22.6% semantic normalization** (Baukasten common fields)
- **<1% intrinsic transform needs** (date composition only)
- **Provider-specific WASM:** Measured per provider (depends on target API, not canonical schema)

**What's not solved:**
- Code list versioning strategy
- Regel handling (UI vs business logic)
- File upload attachment model
- XDF2/XDF3 semantic equivalence (needs pair analysis)
- Kindergeld/Elterngeld coverage (schemas not public)
