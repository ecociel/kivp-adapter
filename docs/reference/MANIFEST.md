# Source manifest (FIT-Connect / PVOG / FIM)

This file replaces the interim manifest from the initial commit. It is the full knowledge-base manifest of 2026-12-01 (Europe/Zurich), with the SDK-landscape and FIM row files merged in as sections at the end.

**Paths:** entries of the form `sources/…`, `notes/…`, `tools/…` or absolute `/workspace/knowledge/fit-connect/…` refer to the knowledge base on the agent's box (`/workspace/knowledge/fit-connect/`). They are not paths in this git repository. Only the files listed under "Mirrored in this repository" below are present in the tree, under `docs/reference/`.

**Mirrored in this repository** (same bytes as the knowledge-base copies, including already-redacted example secrets):

| Knowledge-base path | Path in this repository | Original URL | version |
| --- | --- | --- | --- |
| `sources/schema.fitko.de/destination-api_latest-v1.yaml` | `docs/reference/openapi/fit-connect/destination-api_latest-v1.yaml` | https://schema.fitko.de/fit-connect/destination-api/latest-v1/destination-api.yaml | 1.12.0 |
| `sources/schema.fitko.de/destination-api_latest-v2.yaml` | `docs/reference/openapi/fit-connect/destination-api_latest-v2.yaml` | https://schema.fitko.de/fit-connect/destination-api/latest-v2/destination-api.yaml | 2.3.0 |
| `sources/schema.fitko.de/destination-api_latest-v3.yaml` | `docs/reference/openapi/fit-connect/destination-api_latest-v3.yaml` | https://schema.fitko.de/fit-connect/destination-api/latest-v3/destination-api.yaml | 3.1.0 |
| `sources/schema.fitko.de/submission-api_latest-v1.yaml` | `docs/reference/openapi/fit-connect/submission-api_latest-v1.yaml` | https://schema.fitko.de/fit-connect/submission-api/latest-v1/submission-api.yaml | 1.14.0 |
| `sources/schema.fitko.de/submission-api_latest-v2.yaml` | `docs/reference/openapi/fit-connect/submission-api_latest-v2.yaml` | https://schema.fitko.de/fit-connect/submission-api/latest-v2/submission-api.yaml | 2.0.0 |
| `sources/schema.fitko.de/submission-api_latest-pu-v2.yaml` | `docs/reference/openapi/fit-connect/submission-api_latest-pu-v2.yaml` | https://schema.fitko.de/fit-connect/submission-api/latest-pu-v2/submission-api.yaml | 2.0.0-pu |
| `sources/schema.fitko.de/submission-api_latest-v3.yaml` | `docs/reference/openapi/fit-connect/submission-api_latest-v3.yaml` | https://schema.fitko.de/fit-connect/submission-api/latest-v3/submission-api.yaml | 3.1.1 |
| `sources/schema.fitko.de/routing-api_1.4.0.yaml` | `docs/reference/openapi/fit-connect/routing-api_1.4.0.yaml` | https://schema.fitko.de/fit-connect/routing-api/1.4.0/routing-api.yaml | 1.4.0 |
| `sources/schema.fitko.de/routing-api_2.1.0.yaml` | `docs/reference/openapi/fit-connect/routing-api_2.1.0.yaml` | https://schema.fitko.de/fit-connect/routing-api/2.1.0/routing-api.yaml | 2.1.0 |
| `sources/schema.fitko.de/metadata_latest.schema.json` | `docs/reference/openapi/fit-connect/metadata_latest.schema.json` | https://schema.fitko.de/fit-connect/metadata/latest/metadata.schema.json | latest (`$id`) |
| `sources/pvog.fitko.net/bereitstelldienst_api-docs.json` | `docs/reference/openapi/pvog/bereitstelldienst_api-docs.json` | https://pvog.fitko.net/bereitstelldienst/api/v3/api-docs | 6.23.0 |
| `sources/pvog.fitko.net/sammlerdienst_api-docs.json` | `docs/reference/openapi/pvog/sammlerdienst_api-docs.json` | https://pvog.fitko.net/sammlerdienst/api/v3/api-docs | 7.21.1 |
| `sources/pvog.fitko.net/suchdienst_api-docs.json` | `docs/reference/openapi/pvog/suchdienst_api-docs.json` | https://pvog.fitko.net/suchdienst/api/v3/api-docs | 11.20.0 |
| `sources/fim/fimportal.de/openapi.json` | `docs/reference/openapi/fim/openapi.json` | https://fimportal.de/openapi.json | 0.26.9 |

The bundled OpenAPI / JSON Schema files already in the repository match the knowledge-base copies. Their `info.version` values agree with the git.fitko.de tags recorded below (Submission API **3.1.1**, Routing API **2.1.0**, Destination API **3.1.0** / 2.3.0 / 1.12.0). Those files were left unchanged in this commit.

`docs/reference/GAPS.md` is a copy of the knowledge-base `GAPS.md`.

---

## MANIFEST: FIT-Connect knowledge base sources

Every source here was fetched **2026-12-01** (box clock, Europe/Zurich) unless a row says otherwise. Each one is saved as fetched under `sources/`. HTML pages also have a markdown extraction (`.md`) whose first line records the URL, fetch date and title. PDFs have a `pdftotext -layout` conversion (`.txt`).

**Primary vs secondary:** every source in this manifest is **primary**: FITKO, IT-PLR, KoSIT/XRepository, the Bund (BGBl, gesetze-im-internet.de, id.bund.de) or the FIM portal. No blogs or vendor material are listed here. The PVOG "blog" entries are FITKO's own product announcements on pvog.fitko.de, so they count as primary too.

**Merged in this file (originally owned by other workers and not listed in the knowledge-base `MANIFEST.md`):**

- `sources/sdk/`, `notes/sdk-landscape.md` and `MANIFEST-sdk-rows.md` belonged to the SDK-landscape worker; those rows are in the **SDK sources** section below.
- `sources/fim/` and `MANIFEST-fim-rows.md` belonged to the FIM worker; those rows are in the **FIM sources** section below.
- The docs.fitko.de SDK page that the SDK-landscape worker relies on is also mirrored in the knowledge base: `sources/docs.fitko.de/fit-connect/docs/sdks/overview.{html,md}` (https://docs.fitko.de/fit-connect/docs/sdks/overview), listed in the docs.fitko.de table below.

**Redactions (credential hygiene):** some fetched docs and spec examples contain illustrative client secrets or callback secrets. These were replaced in place with `[REDACTED-example-secret-from-docs]`. No other bytes were changed. Affected files:

- `schema.fitko.de/{submission-api_latest-v1,_latest-v2,_latest-pu-v2,destination-api_latest-v1,_v2,_v3}.yaml`
- the matching `git.fitko.de/*/examples/*.yaml` and `destination-api/*/schemas/create-callback.yaml`
- `docs.fitko.de/fit-connect/docs/{getting-started/authentication, details/callbacks, sending/start-submission, sending/accept-reject, receiving/destination-management, sdks/java-sdk/overview}.{html,md}`

A re-download on 2026-12-01 showed the redacted lines were the **only** differences from upstream (verified by diff). No private keys (`BEGIN … PRIVATE KEY`, JWK `"d"`) were found.

**Version/commit columns:** the value is taken from the source itself: spec `info.version`, git tag/commit, document "Stand", or the page's "Letztes Update". "–" means the page shows none.

## 1. API specifications (machine-readable)

| URL | fetch date | version / commit | covers | saved as |
|---|---|---|---|---|
| https://git.fitko.de/fit-connect/submission-api (archive of commit d95eab189dd18613c825bf6e80cd636d0ff81ef2) | 2026-12-01 | HEAD = tag **3.1.1** (2026-11-13); CHANGELOG top [3.1.1]. Source `info.version` is placeholder `API_VERSION` | Submission API source specs v1/v2/v3, examples, CHANGELOG | `sources/git.fitko.de/submission-api@d95eab189dd1/` |
| https://git.fitko.de/fit-connect/routing-api (commit 0196c9314eda3c9c7a6aa27db63c18167bd0a79f) | 2026-12-01 | tag **2.1.0** (2026-09-30); CHANGELOG stale ("[2.0.0] - Unrelease") | Routing API source spec | `sources/git.fitko.de/routing-api@0196c9314eda/` |
| https://git.fitko.de/fit-connect/destination-api (commit 9d45e3fc81e077c5c425a921c9d5028fd458f068) | 2026-12-01 | tags **3.1.0 / 2.3.0 / 1.12.0** | Destination API source specs v1–v3 | `sources/git.fitko.de/destination-api@9d45e3fc81e0/` |
| https://git.fitko.de/fit-connect/metadata-schema (commit 5e5d98cae3130bfd8f191eb8b4984cc424a40cd5) | 2026-12-01 | CHANGELOG top: metadata-3.0.0, dataset-reply-channel-1.0.0, dataset-process-1.0.0 (2026-06-16) | Metadata JSON schema + datasets | `sources/git.fitko.de/metadata-schema@5e5d98cae313/` |
| https://git.fitko.de/fit-connect/event-payload (commit 71c66a7e5cb8828faecee0a2f8f1a02d8fb3f771) | 2026-12-01 | CHANGELOG top released: 1.2.2 | SET payload schemas (problems, auth tags) | `sources/git.fitko.de/event-payload@71c66a7e5cb8/` |
| https://schema.fitko.de/fit-connect/submission-api/latest-v3/submission-api.yaml | 2026-12-01 | info.version **3.1.1** | Bundled Submission API v3 | `sources/schema.fitko.de/submission-api_latest-v3.yaml` |
| https://schema.fitko.de/fit-connect/submission-api/latest-v2/submission-api.yaml | 2026-12-01 | 2.0.0 | Bundled Submission API v2 (deprecated) | `sources/schema.fitko.de/submission-api_latest-v2.yaml` (redacted) |
| https://schema.fitko.de/fit-connect/submission-api/latest-pu-v2/submission-api.yaml | 2026-12-01 | 2.0.0-pu | Submission API v2 "pu" variant | `sources/schema.fitko.de/submission-api_latest-pu-v2.yaml` (redacted) |
| https://schema.fitko.de/fit-connect/submission-api/latest-v1/submission-api.yaml | 2026-12-01 | 1.14.0 | Submission API v1 (switched off) | `sources/schema.fitko.de/submission-api_latest-v1.yaml` (redacted) |
| https://schema.fitko.de/fit-connect/destination-api/latest-v3/destination-api.yaml | 2026-12-01 | 3.1.0 | Destination API v3 | `sources/schema.fitko.de/destination-api_latest-v3.yaml` (redacted) |
| https://schema.fitko.de/fit-connect/destination-api/latest-v2/destination-api.yaml | 2026-12-01 | 2.3.0 | Destination API v2 | `sources/schema.fitko.de/destination-api_latest-v2.yaml` (redacted) |
| https://schema.fitko.de/fit-connect/destination-api/latest-v1/destination-api.yaml | 2026-12-01 | 1.12.0 | Destination API v1 | `sources/schema.fitko.de/destination-api_latest-v1.yaml` (redacted) |
| https://schema.fitko.de/fit-connect/routing-api/2.1.0/routing-api.yaml | 2026-12-01 | 2.1.0 (= latest) | Routing API v2 | `sources/schema.fitko.de/routing-api_2.1.0.yaml` |
| https://schema.fitko.de/fit-connect/routing-api/1.4.0/routing-api.yaml | 2026-12-01 | 1.4.0 | Routing API v1 (switched off) | `sources/schema.fitko.de/routing-api_1.4.0.yaml` |
| https://schema.fitko.de/fit-connect/metadata/latest/metadata.schema.json | 2026-12-01 | `$id` …/metadata/latest/ | Metadata schema (latest) | `sources/schema.fitko.de/metadata_latest.schema.json` |
| https://pvog.fitko.net/bereitstelldienst/api/v3/api-docs | 2026-12-01 | 6.23.0 | PVOG Bereitstelldienst OpenAPI (PROD) | `sources/pvog.fitko.net/bereitstelldienst_api-docs.json` |
| https://pvog.fitko.net/suchdienst/api/v3/api-docs | 2026-12-01 | 11.20.0 | PVOG Suchdienst OpenAPI (PROD) | `sources/pvog.fitko.net/suchdienst_api-docs.json` |
| https://pvog.fitko.net/sammlerdienst/api/v3/api-docs | 2026-12-01 | 7.21.1 | PVOG Sammlerdienst OpenAPI (PROD) | `sources/pvog.fitko.net/sammlerdienst_api-docs.json` |
| Live probes of `/vN/info` and `/.well-known/jwks.json` on TEST/STAGE/PROD (URLs inside the file) | 2026-12-01 ~14:11 CET | observed versions (see notes/environments.md) | Unauthenticated GETs only | `sources/live-probe_2026-12-01.tsv` |

## 2. Standards (XRepository / KoSIT)

| URL | fetch date | version | covers | saved as |
|---|---|---|---|---|
| https://www.xrepository.de/api/xrepository/urn:xoev-de:fim:standard:xzufi_2.3.1:dokument:Spezifikation | 2026-12-01 | XZuFi 2.3.1, spec dated 2025-04-02 | XZuFi specification PDF | `sources/xrepository.de/XZuFi_2.3.1_Spezifikation.{pdf,txt}` |
| https://www.xrepository.de/api/xrepository/urn:xoev-de:fim:standard:xzufi_2.3.1:xmlschema | 2026-12-01 | 2.3.1 | XZuFi XSD bundle (8 XSDs extracted to `XZuFi_2.3.1_XML-Schema/xsd/`) | `sources/xrepository.de/XZuFi_2.3.1_XML-Schema.zip` |
| https://www.xrepository.de/api/standard/urn:xoev-de:fim:standard:xzufi | 2026-12-01 | – | XZuFi standard metadata | `sources/xrepository.de/xzufi_standard.xml` |
| https://www.xrepository.de/api/version_standard/urn:xoev-de:fim:standard:xzufi_2.3.1 | 2026-12-01 | 2.3.1 | XZuFi 2.3.1 version metadata | `sources/xrepository.de/xzufi_2.3.1_version.xml` |
| https://www.xrepository.de/api/codeliste/urn:xoev-de:fim:codeliste:xzufi.kommunikationssystemtyp | 2026-12-01 | – | Code list metadata | `sources/xrepository.de/xzufi.kommunikationssystemtyp_codeliste.xml` |
| https://www.xrepository.de/api/xrepository/urn:xoev-de:fim:codeliste:xzufi.kommunikationssystemtyp_2:technischerBestandteilGenericode | 2026-12-01 | code list version 2 | Kommunikationssystemtyp codes (004 = FIT-Connect) | `sources/xrepository.de/xzufi.kommunikationssystemtyp_2_genericode.xml` |
| https://www.xrepository.de/details/urn:xoev-de:fim:standard:xzufi | 2026-12-01 | – | SPA shell only (no content) | `sources/xrepository.de/xzufi_details.html` |

## 3. Law and decisions

| URL | fetch date | version / stand | covers | saved as |
|---|---|---|---|---|
| https://www.gesetze-im-internet.de/ozg/BJNR313800017.html | 2026-12-01 | Vollzitat: last amended by Art. 3 G v. 06.10.2026 (BGBl. 2026 I Nr. 289); Art. 21 G v. 22.7.2026 "dokumentarisch noch nicht abschließend bearbeitet" | OZG consolidated text | `sources/gesetze-im-internet.de/ozg_BJNR313800017.{html,txt}` |
| https://www.gesetze-im-internet.de/ozg/index.html | 2026-12-01 | same | OZG index | `sources/gesetze-im-internet.de/ozg_index.html` |
| https://www.gesetze-im-internet.de/ozg/OZG.pdf | 2026-12-01 | same | OZG PDF | `sources/gesetze-im-internet.de/ozg.{pdf,txt}` |
| https://www.gesetze-im-internet.de/ozg/xml.zip | 2026-12-01 | same | OZG XML | `sources/gesetze-im-internet.de/ozg_xml.zip` |
| https://www.recht.bund.de/bgbl/1/2024/245/VO.html | 2026-12-01 | BGBl. 2024 I Nr. 245 | OZGÄndG landing page (published hash) | `sources/recht.bund.de/bgbl_2024_I_245_OZGAendG.html` |
| https://www.recht.bund.de/bgbl/1/2024/245/regelungstext.pdf?__blob=publicationFile&v=1 | 2026-12-01 | Gesetz vom 19.07.2024, ausgegeben 23.07.2024; MD5 db8498fb64397fcf75f430a6fdb1a90c (= published) | OZG-Änderungsgesetz (OZG 2.0) official text | `sources/recht.bund.de/bgbl_2024_I_245_OZGAendG_regelungstext.{pdf,txt}` |
| https://www.recht.bund.de/bgbl/1/2026/224/VO.html | 2026-12-01 | BGBl. 2026 I Nr. 224 | Infrastruktur-Zukunftsgesetz landing page | `sources/recht.bund.de/bgbl_2026_I_224.html` |
| https://www.recht.bund.de/bgbl/1/2026/224/regelungstext.pdf?__blob=publicationFile&v=1 | 2026-12-01 | G v. 22.07.2026; MD5 b923af30a432a5a2a6ec09eceb85da4a | Art. 21: inserts OZG § 1a(5) (gemeinsames Verwaltungsportal by 31.12.2027) | `sources/recht.bund.de/bgbl_2026_I_224_regelungstext.{pdf,txt}` |
| https://www.recht.bund.de/bgbl/1/2026/289/VO.html | 2026-12-01 | BGBl. 2026 I Nr. 289 | "Gesetz zur Stärkung des Innovations- und Wirtschaftsstandorts Deutschland durch Erprobungsfreiräume" landing page | `sources/recht.bund.de/bgbl_2026_I_289.html` |
| https://www.recht.bund.de/bgbl/1/2026/289/regelungstext.pdf?__blob=publicationFile&v=1 | 2026-12-01 | G v. 06.10.2026; MD5 0ac57eeed7b8282e589ef5fff44c3d09 | Art. 3: inserts OZG § 13 (EUDI wallet trial clause) | `sources/recht.bund.de/bgbl_2026_I_289_regelungstext.{pdf,txt}` |
| https://www.it-planungsrat.de/fileadmin/beschluesse/2022/Beschluss2022-32_FIT-Connect_AL1_Projektabschlussbericht.pdf | 2026-12-01 | – | FIT-Connect project final report | `sources/it-planungsrat.de/…AL1_Projektabschlussbericht.{pdf,txt}` |
| https://www.it-planungsrat.de/fileadmin/beschluesse/2022/Beschluss2022-32_FIT-Connect_AL2_Technischer-Abschlussbericht.pdf | 2026-12-01 | v1.0.0, Stand 11.05.2022 | Technical final report (architecture; PVOG/DVDV routing; ops ch. 8) | `sources/it-planungsrat.de/…AL2_Technischer-Abschlussbericht.{pdf,txt}` |
| https://www.it-planungsrat.de/fileadmin/beschluesse/2022/Beschluss2022-32_FIT-Connect_AL3_Protokoll.pdf | 2026-12-01 | – | Annex 3, protocol | `sources/it-planungsrat.de/…AL3_Protokoll.{pdf,txt}` |
| https://www.it-planungsrat.de/fileadmin/beschluesse/2022/Beschluss2022-32_FIT-Connect_AL4_Folien.pdf | 2026-12-01 | – | Annex 4, slides | `sources/it-planungsrat.de/…AL4_Folien.{pdf,txt}` |
| https://www.fitko.de/fileadmin/fitko/projektmanagement/fit-connect/20211021_Sachstandsbericht-FIT-Connect_Langfassung_V1.1.pdf | 2026-12-01 | V1.1, 2021-10-21 | FIT-Connect status report (long version) | `sources/fitko.de/20211021_Sachstandsbericht-FIT-Connect_Langfassung_V1.1.{pdf,txt}` |

## 4. PVOG concept documents (pvog.fitko.de)

| URL | fetch date | version | covers | saved as |
|---|---|---|---|---|
| https://pvog.fitko.de/pdfs/Konzept_Online_Gateway_Sammlerdienst_2_3_1.pdf | 2026-12-01 | 2.3.1 | Sammlerdienst concept | `sources/pvog.fitko.de/Konzept_Online_Gateway_Sammlerdienst_2_3_1.{pdf,txt}` |
| https://pvog.fitko.de/pdfs/Konzept_Online_Gateway_Sammlerdienst_2_2_0.pdf | 2026-12-01 | 2.2.0 | Older Sammlerdienst concept | `sources/pvog.fitko.de/Konzept_Online_Gateway_Sammlerdienst_2_2_0.{pdf,txt}` |
| https://pvog.fitko.de/pdfs/Konzept_Online_Gateway_Suchdienst.pdf | 2026-12-01 | – | Suchdienst concept | `sources/pvog.fitko.de/Konzept_Online_Gateway_Suchdienst.{pdf,txt}` |
| https://pvog.fitko.de/pdfs/Konzept_Online_Gateway_Bereitstelldienst.pdf | 2026-12-01 | – | Bereitstelldienst concept | `sources/pvog.fitko.de/Konzept_Online_Gateway_Bereitstelldienst.{pdf,txt}` |
| https://pvog.fitko.de/pdfs/BeD_Anbindungsanleitung.pdf | 2026-12-01 | – | Bereitstelldienst connection guide | `sources/pvog.fitko.de/BeD_Anbindungsanleitung.{pdf,txt}` |
| https://pvog.fitko.de/pdfs/Validator-Handbuch.pdf | 2026-12-01 | – | Validator manual | `sources/pvog.fitko.de/Validator-Handbuch.{pdf,txt}` |

## 5. Mirrored web pages (one row per page; generated from `tools/fetch_log.tsv` by `tools/make_manifest.py`)

Sitemaps used for the docs.fitko.de mirrors are saved alongside them: `sources/docs.fitko.de_{fit-connect,pvog,kompass}_sitemap.xml`. All pages returned HTTP 200.

### docs.fitko.de (494 pages)

| URL | fetch date | version / stand | covers (page title) | saved as | HTTP |
|---|---|---|---|---|---|
| https://docs.fitko.de/fim/docs/glossar | 2026-12-01 | page updated 4. Mai 2026 | Glossar / FIM | `sources/docs.fitko.de/fim/docs/glossar.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/ | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/index.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/blog | 2026-12-01 | – | Blog / FIT-Connect | `sources/docs.fitko.de/fit-connect/blog.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/contact | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/contact.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/ | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/index.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/Anbindung/Anleitung | 2026-12-01 | – | Schritt-für-Schritt-Anleitung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/Anbindung/Anleitung.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/Anbindung/Aufwaende | 2026-12-01 | – | Aufwandsschätzung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/Anbindung/Aufwaende.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/Anbindung/Einstieg | 2026-12-01 | – | Einstieg in die Anbindung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/Anbindung/Einstieg.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/EPP/ | 2026-12-01 | – | EPP-Anleitung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/EPP/index.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/Marketing/Aktuelles | 2026-12-01 | – | Aktuelles zu FIT-Connect / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/Marketing/Aktuelles.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/Marketing/Durchstarten | 2026-12-01 | – | Durchstarten mit FIT-Connect! / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/Marketing/Durchstarten.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/Marketing/Erklaerung | 2026-12-01 | – | Was ist FIT-Connect? / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/Marketing/Erklaerung.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/Marketing/Szenarien | 2026-12-01 | – | Anbindungsszenarien / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/Marketing/Szenarien.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/Marketing/Vorteile | 2026-12-01 | – | Vorteile von FIT-Connect / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/Marketing/Vorteile.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/Marketing/Zielgruppe | 2026-12-01 | – | Wer kann FIT-Connect nutzen? / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/Marketing/Zielgruppe.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/apis/destination-api | 2026-12-01 | – | Destination API / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/apis/destination-api.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/apis/routing-api | 2026-12-01 | – | Routing API / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/apis/routing-api.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/apis/submission-api | 2026-12-01 | – | Submission API / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/apis/submission-api.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/changelog | 2026-12-01 | – | Changelog / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/changelog.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/contact/ | 2026-12-01 | – | Support / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/contact/index.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/contact/impressum | 2026-12-01 | – | Impressum / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/contact/impressum.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/contact/kontakt | 2026-12-01 | – | Kontakt / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/contact/kontakt.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/contact/newsletter | 2026-12-01 | – | Newsletter / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/contact/newsletter.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/dashboard | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/dashboard.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/deployment | 2026-12-01 | – | Deployment / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/deployment.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/details/ags | 2026-12-01 | – | Amtlicher Gemeindeschlüssel (AGS) / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/details/ags.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/details/ars | 2026-12-01 | – | Amtlicher Regionalschlüssel (ARS) / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/details/ars.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/details/authentication/scopes-sender | 2026-12-01 | – | OAuth-Scopes für Onlinedienste / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/details/authentication/scopes-sender.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/details/authentication/scopes-subscriber | 2026-12-01 | – | OAuth-Scopes für empfangende Systeme / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/details/authentication/scopes-subscriber.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/details/avv | 2026-12-01 | – | Auftragsverarbeitungsvertrag für die Nutzung von FIT-Connect (AVV) / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/details/avv.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/details/avv-ba | 2026-12-01 | – | Auftragsverarbeitungsvertrag für die Nutzung von FIT-Connect / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/details/avv-ba.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/details/callbacks | 2026-12-01 | – | Verwendung von Callbacks / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/details/callbacks.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/details/crypto | 2026-12-01 | – | Vorgaben für kryptographische Verfahren / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/details/crypto.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/details/destination-management | 2026-12-01 | – | Zustellpunktverwaltung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/details/destination-management.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/details/privacy-policy-ssp | 2026-12-01 | – | Datenschutzerklärung FIT-Connect Self-Service-Portal / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/details/privacy-policy-ssp.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/details/schema-reference | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/details/schema-reference.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/details/terms-of-use-prod | 2026-12-01 | – | Nutzungsbedingungen für die Anbindung an FIT-Connect (Produktivumgebung) / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/details/terms-of-use-prod.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/details/terms-of-use-prod-ba | 2026-12-01 | – | Nutzungsbedingungen für die Anbindung an FIT-Connect (Produktivumgebung) / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/details/terms-of-use-prod-ba.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/development/abk_destinationapi | 2026-12-01 | – | Destination API / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/development/abk_destinationapi.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/development/abk_gitl-elster | 2026-12-01 | – | GitLab/ELSTER-Migration / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/development/abk_gitl-elster.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/development/abk_leistungsschluessel | 2026-12-01 | – | Leistungsschlüssel / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/development/abk_leistungsschluessel.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/development/abk_major_release_2026 | 2026-12-01 | – | Major Release 2026 / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/development/abk_major_release_2026.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/development/abk_metadatenschema | 2026-12-01 | – | Metadatenschema / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/development/abk_metadatenschema.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/development/abk_routingdienst | 2026-12-01 | – | Routing API / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/development/abk_routingdienst.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/development/abk_selfserviceapi | 2026-12-01 | – | Self-Service API / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/development/abk_selfserviceapi.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/development/abk_set-schema | 2026-12-01 | – | SET-Schema / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/development/abk_set-schema.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/development/abk_submissionapi | 2026-12-01 | – | Submission API / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/development/abk_submissionapi.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/development/abk_vertragsdokumente | 2026-12-01 | – | Vertragsdokumente / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/development/abk_vertragsdokumente.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/development/discontinuation | 2026-12-01 | – | Überblick / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/development/discontinuation.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/faq | 2026-12-01 | – | FAQ / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/faq.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/account | 2026-12-01 | – | Registrierung und Zugangsdaten / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/account.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/authentication | 2026-12-01 | – | Authentifizierung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/authentication.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/elster-login | 2026-12-01 | – | Login mit Mein Unternehmenskonto / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/elster-login.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/encryption | 2026-12-01 | – | Verschlüsselte Übertragung von Antragsdaten / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/encryption.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/environments | 2026-12-01 | – | Betriebsumgebungen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/environments.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/event-log | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/event-log.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/event-log/events | 2026-12-01 | – | Ereignisse / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/event-log/events.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/event-log/get-events | 2026-12-01 | – | Event Log abrufen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/event-log/get-events.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/event-log/overview | 2026-12-01 | – | Überblick / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/event-log/overview.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/event-log/set-creation | 2026-12-01 | – | Erzeugen eines Security Event Token (SET) / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/event-log/set-creation.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/event-log/set-validation | 2026-12-01 | – | Prüfung eines Security Event Token (SET) / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/event-log/set-validation.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/first-steps | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/first-steps.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/get-started | 2026-12-01 | – | Getting Started / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/get-started.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/limits | 2026-12-01 | – | Limits bei Einreichungen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/limits.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/notifications-and-deletion-deadlines | 2026-12-01 | – | Benachrichtigungen und Löschfristen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/notifications-and-deletion-deadlines.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/receiving/destination | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/receiving/destination.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/receiving/download-submission | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/receiving/download-submission.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/receiving/process-and-acknowledge | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/receiving/process-and-acknowledge.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/receiving/query | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/receiving/query.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/schema-validation | 2026-12-01 | – | Schemavalidierung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/schema-validation.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/sending/attachments | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/sending/attachments.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/sending/query-status | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/sending/query-status.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/submission/data | 2026-12-01 | – | Fachdaten / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/submission/data.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/submission/structure | 2026-12-01 | – | Aufbau einer Einreichung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/submission/structure.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/user-journey | 2026-12-01 | – | Schritt-für-Schritt-Beispiel für eine Einreichung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/user-journey.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/getting-started/user-verwalten | 2026-12-01 | – | Teamfunktionalität / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/getting-started/user-verwalten.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/glossary | 2026-12-01 | – | Glossar / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/glossary.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/intro | 2026-12-01 | – | Einführung in FIT-Connect / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/intro.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/kjc/ | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/kjc/index.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/leitfaeden/integration-guide-sender | 2026-12-01 | – | Leitfaden für Onlinedienste / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/leitfaeden/integration-guide-sender.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/leitfaeden/integration-guide-subscriber | 2026-12-01 | – | Leitfaden für Verwaltungssysteme / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/leitfaeden/integration-guide-subscriber.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/major-release/fit-connect_2 | 2026-12-01 | – | FIT-Connect 2.0 / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/major-release/fit-connect_2.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/major-release/fit-connect_2_0/faq | 2026-12-01 | – | Häufig gestellte Fragen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/major-release/fit-connect_2_0/faq.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/major-release/fit-connect_2_0/migration_guide_2_0 | 2026-12-01 | – | Migration-Guide / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/major-release/fit-connect_2_0/migration_guide_2_0.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/major-release/fit-connect_2_0/ueberblick | 2026-12-01 | – | Überblick / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/major-release/fit-connect_2_0/ueberblick.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/major-release/fit-connect_3 | 2026-12-01 | – | FIT-Connect 3.0 / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/major-release/fit-connect_3.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/major-release/fit-connect_3_0/migration_guide_3_0 | 2026-12-01 | – | Migration-Guide v3 / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/major-release/fit-connect_3_0/migration_guide_3_0.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/major-release/fit-connect_3_0/new_features_3_0 | 2026-12-01 | – | Prozessbasierte Kommunikation / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/major-release/fit-connect_3_0/new_features_3_0.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/major-release/fit-connect_3_0/ueberblick_3_0 | 2026-12-01 | – | Rahmenbedingungen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/major-release/fit-connect_3_0/ueberblick_3_0.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/major-release/fit-connect_3_0/was_ist_neu_3_0 | 2026-12-01 | – | Was ist neu / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/major-release/fit-connect_3_0/was_ist_neu_3_0.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/major-release/loesch_allgemeine_informationen | 2026-12-01 | – | Allgemeines / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/major-release/loesch_allgemeine_informationen.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/major-release/loesch_major_releases_faq | 2026-12-01 | – | Häufig gestellte Fragen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/major-release/loesch_major_releases_faq.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/major-release/major_releases | 2026-12-01 | – | Info zu Major Releases / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/major-release/major_releases.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/mediathek/documents | 2026-12-01 | – | Dokumente / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/mediathek/documents.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/mediathek/pressesammlung | 2026-12-01 | – | Pressestimmen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/mediathek/pressesammlung.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/mediathek/videos_fuer_entscheider | 2026-12-01 | – | Videos für Entscheider:innen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/mediathek/videos_fuer_entscheider.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/mediathek/videos_fuer_entwickler | 2026-12-01 | – | Videos für Entwickler:innen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/mediathek/videos_fuer_entwickler.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/mediathek/videos_fuer_verantwortliche | 2026-12-01 | – | Videos für Projektverantwortliche / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/mediathek/videos_fuer_verantwortliche.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/metadata/absenderinformationen | 2026-12-01 | – | Absenderinformationen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/metadata/absenderinformationen.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/metadata/additionalReferenceInfo | 2026-12-01 | – | Weitere Angaben / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/metadata/additionalReferenceInfo.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/metadata/authenticationInformation | 2026-12-01 | – | Authentifizierung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/metadata/authenticationInformation.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/metadata/beispiel-metadata | 2026-12-01 | – | Beispiel für die Metadaten / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/metadata/beispiel-metadata.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/metadata/contentStructure | 2026-12-01 | – | Inhaltsstruktur / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/metadata/contentStructure.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/metadata/overview | 2026-12-01 | – | Überblick / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/metadata/overview.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/metadata/paymentInformation | 2026-12-01 | – | Bezahlinformationen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/metadata/paymentInformation.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/metadata/replyChannel | 2026-12-01 | – | Rückkanal / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/metadata/replyChannel.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/Anbindungskatalog | 2026-12-01 | – | Anbindungskatalog / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/Anbindungskatalog.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/bidiko-entscheider | 2026-12-01 | – | Dialog während der Antragsbearbeitung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/bidiko-entscheider.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/bidiko-verantwortliche | 2026-12-01 | – | Bidirektionale Kommunikation / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/bidiko-verantwortliche.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/buergerpostfach-entscheider | 2026-12-01 | – | Zentrales Bürgerpostfach (ZBP) / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/buergerpostfach-entscheider.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/certificates | 2026-12-01 | – | Zertifikate beantragen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/certificates.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/certificates/jwks-erzeugen | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/certificates/jwks-erzeugen.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/jwks-erzeugen | 2026-12-01 | – | Zertifikate umwandeln in JWKs / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/jwks-erzeugen.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/leitfaden-fachverfahren-ueberblick | 2026-12-01 | – | Überblick / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/leitfaden-fachverfahren-ueberblick.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/leitfaden-onlinedienst-ueberblick | 2026-12-01 | – | Überblick / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/leitfaden-onlinedienst-ueberblick.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/leitfaden-unternehmen-ueberblick | 2026-12-01 | – | Überblick / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/leitfaden-unternehmen-ueberblick.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/routing | 2026-12-01 | – | Antragsrouting konfigurieren / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/routing.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/sender | 2026-12-01 | – | Onlinedienste anbinden / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/sender.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/subscriber | 2026-12-01 | – | Verwaltungssystem anbinden / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/subscriber.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/success-stories | 2026-12-01 | – | Referenzen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/success-stories.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/video-entscheider | 2026-12-01 | – | Onlinezugang mit FIT-Connect? / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/video-entscheider.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/videos | 2026-12-01 | – | videos / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/videos.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/zertifikate_basics | 2026-12-01 | – | Zertifikate im Überblick / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/organisation-tasks/zertifikate_basics.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/receiving/certificate | 2026-12-01 | – | Zertifikate / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/receiving/certificate.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/receiving/decrypt | 2026-12-01 | – | Entschlüsseln / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/receiving/decrypt.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/receiving/destination | 2026-12-01 | – | Zustellpunkte erstellen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/receiving/destination.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/receiving/destination-change | 2026-12-01 | – | Ändern / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/receiving/destination-change.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/receiving/destination-delete | 2026-12-01 | – | Löschen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/receiving/destination-delete.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/receiving/destination-management | 2026-12-01 | – | Zustellpunkte per API verwalten / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/receiving/destination-management.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/receiving/destination-status | 2026-12-01 | – | Statusmodell / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/receiving/destination-status.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/receiving/download-submission | 2026-12-01 | – | Einreichung herunterladen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/receiving/download-submission.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/receiving/notification | 2026-12-01 | – | Vorhandensein neuer Einreichungen prüfen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/receiving/notification.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/receiving/overview | 2026-12-01 | – | Überblick / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/receiving/overview.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/receiving/process-and-acknowledge | 2026-12-01 | – | Empfangsbestätigung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/receiving/process-and-acknowledge.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/receiving/verification | 2026-12-01 | – | Einreichung überprüfen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/receiving/verification.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/reply-channels/einstellungen-empfaenger | 2026-12-01 | – | Einstellungen beim Verwaltungssystem / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/reply-channels/einstellungen-empfaenger.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/reply-channels/einstellungen-sender | 2026-12-01 | – | Einstellungen beim Onlinedienst / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/reply-channels/einstellungen-sender.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/reply-channels/overview | 2026-12-01 | – | Übersicht / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/reply-channels/overview.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/reply-channels/reply-events | 2026-12-01 | – | Events bei bidirektionaler Kommunikation / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/reply-channels/reply-events.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/responsibilities/get-destination | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/responsibilities/get-destination.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/responsibilities/routing | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/responsibilities/routing.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/roadmap | 2026-12-01 | – | Roadmap / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/roadmap.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/java-sdk/changelog | 2026-12-01 | – | changelog / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/java-sdk/changelog.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/java-sdk/java-cli | 2026-12-01 | – | Tool für die Kommandozeile / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/java-sdk/java-cli.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/java-sdk/overview | 2026-12-01 | – | SDK-Setup / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/java-sdk/overview.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/java-sdk/receiver | 2026-12-01 | – | Submissions empfangen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/java-sdk/receiver.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/java-sdk/sender | 2026-12-01 | – | Submissions senden / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/java-sdk/sender.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/java-sdk/videos-receiver | 2026-12-01 | – | Tutorial / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/java-sdk/videos-receiver.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/java-sdk/videos-sender | 2026-12-01 | – | Tutorial / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/java-sdk/videos-sender.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/javascript-sdk/changelog | 2026-12-01 | – | Changelog / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/javascript-sdk/changelog.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/javascript-sdk/overview | 2026-12-01 | – | JavaScript-SDK / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/javascript-sdk/overview.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/konzepte/pruefbericht | 2026-12-01 | – | Der Prüfbericht / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/konzepte/pruefbericht.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/konzepte/rollenmodell | 2026-12-01 | – | Rollenmodell und vier Regeln / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/konzepte/rollenmodell.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/konzepte/schluessel-und-rollover | 2026-12-01 | – | Schlüssel und Rollover / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/konzepte/schluessel-und-rollover.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/konzepte/vorgaenge-und-eventlog | 2026-12-01 | – | Vorgänge und Ereignisprotokoll / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/konzepte/vorgaenge-und-eventlog.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/konzepte/weg-eines-antrags | 2026-12-01 | – | Der Weg eines Antrags / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/konzepte/weg-eines-antrags.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/lernen/beispielprojekte-und-videos | 2026-12-01 | – | Beispielprojekte & Videos / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/lernen/beispielprojekte-und-videos.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/lernen/erste-submission | 2026-12-01 | – | Tutorial: Erste Submission in 15 Minuten / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/lernen/erste-submission.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/lernen/submission-empfangen | 2026-12-01 | – | Tutorial: Einreichung empfangen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/lernen/submission-empfangen.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/lernen/test-schluessel-erzeugen | 2026-12-01 | – | Tutorial: Test-Schlüssel erzeugen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/lernen/test-schluessel-erzeugen.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/changelog | 2026-12-01 | – | changelog / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/changelog.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/configuration | 2026-12-01 | – | Konfiguration / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/configuration.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/changelog | 2026-12-01 | – | changelog / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/changelog.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/destination | 2026-12-01 | – | Verwaltung von Destinations / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/destination.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/graph | 2026-12-01 | – | graph / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/graph.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/overview | 2026-12-01 | – | SDK-Setup / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/overview.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/receiver | 2026-12-01 | – | .NET-SDK in Empfänger / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/receiver.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/sender | 2026-12-01 | – | sender / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/sender.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/sender-with-mermaid | 2026-12-01 | – | sender-with-mermaid / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/sender-with-mermaid.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/videos-receiver | 2026-12-01 | – | Tutorial / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/videos-receiver.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/videos-sender | 2026-12-01 | – | Tutorial / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/legacy/videos-sender.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/manage-destinations | 2026-12-01 | – | Verwaltung von Destinations / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/manage-destinations.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/overview | 2026-12-01 | – | Übersicht / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/overview.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/receive-submission | 2026-12-01 | – | Einreichungen empfangen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/receive-submission.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/send-submission | 2026-12-01 | – | Einreichungen versenden / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/net-sdk/send-submission.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/overview | 2026-12-01 | – | SDKs für FIT-Connect / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/overview.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/referenz/changelog | 2026-12-01 | – | Changelog & Migration / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/referenz/changelog.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/referenz/dotnet-spickzettel | 2026-12-01 | – | Spickzettel (.NET) / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/referenz/dotnet-spickzettel.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/referenz/exceptions | 2026-12-01 | – | Exceptions / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/referenz/exceptions.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/referenz/java-spickzettel | 2026-12-01 | – | Spickzettel (Java) / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/referenz/java-spickzettel.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/referenz/kommandozeile | 2026-12-01 | – | Kommandozeile & Beispielprojekte / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/referenz/kommandozeile.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/referenz/konfiguration | 2026-12-01 | – | Konfiguration / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/referenz/konfiguration.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/referenz/macos-openssl | 2026-12-01 | – | macOS-Hinweise / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/referenz/macos-openssl.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/rezepte/antraege-empfangen | 2026-12-01 | – | Anträge abholen und prüfen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/rezepte/antraege-empfangen.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/rezepte/antrag-senden | 2026-12-01 | – | Antrag senden / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/rezepte/antrag-senden.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/rezepte/antworten | 2026-12-01 | – | Antworten senden und lesen (BiDiKo) / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/rezepte/antworten.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/rezepte/callbacks | 2026-12-01 | – | Callbacks prüfen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/rezepte/callbacks.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/rezepte/custom-schemata | 2026-12-01 | – | Custom Schemata für Fachdatenvalidierung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/rezepte/custom-schemata.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/rezepte/einrichten | 2026-12-01 | – | Einrichten / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/rezepte/einrichten.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/rezepte/empfaenger-finden | 2026-12-01 | – | Empfänger finden / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/rezepte/empfaenger-finden.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/rezepte/grosse-anhaenge | 2026-12-01 | – | Große Anhänge senden und empfangen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/rezepte/grosse-anhaenge.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/rezepte/status | 2026-12-01 | – | Status verfolgen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/rezepte/status.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/rezepte/virenscanner | 2026-12-01 | – | Virenscanner anbinden / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/rezepte/virenscanner.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/rezepte/zbp | 2026-12-01 | – | Zentrales Bürgerpostfach (ZBP) / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/rezepte/zbp.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sdks/rezepte/zustellpunkte-verwalten | 2026-12-01 | – | Zustellpunkte verwalten / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sdks/rezepte/zustellpunkte-verwalten.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sending/accept-reject | 2026-12-01 | – | Empfangsbestätigung oder Zurückweisung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sending/accept-reject.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sending/attachments | 2026-12-01 | – | Anlagen hochladen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sending/attachments.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sending/encrypt | 2026-12-01 | – | Verschlüsseln / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sending/encrypt.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sending/get-destination | 2026-12-01 | – | Zustellpunkt ermitteln / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sending/get-destination.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sending/metadata | 2026-12-01 | – | Metadatensatz erstellen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sending/metadata.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sending/overview | 2026-12-01 | – | Überblick / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sending/overview.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sending/query-status | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sending/query-status.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sending/start-submission | 2026-12-01 | – | Einreichung anlegen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sending/start-submission.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/sending/submit | 2026-12-01 | – | Einreichung versenden / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/sending/submit.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/set-schema/overview | 2026-12-01 | – | Security Event Token (SET) - Schema / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/set-schema/overview.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/ssp/benutzermanagement | 2026-12-01 | – | Benutzer / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/ssp/benutzermanagement.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/ssp/berechtigungsmanagement | 2026-12-01 | – | Berechtigungen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/ssp/berechtigungsmanagement.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/ssp/ssp_einfuehrung | 2026-12-01 | – | Einführung / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/ssp/ssp_einfuehrung.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/ssp/ssp_verweis | 2026-12-01 | – | Informationen zu Zustellpunkten / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/ssp/ssp_verweis.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/ssp/ssp_zugang | 2026-12-01 | – | Zugänge zum Self-Service-Portal / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/ssp/ssp_zugang.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/ssp/vertragsmanagement | 2026-12-01 | – | Verträge / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/ssp/vertragsmanagement.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/ssp/zustellpunkte_verwalten | 2026-12-01 | – | Zustellpunkte verwalten / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/ssp/zustellpunkte_verwalten.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/startseite | 2026-12-01 | – | FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/startseite.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/status-and-error-codes | 2026-12-01 | – | Fehlerverhalten und Statuscodes / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/status-and-error-codes.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/use_cases/receiver | 2026-12-01 | – | Anträge empfangen / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/use_cases/receiver.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/use_cases/sender | 2026-12-01 | – | Anträge senden / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/use_cases/sender.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/docs/zbp/ | 2026-12-01 | – | FIT-Connect und das Zentrale Bürgerpostfach (ZBP) / FIT-Connect | `sources/docs.fitko.de/fit-connect/docs/zbp/index.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/termine/ | 2026-12-01 | – | Termine für Kunden / FIT-Connect | `sources/docs.fitko.de/fit-connect/termine/index.{html,md}` | 200 |
| https://docs.fitko.de/fit-connect/termine/messen | 2026-12-01 | – | Messen und Kongresse / FIT-Connect | `sources/docs.fitko.de/fit-connect/termine/messen.{html,md}` | 200 |
| https://docs.fitko.de/kompass/ | 2026-12-01 | – | Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/index.{html,md}` | 200 |
| https://docs.fitko.de/kompass/blog | 2026-12-01 | – | Blog / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/blog.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/Anhang/Abbildungsverzeichnis | 2026-12-01 | page updated 29. Feb. 2024 | Abbildungsverzeichnis / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/Anhang/Abbildungsverzeichnis.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/Redaktionsprozess | 2026-12-01 | page updated 29. Feb. 2024 | Guideline für kollaboratives Arbeiten / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/Redaktionsprozess.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/bewertung/kommunale-sicht | 2026-12-01 | page updated 29. Feb. 2024 | Potenzial und Problematik aus kommunaler Sicht / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/bewertung/kommunale-sicht.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/bewertung/sicherheitsaspekte | 2026-12-01 | page updated 18. Apr. 2024 | Sicherheitseigenschaften ggü. Anforderungen aus Gesetzen / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/bewertung/sicherheitsaspekte.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/bewertung/vollziehen-der-verwaltung | 2026-12-01 | page updated 18. Apr. 2024 | Erstellung von Leistungen in der Verwaltung / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/bewertung/vollziehen-der-verwaltung.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/bewertung--diskussion | 2026-12-01 | – | Bewertung / Diskussion / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/bewertung--diskussion.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/daten%C3%BCbermittlung | 2026-12-01 | – | Datenübermittlung / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/daten_C3_BCbermittlung.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/datenstandards | 2026-12-01 | – | Datenstandards / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/datenstandards.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/einleitung | 2026-12-01 | – | Einleitung / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/einleitung.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/einleitung-1 | 2026-12-01 | – | Einleitung / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/einleitung-1.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/grundlagen-und-rahmen-f%C3%BCr-ende-zu-ende-digitalisierung | 2026-12-01 | – | Grundlagen und Rahmen für Ende zu Ende Digitalisierung / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/grundlagen-und-rahmen-f_C3_BCr-ende-zu-ende-digitalisierung.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/ideen-und-gedankenans%C3%A4tze-aus-der-verwaltung-von-morgen | 2026-12-01 | – | Ideen und Gedankenansätze aus der Verwaltung von morgen / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/ideen-und-gedankenans_C3_A4tze-aus-der-verwaltung-von-morgen.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/identit%C3%A4t | 2026-12-01 | – | Identität / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/identit_C3_A4t.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/it-landschaft-der-%C3%B6ffentlichen-verwaltung-in-deutschland | 2026-12-01 | – | IT-Landschaft der öffentlichen Verwaltung in Deutschland / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/it-landschaft-der-_C3_B6ffentlichen-verwaltung-in-deutschland.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/kommunikation | 2026-12-01 | – | Kommunikation / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/kommunikation.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/schicht-portale-und-plattformen | 2026-12-01 | – | Schicht: Portale und Plattformen / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/schicht-portale-und-plattformen.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/schicht-querschnittskomponenten | 2026-12-01 | – | Schicht: Querschnittskomponenten / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/schicht-querschnittskomponenten.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/sicherheit | 2026-12-01 | – | Sicherheit / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/sicherheit.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/category/transportsysteme | 2026-12-01 | – | Transportsysteme / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/category/transportsysteme.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/einleitung/informationsbebauung | 2026-12-01 | page updated 29. Feb. 2024 | Föderale Informationsbebauung / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/einleitung/informationsbebauung.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/einleitung/kompass | 2026-12-01 | page updated 29. Feb. 2024 | Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/einleitung/kompass.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/einleitung/oeffentliche-verwaltung | 2026-12-01 | page updated 29. Feb. 2024 | Die öffentliche Verwaltung als unbekanntes Wesen / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/einleitung/oeffentliche-verwaltung.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/grundlagen-und-rahmen/akteure | 2026-12-01 | page updated 18. Apr. 2024 | Akteure / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/grundlagen-und-rahmen/akteure.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/grundlagen-und-rahmen/e-government | 2026-12-01 | page updated 29. Feb. 2024 | eGovernment Gesetz / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/grundlagen-und-rahmen/e-government.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/grundlagen-und-rahmen/fim | 2026-12-01 | page updated 18. Apr. 2024 | Föderales Informationsmanagement (FIM) / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/grundlagen-und-rahmen/fim.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/grundlagen-und-rahmen/oots | 2026-12-01 | page updated 18. Apr. 2024 | Once-Only Technical System / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/grundlagen-und-rahmen/oots.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/grundlagen-und-rahmen/ozg | 2026-12-01 | page updated 29. Feb. 2024 | Onlinezugangsgesetz (OZG) / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/grundlagen-und-rahmen/ozg.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/grundlagen-und-rahmen/sdg | 2026-12-01 | page updated 29. Feb. 2024 | SDG-VO / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/grundlagen-und-rahmen/sdg.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/grundlagen-und-rahmen/sicherheit/datenschutz | 2026-12-01 | page updated 29. Feb. 2024 | Datenschutz / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/grundlagen-und-rahmen/sicherheit/datenschutz.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/grundlagen-und-rahmen/sicherheit/gesetze | 2026-12-01 | page updated 29. Feb. 2024 | Anforderungen aus den Gesetzen / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/grundlagen-und-rahmen/sicherheit/gesetze.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/grundlagen-und-rahmen/sicherheit/rahmenwerk | 2026-12-01 | page updated 29. Feb. 2024 | Rahmenwerk zur Bewertung der (Basis-)Dienste und Produkte / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/grundlagen-und-rahmen/sicherheit/rahmenwerk.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/grundlagen-und-rahmen/sicherheit/softwaretechnik | 2026-12-01 | page updated 29. Feb. 2024 | Softwaretechnik-Aspekte / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/grundlagen-und-rahmen/sicherheit/softwaretechnik.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/datenstandards/fim-standards | 2026-12-01 | page updated 18. Apr. 2024 | FIM-Standards / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/datenstandards/fim-standards.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/datenstandards/json | 2026-12-01 | page updated 29. Feb. 2024 | JSON / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/datenstandards/json.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/datenstandards/xfall | 2026-12-01 | page updated 29. Feb. 2024 | XFall / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/datenstandards/xfall.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/datenstandards/xoev | 2026-12-01 | page updated 29. Feb. 2024 | XÖV / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/datenstandards/xoev.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/transportsysteme/dvdv | 2026-12-01 | page updated 29. Feb. 2024 | Deutsches Verwaltungsdiensteverzeichnis (DVDV) / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/transportsysteme/dvdv.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/transportsysteme/edelivery | 2026-12-01 | page updated 29. Feb. 2024 | eDelivery / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/transportsysteme/edelivery.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/transportsysteme/fitconnect | 2026-12-01 | page updated 18. Apr. 2024 | FIT-Connect / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/transportsysteme/fitconnect.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/transportsysteme/osci-xta | 2026-12-01 | page updated 18. Apr. 2024 | OSCI-XTA / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/datenuebermittlung/transportsysteme/osci-xta.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/eid | 2026-12-01 | page updated 29. Feb. 2024 | eID / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/eid.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/eidas | 2026-12-01 | page updated 29. Feb. 2024 | eIDAS Nodes / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/eidas.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/elster | 2026-12-01 | page updated 29. Feb. 2024 | ELSTER / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/elster.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/ida | 2026-12-01 | page updated 29. Feb. 2024 | Identitätsdatenabruf (IDA) / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/ida.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/nutzerkonto-bund | 2026-12-01 | page updated 29. Feb. 2024 | Nutzerkonto Bund / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/nutzerkonto-bund.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/osip | 2026-12-01 | page updated 18. Apr. 2024 | OSiP (Online-Sicherheitsüberprüfung) / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/osip.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/unternehmenskonto | 2026-12-01 | page updated 29. Feb. 2024 | Unternehmenskonto / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/identitaet/unternehmenskonto.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/integration | 2026-12-01 | page updated 18. Apr. 2024 | Integration, Entwicklung und Mitnutzung / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/integration.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/kommunikation/chat | 2026-12-01 | page updated 29. Feb. 2024 | Chat / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/kommunikation/chat.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/kommunikation/datenschutzcockpit | 2026-12-01 | page updated 29. Feb. 2024 | Datenschutzcockpit / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/kommunikation/datenschutzcockpit.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/kommunikation/de-mail | 2026-12-01 | page updated 29. Feb. 2024 | De-Mail / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/kommunikation/de-mail.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/kommunikation/postfach | 2026-12-01 | page updated 29. Feb. 2024 | Nutzerpostfach / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/kommunikation/postfach.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/kommunikation/siegel-und-signatur | 2026-12-01 | page updated 29. Feb. 2024 | Siegel- und Signaturdienst / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/kommunikation/siegel-und-signatur.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/kommunikation/statusmonitor | 2026-12-01 | page updated 18. Apr. 2024 | Statusmonitor / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/kommunikation/statusmonitor.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/nutzeranalyse | 2026-12-01 | page updated 29. Feb. 2024 | Nutzeranalyse / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/nutzeranalyse.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/basisdienste/zahlungsabwicklung | 2026-12-01 | page updated 29. Feb. 2024 | Zahlungsabwicklung und ePayment / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/basisdienste/zahlungsabwicklung.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/datenhaltung | 2026-12-01 | page updated 18. Apr. 2024 | Schicht: Datenhaltung / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/datenhaltung.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/einleitung/allgemeines | 2026-12-01 | page updated 29. Feb. 2024 | Allgemeines / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/einleitung/allgemeines.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/einleitung/digitaler-amtsbesuch | 2026-12-01 | page updated 29. Feb. 2024 | Digitaler Amtsbesuch mit Basisdiensten / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/einleitung/digitaler-amtsbesuch.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/einleitung/ozg-antragsverfahren | 2026-12-01 | page updated 18. Apr. 2024 | Komponenten und Interaktionen des OZG-Antragsverfahrens / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/einleitung/ozg-antragsverfahren.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/fachapplikationen | 2026-12-01 | page updated 18. Apr. 2024 | Schicht: Fachapplikationen / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/fachapplikationen.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/portale/allgemeines | 2026-12-01 | page updated 18. Apr. 2024 | Allgemeines / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/portale/allgemeines.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/portale/bund-und-laender | 2026-12-01 | page updated 18. Apr. 2024 | Bundesportal und Länderportale / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/portale/bund-und-laender.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/it-landschaft/portale/pvog | 2026-12-01 | page updated 18. Apr. 2024 | Portalverbund Online-Gateway / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/it-landschaft/portale/pvog.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/verwaltung-von-morgen/antragslose-verfahren | 2026-12-01 | page updated 29. Feb. 2024 | Antragslose Verfahren nach §35a LAO, Verfahrensordnung / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/verwaltung-von-morgen/antragslose-verfahren.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/verwaltung-von-morgen/opendata | 2026-12-01 | page updated 29. Feb. 2024 | Offene Daten in der Verwaltung: Transparenz, Teilhabe und Potenziale / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/verwaltung-von-morgen/opendata.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/verwaltung-von-morgen/taxonomie | 2026-12-01 | page updated 18. Apr. 2024 | Spürbarkeit der Verwaltungsinteraktion - Leitbilder des Verwaltungszugangs (Heuristische Taxonomie der Spürbarkeit der Verwaltung) / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/verwaltung-von-morgen/taxonomie.{html,md}` | 200 |
| https://docs.fitko.de/kompass/docs/verwaltung-von-morgen/verwaltungszugang | 2026-12-01 | page updated 29. Feb. 2024 | Verwaltungszugang / Kompass der föderalen IT-Architektur | `sources/docs.fitko.de/kompass/docs/verwaltung-von-morgen/verwaltungszugang.{html,md}` | 200 |
| https://docs.fitko.de/pvog/ | 2026-12-01 | – | PVOG-Dokumentation | `sources/docs.fitko.de/pvog/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/ | 2026-12-01 | – | Willkommen in der PVOG-Dokumentation / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/anbindung_bed/ | 2026-12-01 | – | Beschreibung und Anleitung zum Abrufen von Fachinformationen aus dem Portalverbund Online-Gateway / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/anbindung_bed/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/anbindung_bed/historie/ | 2026-12-01 | – | Änderungshistorie der Anbindungsanleitung des Bereitstelldiensts / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/anbindung_bed/historie/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/anbindung_bed/schnittstelle/ | 2026-12-01 | – | Beschreibung der Schnittstelle / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/anbindung_bed/schnittstelle/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/anbindung_bed/schnittstelle/anbindung_bed_authentifizierung_autorisierung/ | 2026-12-01 | – | Authentifizierung und Autorisierung / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/anbindung_bed/schnittstelle/anbindung_bed_authentifizierung_autorisierung/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/anbindung_bed/schnittstelle/anbindung_bed_funktionalitaet/ | 2026-12-01 | – | Funktionalität / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/anbindung_bed/schnittstelle/anbindung_bed_funktionalitaet/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/anbindung_bed/schnittstelle/anbindung_bed_versionierung/ | 2026-12-01 | – | Versionierung / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/anbindung_bed/schnittstelle/anbindung_bed_versionierung/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/ | 2026-12-01 | – | Einleitung zum Konzept-Gateway Bereitstelldienst / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/ | 2026-12-01 | – | Fachliche Architektur / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/anwendungsfaelle/ | 2026-12-01 | – | Anwendungsfälle / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/anwendungsfaelle/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/anwendungsfaelle/bereitstelldienst_administrieren/ | 2026-12-01 | – | Bereitstelldienst administrieren / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/anwendungsfaelle/bereitstelldienst_administrieren/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/anwendungsfaelle/bereitstelldienst_aenderungen_leistungsdaten_empfangen/ | 2026-12-01 | – | Änderungen von Leistungsdaten empfangen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/anwendungsfaelle/bereitstelldienst_aenderungen_leistungsdaten_empfangen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/anwendungsfaelle/bereitstelldienst_informationen_validieren_credentials/ | 2026-12-01 | – | Informationen zum Validieren von Credentials abrufen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/anwendungsfaelle/bereitstelldienst_informationen_validieren_credentials/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/anwendungsfaelle/bereitstelldienst_leistungsdaten_extern_bereitstellen/ | 2026-12-01 | – | Leistungsdaten für externe Anwendungen bereitstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/anwendungsfaelle/bereitstelldienst_leistungsdaten_extern_bereitstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/bereitstelldienst_akteure/ | 2026-12-01 | – | Akteure / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/bereitstelldienst_akteure/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/bereitstelldienst_datenfluesse/ | 2026-12-01 | – | Datenflüsse / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/bereitstelldienst_datenfluesse/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/bereitstelldienst_fachliches_design/ | 2026-12-01 | – | Fachliches Design / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/bereitstelldienst_fachliches_design/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/bereitstelldienst_informationsobjekte/ | 2026-12-01 | – | Informationsobjekte / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/fachliche_architektur/bereitstelldienst_informationsobjekte/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/historie/ | 2026-12-01 | – | Änderungshistorie des Bereitstelldienst Konzepts / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/historie/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/ | 2026-12-01 | – | Technisches Design / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/bereitstelldienst_datenfluesse/ | 2026-12-01 | – | Datenflüsse / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/bereitstelldienst_datenfluesse/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/bereitstelldienst_infrastruktur/ | 2026-12-01 | – | Infrastruktur / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/bereitstelldienst_infrastruktur/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/bereitstelldienst_komponenten/ | 2026-12-01 | – | Komponenten / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/bereitstelldienst_komponenten/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/bereitstelldienst_laufzeitumgebung/ | 2026-12-01 | – | Laufzeitumgebung / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/bereitstelldienst_laufzeitumgebung/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/ | 2026-12-01 | – | Schnittstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/bereitstelldienst_bereitgestellte_schnittstellen/ | 2026-12-01 | – | Bereitgestellte Schnittstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/bereitstelldienst_bereitgestellte_schnittstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/bereitstelldienst_interne_schnittstellen/ | 2026-12-01 | – | Interne Schnittstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/bereitstelldienst_interne_schnittstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/bereitstelldienst_konsumierte_schnittstellen/ | 2026-12-01 | – | Konsumierte Schnittstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/bereitstelldienst_konsumierte_schnittstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/if_008/ | 2026-12-01 | – | IF_008 – Leistungen abrufen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/if_008/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/if_011/ | 2026-12-01 | – | IF_011 – Bereitstelldienst administrieren / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/if_011/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/if_012/ | 2026-12-01 | – | IF_012 – Daten verwalten / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/if_012/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/if_036/ | 2026-12-01 | – | IF_036 – Access Token verwalten / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/if_036/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/if_041/ | 2026-12-01 | – | IF_041 – Leistungen erfassen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/technisches_design/schnittstellen/if_041/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/uebersicht_portalverbund/ | 2026-12-01 | – | Übersicht Portalverbund / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/uebersicht_portalverbund/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/uebersicht_portalverbund/bereitstelldienst_anforderungen/ | 2026-12-01 | – | Anforderungen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/uebersicht_portalverbund/bereitstelldienst_anforderungen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/uebersicht_portalverbund/bereitstelldienst_architektur_portalverbund/ | 2026-12-01 | – | Architektur Portalverbund / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/uebersicht_portalverbund/bereitstelldienst_architektur_portalverbund/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/uebersicht_portalverbund/bereitstelldienst_relevante_prozesse/ | 2026-12-01 | – | Relevante Prozesse / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/uebersicht_portalverbund/bereitstelldienst_relevante_prozesse/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/bereitstelldienst/weiterentwicklung/ | 2026-12-01 | – | Weiterentwicklung / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/bereitstelldienst/weiterentwicklung/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/glossary/ | 2026-12-01 | – | Glossar / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/glossary/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/ | 2026-12-01 | – | Einleitung zum Konzept Online-Gateway Sammlerdienst / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/ | 2026-12-01 | – | Fachliche Architektur / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/anwendungsfaelle/ | 2026-12-01 | – | Anwendungsfälle / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/anwendungsfaelle/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/anwendungsfaelle/sammlerdienst_administrieren/ | 2026-12-01 | – | Sammlerdienst administrieren / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/anwendungsfaelle/sammlerdienst_administrieren/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/anwendungsfaelle/sammlerdienst_leistungsdaten_abrufen_bereitstellen/ | 2026-12-01 | – | Leistungsdaten abrufen und für die weitere Verarbeitung bereitstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/anwendungsfaelle/sammlerdienst_leistungsdaten_abrufen_bereitstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/anwendungsfaelle/sammlerdienst_leistungsdaten_push-nachrichten_empfangen_bereitstellen/ | 2026-12-01 | – | Leistungsdaten über Push-Nachrichten empfangen und für die weitere Verarbeitung bereitstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/anwendungsfaelle/sammlerdienst_leistungsdaten_push-nachrichten_empfangen_bereitstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/sammlerdienst_akteure/ | 2026-12-01 | – | Akteure / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/sammlerdienst_akteure/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/sammlerdienst_datenfluesse/ | 2026-12-01 | – | Datenflüsse / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/sammlerdienst_datenfluesse/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/sammlerdienst_fachliches_design/ | 2026-12-01 | – | Fachliches Design / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/sammlerdienst_fachliches_design/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/sammlerdienst_informationsobjekte/ | 2026-12-01 | – | Informationsobjekte / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/fachliche_architektur/sammlerdienst_informationsobjekte/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/historie/ | 2026-12-01 | – | Änderungshistorie des Sammlerdienst Konzepts / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/historie/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/kontext_sammlerdienst/ | 2026-12-01 | – | Kontext Sammlerdienst / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/kontext_sammlerdienst/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/kontext_sammlerdienst/sammlerdienst_anforderungen/ | 2026-12-01 | – | Anforderungen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/kontext_sammlerdienst/sammlerdienst_anforderungen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/kontext_sammlerdienst/sammlerdienst_architektur_portalverbund/ | 2026-12-01 | – | Architektur Portalverbund / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/kontext_sammlerdienst/sammlerdienst_architektur_portalverbund/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/kontext_sammlerdienst/sammlerdienst_relevante_prozesse/ | 2026-12-01 | – | Relevante Prozesse / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/kontext_sammlerdienst/sammlerdienst_relevante_prozesse/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/ | 2026-12-01 | – | Technisches Design / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/sammlerdienst_datenfluesse/ | 2026-12-01 | – | Datenflüsse / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/sammlerdienst_datenfluesse/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/sammlerdienst_infrastruktur/ | 2026-12-01 | – | Infrastruktur / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/sammlerdienst_infrastruktur/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/sammlerdienst_komponenten/ | 2026-12-01 | – | Komponenten / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/sammlerdienst_komponenten/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/sammlerdienst_laufzeitumgebung/ | 2026-12-01 | – | Laufzeitumgebung / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/sammlerdienst_laufzeitumgebung/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/ | 2026-12-01 | – | Schnittstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_001/ | 2026-12-01 | – | IF_001 – Beschreibung von Verwaltungsleistungen lesen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_001/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_002/ | 2026-12-01 | – | IF_002 – Sammlerdienst administrieren / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_002/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_017/ | 2026-12-01 | – | IF_017 – Daten verwalten / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_017/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_037/ | 2026-12-01 | – | IF_037 – Access Token verwalten / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_037/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_039/ | 2026-12-01 | – | IF_039 – Auf Viren prüfen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_039/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_041/ | 2026-12-01 | – | IF_041 – Leistungsdaten erfassen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_041/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_045/ | 2026-12-01 | – | IF_045 – Leistungsdaten erfassen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_045/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_046/ | 2026-12-01 | – | IF_046 – Leistungsdaten empfangen und für die weitere Verarbeitung bereitstellen (Push-Schnittstelle) / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/if_046/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_bereitgestellte_schnittstellen/ | 2026-12-01 | – | Bereitgestellte Schnittstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_bereitgestellte_schnittstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_formular/ | 2026-12-01 | – | Formular / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_formular/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_interne_schnittstellen/ | 2026-12-01 | – | Interne Schnittstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_interne_schnittstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_konsumierte_schnittstellen/ | 2026-12-01 | – | Konsumierte Schnittstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_konsumierte_schnittstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_online-dienst/ | 2026-12-01 | – | Online-Dienst / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_online-dienst/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_organisationseinheit/ | 2026-12-01 | – | Organisationseinheit / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_organisationseinheit/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_pflichtangaben_empfehlungen/ | 2026-12-01 | – | Pflichtangaben und Empfehlungen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_pflichtangaben_empfehlungen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_umgang_fehlerhafte_datenlieferungen/ | 2026-12-01 | – | Umgang mit fehlerhaften Datenlieferungen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_umgang_fehlerhafte_datenlieferungen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_verschluesselung_nachrichten/ | 2026-12-01 | – | Verschlüsselung der Nachrichten / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/sammlerdienst/technisches_design/schnittstellen/sammlerdienst_verschluesselung_nachrichten/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/ | 2026-12-01 | – | Einleitung zum Konzept Online-Gateway Suchdienst / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/ | 2026-12-01 | – | Fachliche Architektur / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/ | 2026-12-01 | – | Anwendungsfälle / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_administrieren/ | 2026-12-01 | – | Suchdienst administrieren / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_administrieren/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_ausgabesprache_aendern/ | 2026-12-01 | – | Ausgabesprache ändern / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_ausgabesprache_aendern/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_codeliste_herunterladen/ | 2026-12-01 | – | Codeliste herunterladen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_codeliste_herunterladen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_geokodierungsinformationen_herunterladen/ | 2026-12-01 | – | Geokodierungsinformationen herunterladen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_geokodierungsinformationen_herunterladen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_informationen_validieren_credentials/ | 2026-12-01 | – | Informationen zum Validieren von Credentials abrufen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_informationen_validieren_credentials/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_suche_lebenslagen/ | 2026-12-01 | – | Suche über Lebenslagen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_suche_lebenslagen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_verwaltungsleistung_aktualisieren/ | 2026-12-01 | – | Verwaltungsleistungen aktualisieren / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_verwaltungsleistung_aktualisieren/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_verwaltungsleistung_suchen/ | 2026-12-01 | – | Verwaltungsleistung suchen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_verwaltungsleistung_suchen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_verwaltungsleistung_suchen_api/ | 2026-12-01 | – | Verwaltungsleistung suchen (API) / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_verwaltungsleistung_suchen_api/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_verwaltungsleistung_suchen_grafisch/ | 2026-12-01 | – | Verwaltungsleistungen suchen (Grafische Benutzerschnittstelle) / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_verwaltungsleistung_suchen_grafisch/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_viren_pruefung/ | 2026-12-01 | – | Datei auf Viren prüfen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/anwendungsfaelle/suchdienst_viren_pruefung/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/suchdienst_akteure/ | 2026-12-01 | – | Akteure / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/suchdienst_akteure/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/suchdienst_datenfluesse/ | 2026-12-01 | – | Datenflüsse / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/suchdienst_datenfluesse/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/suchdienst_fachliches_design/ | 2026-12-01 | – | Fachliches Design / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/suchdienst_fachliches_design/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/suchdienst_typisierung/ | 2026-12-01 | – | Typisierung / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/fachliche_architektur/suchdienst_typisierung/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/historie/ | 2026-12-01 | – | Änderungshistorie des Suchdienst Konzepts / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/historie/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/kontext/ | 2026-12-01 | – | Kontext / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/kontext/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/kontext/suchdienst_anforderungen/ | 2026-12-01 | – | Anforderungen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/kontext/suchdienst_anforderungen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/kontext/suchdienst_architektur_portalverbund/ | 2026-12-01 | – | Architektur Portalverbund / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/kontext/suchdienst_architektur_portalverbund/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/kontext/suchdienst_relevante_prozesse/ | 2026-12-01 | – | Relevante Prozesse / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/kontext/suchdienst_relevante_prozesse/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/ | 2026-12-01 | – | Technisches Design / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/datenobjekte/ | 2026-12-01 | – | Datenobjekte / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/datenobjekte/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/datenobjekte/suchdienst_datentyp_leistung/ | 2026-12-01 | – | Datentyp Leistung / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/datenobjekte/suchdienst_datentyp_leistung/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/datenobjekte/suchdienst_datentyp_leistungspezialisierung/ | 2026-12-01 | – | Datentyp LeistungSpezialisierung / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/datenobjekte/suchdienst_datentyp_leistungspezialisierung/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/datenobjekte/suchdienst_datentyp_od/ | 2026-12-01 | – | Datentyp Onlinedienst / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/datenobjekte/suchdienst_datentyp_od/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/datenobjekte/suchdienst_datentyp_oe/ | 2026-12-01 | – | Datentyp Organisationseinheit / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/datenobjekte/suchdienst_datentyp_oe/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/datenobjekte/suchdienst_datentyp_zustaendigkeit/ | 2026-12-01 | – | Datentyp Zuständigkeiten / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/datenobjekte/suchdienst_datentyp_zustaendigkeit/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/ | 2026-12-01 | – | Schnittstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_009/ | 2026-12-01 | – | IF_009 – Suche nach Verwaltungsleistungen (Web) / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_009/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_010_if_016/ | 2026-12-01 | – | IF_010, IF_016 – Suche nach Verwaltungsleistungen (API) / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_010_if_016/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_015/ | 2026-12-01 | – | IF_015 – Dokumente durchsuchen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_015/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_033/ | 2026-12-01 | – | IF_033 – Suchdienst administrieren / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_033/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_034/ | 2026-12-01 | – | IF_034 – XZuFi-Codelisten abrufen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_034/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_040/ | 2026-12-01 | – | IF_040 – Abruf Geokodierungsinformationen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_040/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_045/ | 2026-12-01 | – | IF_045 – Leistungsdaten erfassen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_045/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_046/ | 2026-12-01 | – | IF_046 – Access Token verwalten / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_046/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_047/ | 2026-12-01 | – | IF_047 – Auf Viren prüfen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_047/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_050/ | 2026-12-01 | – | IF_050 – Download Web-Karte / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_050/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_051/ | 2026-12-01 | – | IF_051 – Abruf Video / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/if_051/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/suchdienst_bereitgestellte_schnittstellen/ | 2026-12-01 | – | Bereitgestellte Schnittstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/suchdienst_bereitgestellte_schnittstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/suchdienst_interne_schnittstellen/ | 2026-12-01 | – | Bereitgestellte Schnittstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/suchdienst_interne_schnittstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/suchdienst_konsumierte_schnittstellen/ | 2026-12-01 | – | Konsumierte Schnittstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/schnittstellen/suchdienst_konsumierte_schnittstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/suchdienst_datenfluesse/ | 2026-12-01 | – | Datenflüsse / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/suchdienst_datenfluesse/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/suchdienst_infrastruktur/ | 2026-12-01 | – | Infrastruktur / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/suchdienst_infrastruktur/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/suchdienst_komponenten/ | 2026-12-01 | – | Komponenten / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/suchdienst_komponenten/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/technisches_design/suchdienst_laufzeitumgebung/ | 2026-12-01 | – | Laufzeitumgebung / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/technisches_design/suchdienst_laufzeitumgebung/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/suchdienst/weiterentwicklung/ | 2026-12-01 | – | Weiterentwicklung / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/suchdienst/weiterentwicklung/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/terms/ARS/ | 2026-12-01 | – | ARS / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/terms/ARS/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/terms/term_name/ | 2026-12-01 | – | Titel der Seite / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/terms/term_name/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/ | 2026-12-01 | – | Einleitung ins PVOG Validatorhandbuch / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/bedienung_und_schnittstellen/ | 2026-12-01 | – | Bedienung und Schnittstellen / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/bedienung_und_schnittstellen/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/bedienung_und_schnittstellen/validator_rest_api/ | 2026-12-01 | – | REST API / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/bedienung_und_schnittstellen/validator_rest_api/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/bedienung_und_schnittstellen/validator_webfrontend/ | 2026-12-01 | – | Webfrontend / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/bedienung_und_schnittstellen/validator_webfrontend/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/historie/ | 2026-12-01 | – | Änderungshistorie des Validator Handbuchs / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/historie/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/ | 2026-12-01 | – | Validierungsumfang XZuFi / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validator_fachlich/ | 2026-12-01 | – | Fachliche Validierung / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validator_fachlich/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validator_modus_wechsel/ | 2026-12-01 | – | Validator Modus Wechsel / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validator_modus_wechsel/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validator_technisch/ | 2026-12-01 | – | Technische Validierung / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validator_technisch/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/ | 2026-12-01 | – | Übersicht der Validierungsregeln / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0001/ | 2026-12-01 | – | val0001 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0001/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0002/ | 2026-12-01 | – | val0002 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0002/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0003/ | 2026-12-01 | – | val0003 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0003/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0004/ | 2026-12-01 | – | val0004 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0004/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0005/ | 2026-12-01 | – | val0005 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0005/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0006/ | 2026-12-01 | – | val0006 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0006/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0007/ | 2026-12-01 | – | val0007 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0007/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0008/ | 2026-12-01 | – | val0008 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0008/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0009/ | 2026-12-01 | – | val0009 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0009/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0010/ | 2026-12-01 | – | val0010 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0010/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0011/ | 2026-12-01 | – | val0011 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0011/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0012/ | 2026-12-01 | – | val0012 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0012/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0013/ | 2026-12-01 | – | val0013 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0013/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0014/ | 2026-12-01 | – | val0014 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0014/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0015/ | 2026-12-01 | – | val0015 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0015/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0016/ | 2026-12-01 | – | val0016 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0016/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0017/ | 2026-12-01 | – | val0017 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0017/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0018/ | 2026-12-01 | – | val0018 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0018/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0019/ | 2026-12-01 | – | val0019 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0019/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0020/ | 2026-12-01 | – | val0020 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0020/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0021/ | 2026-12-01 | – | val0021 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0021/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0022/ | 2026-12-01 | – | val0022 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0022/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0023/ | 2026-12-01 | – | val0023 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0023/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0024/ | 2026-12-01 | – | val0024 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0024/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0025/ | 2026-12-01 | – | val0025 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0025/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0026/ | 2026-12-01 | – | val0026 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0026/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0027/ | 2026-12-01 | – | val0027 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0027/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0028/ | 2026-12-01 | – | val0028 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0028/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0029/ | 2026-12-01 | – | val0029 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0029/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0030/ | 2026-12-01 | – | val0030 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0030/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0031/ | 2026-12-01 | – | val0031 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0031/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0032/ | 2026-12-01 | – | val0032 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0032/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0033/ | 2026-12-01 | – | val0033 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0033/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0034/ | 2026-12-01 | – | val0034 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0034/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0035/ | 2026-12-01 | – | val0035 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0035/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0036/ | 2026-12-01 | – | val0036 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0036/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0037/ | 2026-12-01 | – | val0037 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0037/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0038/ | 2026-12-01 | – | val0038 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0038/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0039/ | 2026-12-01 | – | val0039 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0039/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0040/ | 2026-12-01 | – | val0040 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0040/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0041/ | 2026-12-01 | – | val0041 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0041/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0042/ | 2026-12-01 | – | val0042 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0042/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0043/ | 2026-12-01 | – | val0043 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0043/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0044/ | 2026-12-01 | – | val0044 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0044/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0045/ | 2026-12-01 | – | val0045 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0045/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0046/ | 2026-12-01 | – | val0046 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0046/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0047/ | 2026-12-01 | – | val0047 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0047/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0048/ | 2026-12-01 | – | val0048 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0048/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0049/ | 2026-12-01 | – | val0049 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0049/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0050/ | 2026-12-01 | – | val0050 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0050/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0051/ | 2026-12-01 | – | val0051 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0051/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0052/ | 2026-12-01 | – | val0052 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0052/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0053/ | 2026-12-01 | – | val0053 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0053/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0054/ | 2026-12-01 | – | val0054 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0054/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0055/ | 2026-12-01 | – | val0055 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0055/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0056/ | 2026-12-01 | – | val0056 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0056/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0057/ | 2026-12-01 | – | val0057 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0057/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0059/ | 2026-12-01 | – | val0059 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0059/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0060/ | 2026-12-01 | – | val0060 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0060/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0061/ | 2026-12-01 | – | val0061 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0061/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0062/ | 2026-12-01 | – | val0062 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0062/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0063/ | 2026-12-01 | – | val0063 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0063/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0064/ | 2026-12-01 | – | val0064 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0064/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0065/ | 2026-12-01 | – | val0065 / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val0065/index.{html,md}` | 200 |
| https://docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val_tech/ | 2026-12-01 | – | val_tech / PVOG-Dokumentation | `sources/docs.fitko.de/pvog/docs/validator/validierungsumfang_xzufi/validierungsregeln/val_tech/index.{html,md}` | 200 |

### fimportal.de (3 pages)

| URL | fetch date | version / stand | covers (page title) | saved as | HTTP |
|---|---|---|---|---|---|
| https://fimportal.de/ | 2026-12-01 | – | FIM Portal | `sources/fimportal.de/index/index.{html,md}` | 200 |
| https://fimportal.de/kataloge | 2026-12-01 | – | Kataloge • FIM Portal | `sources/fimportal.de/kataloge.{html,md}` | 200 |
| https://fimportal.de/kontakt | 2026-12-01 | – | Kontakt • FIM Portal | `sources/fimportal.de/kontakt.{html,md}` | 200 |

### id.bund.de (1 pages)

| URL | fetch date | version / stand | covers (page title) | saved as | HTTP |
|---|---|---|---|---|---|
| https://id.bund.de/de | 2026-12-01 | – | BundID | `sources/id.bund.de/de.{html,md}` | 200 |

### pvog.fitko.de (43 pages)

| URL | fetch date | version / stand | covers (page title) | saved as | HTTP |
|---|---|---|---|---|---|
| https://pvog.fitko.de/ | 2026-12-01 | – | PVOG Produktportal | `sources/pvog.fitko.de/index/index.{html,md}` | 200 |
| https://pvog.fitko.de/api/bereitstelldienst/ | 2026-12-01 | – | Bereitstelldienst APIs / PVOG Produktportal | `sources/pvog.fitko.de/api/bereitstelldienst/index.{html,md}` | 200 |
| https://pvog.fitko.de/api/suchdienst/ | 2026-12-01 | – | Suchdienst APIs / PVOG Produktportal | `sources/pvog.fitko.de/api/suchdienst/index.{html,md}` | 200 |
| https://pvog.fitko.de/blog/2026/06/29/api-infrastruktur-deprecations-und-geplante-abschaltungen-im-november-2026/ | 2026-12-01 | – | API-Infrastruktur: Deprecations und geplante Abschaltungen im November 2026 / PVOG Produktportal | `sources/pvog.fitko.de/blog/2026/06/29/api-infrastruktur-deprecations-und-geplante-abschaltungen-im-november-2026/index.{html,md}` | 200 |
| https://pvog.fitko.de/blog/API-Keys/ | 2026-12-01 | – | API Keys / PVOG Produktportal | `sources/pvog.fitko.de/blog/API-Keys/index.{html,md}` | 200 |
| https://pvog.fitko.de/blog/Anpassungen-PVOG-Infrastruktur-FITKO-Domain-Konzept/ | 2026-12-01 | – | Anpassungen der PVOG Infrastruktur und Umsetzung des FITKO Domain Konzeptes / PVOG Produktportal | `sources/pvog.fitko.de/blog/Anpassungen-PVOG-Infrastruktur-FITKO-Domain-Konzept/index.{html,md}` | 200 |
| https://pvog.fitko.de/blog/Domainumzug_Ablauf/ | 2026-12-01 | – | Umzug auf pvog.fitko.net - Zeitlicher Ablauf / PVOG Produktportal | `sources/pvog.fitko.de/blog/Domainumzug_Ablauf/index.{html,md}` | 200 |
| https://pvog.fitko.de/blog/Neue-JZuFi-Endpunkte-pro-XZuFi-Version/ | 2026-12-01 | – | Neue JZuFi Endpunkte pro XZuFi Version im Suchdienst / PVOG Produktportal | `sources/pvog.fitko.de/blog/Neue-JZuFi-Endpunkte-pro-XZuFi-Version/index.{html,md}` | 200 |
| https://pvog.fitko.de/blog/PVOG-verarbeitet-XZuFi-2.3.1-Daten/ | 2026-12-01 | – | PVOG verarbeitet XZuFi 2.3.1 Daten / PVOG Produktportal | `sources/pvog.fitko.de/blog/PVOG-verarbeitet-XZuFi-2.3.1-Daten/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/barrierefreiheit/ | 2026-12-01 | page updated Nov 17, 2026 | Barrierefreiheit / PVOG Produktportal | `sources/pvog.fitko.de/docs/barrierefreiheit/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/bereitstelldienst/doku/ | 2026-12-01 | page updated Aug 5, 2026 | Schnittstelle des Bereitstelldienstes / PVOG Produktportal | `sources/pvog.fitko.de/docs/bereitstelldienst/doku/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/bereitstelldienst/ueberblick/ | 2026-12-01 | page updated Nov 20, 2026 | Bereitstelldienst im Überblick / PVOG Produktportal | `sources/pvog.fitko.de/docs/bereitstelldienst/ueberblick/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/datenschutz/ | 2026-12-01 | page updated Jun 5, 2026 | Datenschutzerklärung / PVOG Produktportal | `sources/pvog.fitko.de/docs/datenschutz/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/demo/ | 2026-12-01 | page updated Jun 5, 2026 | Demo Markdown File / PVOG Produktportal | `sources/pvog.fitko.de/docs/demo/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/faq/ | 2026-12-01 | page updated Nov 17, 2026 | FAQ / PVOG Produktportal | `sources/pvog.fitko.de/docs/faq/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/glossar/ | 2026-12-01 | page updated Jun 5, 2026 | Hinweise zur Bearbeitung des Glossars / PVOG Produktportal | `sources/pvog.fitko.de/docs/glossar/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/glossar/doku/ | 2026-12-01 | page updated Jul 21, 2026 | Glossar / PVOG Produktportal | `sources/pvog.fitko.de/docs/glossar/doku/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/konverter/ueberblick/ | 2026-12-01 | page updated Jun 5, 2026 | XZuFi-Konverter im Überblick / PVOG Produktportal | `sources/pvog.fitko.de/docs/konverter/ueberblick/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/news/feeds/ | 2026-12-01 | page updated Jun 5, 2026 | Web-Feeds / PVOG Produktportal | `sources/pvog.fitko.de/docs/news/feeds/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/news/sprintreview/ | 2026-12-01 | page updated Jun 5, 2026 | Sprint Review / PVOG Produktportal | `sources/pvog.fitko.de/docs/news/sprintreview/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/news/usergroup/ | 2026-12-01 | page updated Jun 5, 2026 | User Group / PVOG Produktportal | `sources/pvog.fitko.de/docs/news/usergroup/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/ressourcen/api-key/ | 2026-12-01 | page updated Aug 24, 2026 | Die Seite wurde verschoben / PVOG Produktportal | `sources/pvog.fitko.de/docs/ressourcen/api-key/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/ressourcen/client-id/ | 2026-12-01 | page updated Aug 24, 2026 | Client ID / PVOG Produktportal | `sources/pvog.fitko.de/docs/ressourcen/client-id/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/ressourcen/downloads/ | 2026-12-01 | page updated Aug 5, 2026 | Downloads / PVOG Produktportal | `sources/pvog.fitko.de/docs/ressourcen/downloads/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/ressourcen/helpdesk/ | 2026-12-01 | page updated Jun 5, 2026 | PVOG Helpdesk / PVOG Produktportal | `sources/pvog.fitko.de/docs/ressourcen/helpdesk/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/ressourcen/roadmap/ | 2026-12-01 | page updated Jul 21, 2026 | Roadmap / PVOG Produktportal | `sources/pvog.fitko.de/docs/ressourcen/roadmap/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/sammlerdienst/doku/ | 2026-12-01 | page updated Jun 5, 2026 | Schnittstelle des Sammlerdienstes / PVOG Produktportal | `sources/pvog.fitko.de/docs/sammlerdienst/doku/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/sammlerdienst/ueberblick/ | 2026-12-01 | page updated Jun 5, 2026 | Sammlerdienst im Überblick / PVOG Produktportal | `sources/pvog.fitko.de/docs/sammlerdienst/ueberblick/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/suchdienst/doku/ | 2026-12-01 | page updated Jun 5, 2026 | Schnittstellen des Suchdienstes / PVOG Produktportal | `sources/pvog.fitko.de/docs/suchdienst/doku/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/suchdienst/statistiken/ | 2026-12-01 | page updated Jun 5, 2026 | Statistiken des Suchdienstes / PVOG Produktportal | `sources/pvog.fitko.de/docs/suchdienst/statistiken/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/suchdienst/ueberblick/ | 2026-12-01 | page updated Jul 21, 2026 | Suchdienst im Überblick / PVOG Produktportal | `sources/pvog.fitko.de/docs/suchdienst/ueberblick/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/umgebungen/umgebungen-ueberblick/ | 2026-12-01 | page updated Nov 20, 2026 | umgebungen-ueberblick / PVOG Produktportal | `sources/pvog.fitko.de/docs/umgebungen/umgebungen-ueberblick/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/validator/doku/ | 2026-12-01 | page updated Nov 20, 2026 | Schnittstellen des Validators / PVOG Produktportal | `sources/pvog.fitko.de/docs/validator/doku/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/validator/ueberblick/ | 2026-12-01 | page updated Jun 5, 2026 | Validator im Überblick / PVOG Produktportal | `sources/pvog.fitko.de/docs/validator/ueberblick/index.{html,md}` | 200 |
| https://pvog.fitko.de/docs/xzufi/xzufi/ | 2026-12-01 | page updated Mar 17, 2025 | XZuFi / PVOG Produktportal | `sources/pvog.fitko.de/docs/xzufi/xzufi/index.{html,md}` | 200 |
| https://pvog.fitko.de/release-notes/2026/06/22/9-19-2/ | 2026-12-01 | – | PVOG Release 9.19.4 (30.06.2026) / PVOG Produktportal | `sources/pvog.fitko.de/release-notes/2026/06/22/9-19-2/index.{html,md}` | 200 |
| https://pvog.fitko.de/release-notes/2026/07/14/pvog-release-9-20-1-30-06-2026/ | 2026-12-01 | – | PVOG Release 9.20.1 (15.07.2026) / PVOG Produktportal | `sources/pvog.fitko.de/release-notes/2026/07/14/pvog-release-9-20-1-30-06-2026/index.{html,md}` | 200 |
| https://pvog.fitko.de/release-notes/2026/08/04/pvog-release-9-21-0-04-08-2026/ | 2026-12-01 | – | PVOG Release 9.21.1 (10.08.2026) / PVOG Produktportal | `sources/pvog.fitko.de/release-notes/2026/08/04/pvog-release-9-21-0-04-08-2026/index.{html,md}` | 200 |
| https://pvog.fitko.de/release-notes/2026/08/24/pvog-release-9-22-x-01-09-2026/ | 2026-12-01 | – | PVOG Release 9.22.0 (25.08.2026) / PVOG Produktportal | `sources/pvog.fitko.de/release-notes/2026/08/24/pvog-release-9-22-x-01-09-2026/index.{html,md}` | 200 |
| https://pvog.fitko.de/release-notes/2026/09/14/pvog-release-9-23-1-15-09-2026/ | 2026-12-01 | – | PVOG Release 9.23.2 (16.09.2026) / PVOG Produktportal | `sources/pvog.fitko.de/release-notes/2026/09/14/pvog-release-9-23-1-15-09-2026/index.{html,md}` | 200 |
| https://pvog.fitko.de/release-notes/2026/10/06/pvog-release-9-24-1-06-10-2026/ | 2026-12-01 | – | PVOG Release 9.24.1 (06.10.2026) / PVOG Produktportal | `sources/pvog.fitko.de/release-notes/2026/10/06/pvog-release-9-24-1-06-10-2026/index.{html,md}` | 200 |
| https://pvog.fitko.de/release-notes/2026/10/20/pvog-release-9-25-1-27-10-2026/ | 2026-12-01 | – | PVOG Release 9.25.0 (27.10.2026) / PVOG Produktportal | `sources/pvog.fitko.de/release-notes/2026/10/20/pvog-release-9-25-1-27-10-2026/index.{html,md}` | 200 |
| https://pvog.fitko.de/release-notes/2026/11/12/pvog-release-9-26-0-17-11-2026/ | 2026-12-01 | – | PVOG Release 9.26.1 (17.11.2026) / PVOG Produktportal | `sources/pvog.fitko.de/release-notes/2026/11/12/pvog-release-9-26-0-17-11-2026/index.{html,md}` | 200 |

### www.fitko.de (5 pages)

| URL | fetch date | version / stand | covers (page title) | saved as | HTTP |
|---|---|---|---|---|---|
| https://www.fitko.de/produktmanagement/dvdv | 2026-12-01 | – | DVDV / FITKO | `sources/www.fitko.de/produktmanagement/dvdv.{html,md}` | 200 |
| https://www.fitko.de/produktmanagement/fim | 2026-12-01 | – | FIM / FITKO | `sources/www.fitko.de/produktmanagement/fim.{html,md}` | 200 |
| https://www.fitko.de/produktmanagement/fit-connect | 2026-12-01 | – | FIT-Connect / FITKO | `sources/www.fitko.de/produktmanagement/fit-connect.{html,md}` | 200 |
| https://www.fitko.de/produktmanagement/pvog | 2026-12-01 | – | PVOG / FITKO | `sources/www.fitko.de/produktmanagement/pvog.{html,md}` | 200 |
| https://www.fitko.de/ueber-uns | 2026-12-01 | – | FITKO / Über uns | `sources/www.fitko.de/ueber-uns.{html,md}` | 200 |

### www.it-planungsrat.de (2 pages)

| URL | fetch date | version / stand | covers (page title) | saved as | HTTP |
|---|---|---|---|---|---|
| https://www.it-planungsrat.de/beschluss/beschluss-2020-44 | 2026-12-01 | – | Beschluss 2020/44 - FIT Connect / IT-Planungsrat | `sources/www.it-planungsrat.de/beschluss/beschluss-2020-44.{html,md}` | 200 |
| https://www.it-planungsrat.de/beschluss/beschluss-2022-32 | 2026-12-01 | – | Beschluss 2022/32 - FIT-Connect / IT-Planungsrat | `sources/www.it-planungsrat.de/beschluss/beschluss-2022-32.{html,md}` | 200 |

### www.xoev.de (2 pages)

| URL | fetch date | version / stand | covers (page title) | saved as | HTTP |
|---|---|---|---|---|---|
| https://www.xoev.de/ | 2026-12-01 | – | Startseite - Koordinierungsstelle für IT-Standards | `sources/www.xoev.de/index/index.{html,md}` | 200 |
| https://www.xoev.de/xoev-4987 | 2026-12-01 | – | XÖV - Koordinierungsstelle für IT-Standards | `sources/www.xoev.de/xoev-4987.{html,md}` | 200 |

## SDK sources

Append-only source register for the SDK-landscape research, merged into this repository manifest from `MANIFEST-sdk-rows.md`. Columns: URL | fetch date | version/commit | covers.

Fetch date for all rows: **2026-12-01**. Times below that are source-side versions or commit dates, not the fetch clock. Saved files live under `sources/sdk/` unless noted.

| URL | fetch date | version/commit | covers |
| --- | --- | --- | --- |
| https://docs.fitko.de/fit-connect/docs/sdks/overview | 2026-12-01 | page stand: Java-SDK 4.0.0 · .NET-SDK 4.0.0; lists JS 2.0.0 | Official SDK language list (Java, .NET, JavaScript only); package coordinates; JS complements backends; EUPL notice; no Python |
| https://docs.fitko.de/fit-connect/docs/sdks/referenz/changelog/ | 2026-12-01 | documents Java & .NET 4.0.0 (2026-10-27) | Current modular Java/.NET changelog; repo rename to `java-sdk` / `dotnet-sdk`; migration from 3.x |
| https://docs.fitko.de/fit-connect/docs/sdks/javascript-sdk/overview | 2026-12-01 | stand JavaScript-SDK 2.0.0 | Official JS SDK scope, npm package, EUPL |
| https://docs.fitko.de/fit-connect/docs/sdks/javascript-sdk/changelog | 2026-12-01 | [2.0.0] – 2026-07-31 | JS changelog and release date |
| https://docs.fitko.de/fit-connect/docs/sdks/java-sdk/overview | 2026-12-01 | archive/3.x style page (clone URL `sdk-java.git`) | Stale Java overview still in sitemap; points at legacy clone URL |
| https://docs.fitko.de/fit-connect/docs/sdks/java-sdk/changelog | 2026-12-01 | Java 3.x archive changelog | Legacy Java changelog (not 4.x referenz) |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/overview | 2026-12-01 | archive/3.x style page (clone `meta-sdk-dotnet.git`) | Stale .NET overview; historic repo name |
| https://docs.fitko.de/fit-connect/docs/sdks/net-sdk/changelog | 2026-12-01 | .NET 3.x archive changelog | Legacy .NET changelog |
| https://docs.fitko.de/fit-connect/docs/sdks/lernen/test-schluessel-erzeugen | 2026-12-01 | stand Java-SDK 4.0.0 · .NET-SDK 4.0.0 | Official test-key generation via Java/.NET / `fit-connect keygen`; algs RSA-OAEP-256 / PS512; no Python |
| https://docs.fitko.de/fit-connect/docs/details/crypto | 2026-12-01 | live crypto profile | Algorithm requirements: RSA-OAEP-256, A256GCM, PS512, JWE/JWS compact, x5c, EdDSA/Curve25519 section; no Python library names |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/jwks-erzeugen | 2026-12-01 | live docs | Official Anbindungstools; names `testPkcs12ToJwk.py` / `pkcs12ToJwk.py`; Nextcloud download link; Sachsen-Anhalt PFX converter alternative |
| https://docs.fitko.de/fit-connect/docs/organisation-tasks/certificates/jwks-erzeugen | 2026-12-01 | HTTP 200, short/redirect-like page (5633 bytes HTML) | Alternate sitemap path for JWKS generation |
| https://docs.fitko.de/fit-connect/docs/receiving/certificate | 2026-12-01 | live docs | JWK-from-certificate overview; links to jwks-erzeugen |
| https://docs.fitko.de/en/resources/fit-connect-java-sdk/ | 2026-12-01 | portal card (stale: JDK 11, source `sdk-java`) | Portal listing of official Java SDK |
| https://docs.fitko.de/en/resources/fit-connect-net-sdk/ | 2026-12-01 | portal card (stale: .NET 6.0, source `sdk-dotnet`) | Portal listing of official .NET SDK |
| https://docs.fitko.de/en/resources/fit-connect-javascript-sdk/ | 2026-12-01 | portal card, source `sdk-javascript` | Portal listing of official JS SDK |
| https://docs.fitko.de/resources/fit-connect-java-sdk/ | 2026-12-01 | DE portal card | German portal Java SDK card |
| https://docs.fitko.de/resources/fit-connect-net-sdk/ | 2026-12-01 | DE portal card | German portal .NET SDK card |
| https://docs.fitko.de/resources/fit-connect-javascript-sdk/ | 2026-12-01 | DE portal card | German portal JS SDK card |
| https://docs.fitko.de/en/resources/?q=python | 2026-12-01 | JS catalogue; no usable Python SDK hit in extracted text | Weak negative for a portal-listed Python SDK |
| https://git.fitko.de/api/v4/groups/fit-connect | 2026-12-01 | group id 37, public | Official FIT-Connect GitLab group metadata |
| https://git.fitko.de/api/v4/groups/fit-connect/projects?per_page=100&include_subgroups=true | 2026-12-01 | x-total 33 (1 page) | Full public project list: `java-sdk`, `dotnet-sdk`, `sdk-javascript`, legacy SDKs; no python-sdk |
| https://git.fitko.de/api/v4/groups/fit-connect/projects?per_page=100&include_subgroups=true&archived=true | 2026-12-01 | archived projects included | Confirmed no hidden/archived official Python SDK in the group |
| https://git.fitko.de/api/v4/projects/fit-connect%2Fjava-sdk | 2026-12-01 | project 335, last_activity 2026-12-01 13:24 +01 | Current official Java SDK project |
| https://git.fitko.de/api/v4/projects/335/repository/tags?per_page=100 | 2026-12-01 | latest `bom/v4.0.1` + `sdk-client/v4.0.1` @ 2026-11-13 11:50 +01, commit 363a795a7913 | Java SDK tags / latest version |
| https://git.fitko.de/api/v4/projects/335/releases | 2026-12-01 | cli/v4.0.0 released 2026-10-27 10:47 +01 | Java GitLab Releases (CLI only) |
| https://git.fitko.de/api/v4/projects/335?license=true | 2026-12-01 | license key eupl-1.2 | Official Java SDK license |
| https://git.fitko.de/api/v4/projects/335/repository/files/README.md/raw?ref=main | 2026-12-01 | README documents 4.0.1, Java 21, EUPL-1.2 | Java install coordinates and license |
| https://git.fitko.de/api/v4/projects/335/repository/files/LEGAL.md/raw?ref=main | 2026-12-01 | main | EUPL integration notice |
| https://git.fitko.de/api/v4/projects/335/repository/tree?path=LICENSES | 2026-12-01 | EUPL-1.2.txt, Apache-2.0.txt, CC0-1.0.txt | REUSE license directory |
| https://repo1.maven.org/maven2/dev/fitko/fitconnect/sdk-client/maven-metadata.xml | 2026-12-01 | latest/release 4.0.1, lastUpdated 20261113112245 | Maven Central published Java client version |
| https://repo1.maven.org/maven2/dev/fitko/fitconnect/sdk-bom/maven-metadata.xml | 2026-12-01 | 4.0.1 present | Maven Central BOM version |
| https://git.fitko.de/api/v4/projects/fit-connect%2Fdotnet-sdk | 2026-12-01 | project 321, last_activity 2026-11-30 13:09 +01 | Current official .NET SDK project |
| https://git.fitko.de/api/v4/projects/321/repository/tags?per_page=100 | 2026-12-01 | 4.0.0 @ 2026-10-27 10:32 +01; 4.1.0-preview.2 @ 2026-11-17 14:29 +01 | .NET SDK tags |
| https://git.fitko.de/api/v4/projects/321?license=true | 2026-12-01 | license key eupl-1.2 | Official .NET SDK license |
| https://git.fitko.de/api/v4/projects/321/repository/files/LICENSE.txt/raw?ref=main | 2026-12-01 | EUPL text | .NET root license file |
| https://git.fitko.de/api/v4/projects/321/repository/files/README.md/raw?ref=main | 2026-12-01 | main | .NET README / EUPL notice |
| https://api.nuget.org/v3-flatcontainer/fitko.fitconnect.client/index.json | 2026-12-01 | versions include 4.0.0 and 4.1.0-preview.2 | NuGet published versions |
| https://api.nuget.org/v3/registration5-gz-semver2/fitko.fitconnect.client/4.0.0.json | 2026-12-01 | published 2026-10-27 09:51:35 UTC | NuGet 4.0.0 publish time |
| https://api.nuget.org/v3/registration5-gz-semver2/fitko.fitconnect.client/4.1.0-preview.2.json | 2026-12-01 | published 2026-11-17 17:03:49 UTC | NuGet prerelease publish time |
| https://api.nuget.org/v3-flatcontainer/fitko.fitconnect.client/4.0.0/fitko.fitconnect.client.nuspec | 2026-12-01 | license EUPL-1.2, repo dotnet-sdk, commit 6ed176e52477 | NuGet license and description |
| https://git.fitko.de/api/v4/projects/fit-connect%2Fsdk-javascript | 2026-12-01 | project 118, last_activity 2026-10-14 15:13 +02 | Official JS SDK project |
| https://git.fitko.de/api/v4/projects/118/repository/tags | 2026-12-01 | 2.0.0 @ 2026-07-31 11:54 +02, commit a5b03d93c7c7 | JS SDK tags |
| https://git.fitko.de/api/v4/projects/118/releases | 2026-12-01 | empty list | No GitLab Releases for JS SDK |
| https://git.fitko.de/api/v4/projects/118/repository/files/package.json/raw?ref=main | 2026-12-01 | name @fitko/fit-connect, version 2.0.0, license EUPL-1.2 | npm package identity and license |
| https://registry.npmjs.org/@fitko/fit-connect | 2026-12-01 | dist-tags.latest 2.0.0, time 2026-07-31 10:06:30 UTC | npm publish metadata |
| https://git.fitko.de/api/v4/projects/fit-connect%2Fsdk-java | 2026-12-01 | resolves to java-sdk-legacy (id 117) | Historic URL alias now points at legacy Java SDK |
| https://git.fitko.de/api/v4/projects/fit-connect%2Fsdk-dotnet | 2026-12-01 | resolves to dotnet-sdk-legacy (id 116) | Historic URL alias now points at legacy .NET SDK |
| https://git.fitko.de/api/v4/projects/117/repository/tags | 2026-12-01 | latest 3.6.1 @ 2026-11-12 09:18 +01 | Legacy Java SDK latest tag |
| https://git.fitko.de/api/v4/projects/117/releases | 2026-12-01 | 3.6.1 released 2026-11-12 09:51 +01 | Legacy Java SDK release date |
| https://git.fitko.de/api/v4/projects/116/repository/tags | 2026-12-01 | latest 3.2.4 @ 2026-11-12 14:59 +01 | Legacy .NET SDK latest tag |
| https://git.fitko.de/api/v4/projects/fit-connect%2Ffit-connect-tools | 2026-12-01 | HTTP 404 | Former official Python tools repo no longer public |
| https://git.fitko.de/fit-connect/fit-connect-tools | 2026-12-01 | HTTP 404 | Same, HTML |
| https://nextcloud.fitko.net/index.php/s/ieZjcBffDcPrKR2?path=%2F | 2026-12-01 | FitConnectTools share; Stable 1.2.0 zips dated 2026-02-12, dir mtime 2026-09-01 08:59 UTC | Official Anbindungstools current distribution (binaries, not a Python SDK) |
| https://api.github.com/orgs/FITKO | 2026-12-01 | org id 89129625, public_repos 1 | FITKO GitHub org |
| https://api.github.com/orgs/FITKO/repos?per_page=100 | 2026-12-01 | only FITKO/api-oas-checker | No official FIT-Connect SDK on GitHub |
| https://pypi.org/pypi/fitconnect/json | 2026-12-01 | 0.4.2, upload 2022-05-09 19:07 UTC, EUPL-1.2 | Unofficial PyPI package fitconnect |
| https://pypi.org/pypi/fitconnect-client/json | 2026-12-01 | 0.1.3, upload 2024-02-12 18:55 UTC | Unofficial PyPI package fitconnect-client |
| https://pypi.org/pypi/fitconnect-cli/json | 2026-12-01 | 0.1.1, upload 2021-06-21 11:23 UTC | Unofficial abandoned PyPI CLI |
| https://pypi.org/simple/ | 2026-12-01 | names: fitconnect, fitconnect-cli, fitconnect-client (+ unrelated counterfit-connection) | PyPI simple-index name scan |
| https://github.com/codedust/fitconnect-sdk-python | 2026-12-01 | last commit 0b050042af2a 2026-05-25 15:49 UTC; pyproject still 0.4.2 | Unofficial Python SDK source, license, scope, maintenance |
| https://github.com/jonbulica99/fitconnect-client-py | 2026-12-01 | 0.1.3, pushed 2024-02-12 18:54 UTC, GPL-2.0 | Unofficial sender-only Python client |
| https://github.com/LilithWittmann/fitconnect | 2026-12-01 | last commits 2020-08-25, branch JWS-JWE | Early PoC/spec repo, not a Python SDK |
| https://gitlab.opencode.de/api/v4/groups/fitko/projects?per_page=100&include_subgroups=true | 2026-12-01 | 95 projects; only fitko/fit-connect/feedback under fit-connect | No official SDK on OpenCoDE FITKO group |
| https://gitlab.com/api/v4/projects?search=fitconnect | 2026-12-01 | no government FIT-Connect Python SDK | GitLab.com negative search |
| https://gitlab.com/api/v4/projects?search=fit-connect | 2026-12-01 | no government FIT-Connect Python SDK | GitLab.com negative search |

## FIM sources

Rows for the FIM source preload, merged into this repository manifest from `MANIFEST-fim-rows.md`. Fetch date is 2026-12-01 (Europe/Zurich).

Format: URL | fetch date | version (as shown on the source, otherwise n/a) | covers

### fimportal.de — portal, catalogs, API, Arbeitsmittel

https://www.fimportal.de/ | 2026-12-01 | n/a | FIM portal home: three Bausteine Leistungen / Datenfelder / Prozesse and their XÖV standards
https://fimportal.de/kataloge | 2026-12-01 | n/a | Catalog index: LeiKa/XZuFi downloads (labels include XZuFi 2.2.0 and 2.1.0), XDF3 Dokumentsteckbriefe CSV, BOB schema S60000011, Prozesskatalog XLSX
https://fimportal.de/arbeitsmittel | 2026-12-01 | n/a | Official working aids and links to Fachkonzepte, XRepository standards, QS tools, Sammelrepository Handlungsanweisung
https://fimportal.de/docs | 2026-12-01 | Swagger UI for API 0.26.9 | Interactive OpenAPI/Swagger UI (loads /openapi.json)
https://fimportal.de/openapi.json | 2026-12-01 | 0.26.9 | Machine-readable FIM Portal API: XDatenfelder/XZuFi/XProzess exports, JSON Schema/XSD converters, Access-Token for uploads
https://fimportal.de/releases | 2026-12-01 | n/a | Portal release notes listing
https://fimportal.de/roadmap | 2026-12-01 | n/a | Portal roadmap page
https://fimportal.de/kontakt | 2026-12-01 | n/a | Contact (ticket@fimportal.de)
https://www.fimportal.de/news/67ee676b46de65e34b06c240 | 2026-12-01 | news dated 2025-04-03 | Datenfelder API: /xdf export routes, example F/G/S/D IDs, XDF 2.0 and 3.0.0
https://fimportal.de/news/62f4ec69613666a06200021e | 2026-12-01 | news dated 2024-02-19 | Sammelrepository/API test operation; formats XDatenfelder2/3, JSON Schema, XML Schema
https://www.fimportal.de/assets/datenfelder_fachkonzept.pdf?version=2 | 2026-12-01 | stand 2019-12-18 | Fachkonzept Datenfelder: catalog/library/baukasten, FIM-ID prefixes C/D/F/G/R/S, Nummernkreise, versioning, Redaktionssystem URL, roles
https://fimportal.de/assets/prozesse_fachkonzept.pdf?version=2 | 2026-12-01 | Version 1.01, 31 July 2020 | Fachkonzept Prozesse: LeiKa assignment, Prozessschlüssel = Leistungsschlüssel, cross-Baustein references
https://fimportal.de/assets/leistungen_leika_handbuch.pdf | 2026-12-01 | LeiKa-plus handbook v1.3, 27.05.2014 | 14-digit LeiKa-Schlüssel figure (Instanz/LG/LK/VK/VD ranges)
https://fimportal.de/assets/datenfelder_m2m_schnittstelle.pdf?version=2 | 2026-12-01 | n/a (older M2M PDF) | Historical M2M interface description; superseded as live contract by current OpenAPI
https://fimportal.de/assets/fim_konformitaet.pdf?version=2 | 2026-12-01 | n/a | FIM Konformität / Produkthandbuch-related PDF linked from Arbeitsmittel
https://www.fimportal.de/assets/datenfelder_qs_kriterien_2_0.pdf?version=2 | 2026-12-01 | labelled XDatenfelder 2 QS | Quality criteria for XDatenfelder 2
https://fimportal.de/assets/fim_zuschnittsindikatoren.pdf?version=2 | 2026-12-01 | n/a | Zuschnittsindikatoren for Leistungen and Stammprozesse
https://fimportal.de/assets/fim_redaktionsprozess_leistungszuschnitt.pdf?version=2 | 2026-12-01 | n/a | Redaktionsprozess Leistungszuschnitt (Leistungsschlüssel, Steckbrief, Prozessklasse)
https://fimportal.de/assets/leistungen_referenzliste_pflichtattribute.pdf?version=2 | 2026-12-01 | n/a | Pflichtattribute for Leistungsbeschreibungen
https://fimportal.de/assets/leistungen_qs_kriterien.pdf?version=2 | 2026-12-01 | n/a | QS criteria Baustein Leistungen
https://fimportal.de/assets/prozesse_qs_kriterien.pdf?version=2 | 2026-12-01 | n/a | QS criteria Baustein Prozesse
https://fimportal.de/assets/ozg_verfahren_stammdatenschemata_stammprozesse.pdf?version=2 | 2026-12-01 | n/a | OZG procedure for Stammdatenschemata and Stammprozesse

### Catalog file URLs discovered on /kataloge (HTML inventory 2026-12-01; not all bulk-downloaded)

https://fimportal.de/kataloge/leika_leistungen_de.csv.zip | 2026-12-01 | n/a (linked) | LeiKa Leistungen CSV (de) — URL inventoried, file not bulk-downloaded
https://fimportal.de/kataloge/leika_leistungen_xzufi_2.2.0.xml.zip | 2026-12-01 | labelled XZuFi 2.2.0 (linked) | LeiKa Leistungen as XZuFi 2.2.0 XML — URL inventoried, file not bulk-downloaded
https://fimportal.de/kataloge/leika_leistungen_xzufi_2.1.0.xml.zip | 2026-12-01 | labelled XZuFi 2.1.0 (linked) | LeiKa Leistungen as XZuFi 2.1.0 XML — URL inventoried
https://fimportal.de/kataloge/leika_onlinedienste_xzufi_2.2.0.xml.zip | 2026-12-01 | labelled XZuFi 2.2.0 (linked) | LeiKa Onlinedienste XZuFi 2.2.0
https://fimportal.de/kataloge/leika_organisationseinheiten_xzufi_2.2.0.xml.zip | 2026-12-01 | labelled XZuFi 2.2.0 (linked) | LeiKa Organisationseinheiten XZuFi 2.2.0
https://fimportal.de/kataloge/xdf3_dokumentsteckbriefe.csv | 2026-12-01 | XDF 3.0.0 (labelled) | All Dokumentsteckbrief versions with metadata and relations
https://fimportal.de/schemas/S60000011/latest | 2026-12-01 | latest of S60000011 | BOB — harmonized Baukastenelemente (portal catalog entry)
https://fimportal.de/assets/prozesse_katalog.xlsx?version=2 | 2026-12-01 | asset version=2 (linked) | FIM Prozesskatalog XLSX — URL inventoried, file not bulk-downloaded

### XRepository — standards, versions, XSDs, specs

https://www.xrepository.de/details/urn:xoev-de:fim:standard:xdatenfelder | 2026-12-01 | standard record (SPA HTML shell) | XDatenfelder standard landing page
https://www.xrepository.de/api/xrepository/urn:xoev-de:fim:standard:xdatenfelder | 2026-12-01 | lists 0.5, 1.0, 2.0, 3.0 (404), 3.0.0 | XDatenfelder standard XML (version URNs)
https://www.xrepository.de/api/xrepository/urn:xoev-de:fim:standard:xdatenfelder_2.0 | 2026-12-01 | 2.0 ENDFASSUNG AKTUELL ZERTIFIZIERT | XDatenfelder 2.0 version record
https://www.xrepository.de/api/xrepository/urn:xoev-de:fim:standard:xdatenfelder_2.0:xmlschema | 2026-12-01 | 2.0 | XDatenfelder 2.0 XSD zip (xdatenfelder.xsd and companions)
https://www.xrepository.de/api/xrepository/urn:xoev-de:fim:standard:xdatenfelder_3.0.0 | 2026-12-01 | 3.0.0 ENDFASSUNG AKTUELL NICHT_ZERTIFIZIERT | XDatenfelder 3.0.0 version record; namespace urn:xoev-de:fim:standard:xdatenfelder_3.0.0
https://www.xrepository.de/api/xrepository/urn:xoev-de:fim:standard:xdatenfelder_3.0.0:dokument:XDatenfelder_3.0.0_Spezifikation | 2026-12-01 | 3.0.0, Fassung 25.06.2021 | XDatenfelder 3.0.0 specification (ElementIdentifikation, VersionString)
https://www.xrepository.de/api/xrepository/urn:xoev-de:fim:standard:xdatenfelder_3.0.0:dokument:_bergang_XDatenfelder_2_zu_XDatenfelder_3 | 2026-12-01 | document “Übergang XDatenfelder 2 zu 3” (header Version 0.9 in extracted text) | ID extension (Unternummernkreis, three-part version) and figure “Aufbau einer ID”
https://www.xrepository.de/api/xrepository/urn:xoev-de:fim:standard:xdatenfelder_3.0.0:xmlschema | 2026-12-01 | 3.0.0 (zip entries dated 2021-06-23) | XDatenfelder 3.0.0 XSD zip
https://www.xrepository.de/details/urn:xoev-de:fim:standard:xzufi | 2026-12-01 | standard record (SPA HTML shell) | XZuFi standard landing page
https://www.xrepository.de/api/xrepository/urn:xoev-de:fim:standard:xzufi | 2026-12-01 | lists 1.0, 2.0.0, 2.1.0, 2.2.0, 2.3.0, 2.3.1 | XZuFi standard XML (version URNs)
https://www.xrepository.de/api/xrepository/urn:xoev-de:fim:standard:xzufi_2.2.0 | 2026-12-01 | 2.2.0 ENDFASSUNG AKTUELL ZERTIFIZIERT | XZuFi 2.2.0 version record
https://www.xrepository.de/api/xrepository/urn:xoev-de:fim:standard:xzufi_2.3.1 | 2026-12-01 | 2.3.1 ENDFASSUNG AKTUELL ZERTIFIZIERT | XZuFi 2.3.1 version record (certification timestamp 2026-04-29Z)
https://www.xrepository.de/details/urn:xoev-de:mv:em:standard:xprozess | 2026-12-01 | standard record (SPA HTML shell) | XProzess standard landing page
https://www.xrepository.de/api/xrepository/urn:xoev-de:mv:em:standard:xprozess | 2026-12-01 | lists 2.0, 2.0.1, 3.0.0 | XProzess standard XML (version URNs)
https://www.xrepository.de/api/xrepository/urn:xoev-de:mv:em:standard:xprozess_2.0 | 2026-12-01 | 2.0 ENDFASSUNG AKTUELL ZERTIFIZIERT | XProzess 2.0 version record
https://www.xrepository.de/api/xrepository/urn:xoev-de:mv:em:standard:xprozess_2.0.1 | 2026-12-01 | 2.0.1 ENDFASSUNG AKTUELL NICHT_ZERTIFIZIERT | XProzess 2.0.1 version record
https://www.xrepository.de/api/xrepository/urn:xoev-de:mv:em:standard:xprozess_3.0.0 | 2026-12-01 | 3.0.0 ENTWURF AKTUELL | XProzess 3.0.0 draft version record

Also fetched (version metadata only, same date): xdatenfelder_0.5, xdatenfelder_1.0; xzufi_1.0, 2.0.0, 2.1.0, 2.3.0. Local copies: `/workspace/knowledge/fit-connect/sources/fim/xrepository.de/urn_xoev-de_*.xml`.

### IT-Planungsrat

https://www.it-planungsrat.de/beschluss/beschluss-2016-29 | 2026-12-01 | Beschluss 2016/29, 13.10.2016 | FIM as IT-PLR application from 2017-01-01; LeiKa transferred into FIM-Baustein Leistung
https://www.it-planungsrat.de/beschluss/beschluss-2018-23 | 2026-12-01 | Beschluss 2018/23, 28.06.2018 | Use of FIM methodology for OZG; filling the three Bausteine
https://www.it-planungsrat.de/beschluss/beschluss-2018-24 | 2026-12-01 | Beschluss 2018/24, 28.06.2018 | Binding application of XZuFi in the OZG context; XProzess/XDatenfelder to be finished
https://www.it-planungsrat.de/beschluss/beschluss-2024-38 | 2026-12-01 | Beschluss 2024/38, 19.06.2024 | FITKO to take over FIM-Baustein Leistungen from Sachsen-Anhalt

### docs.fitko.de and FITKO product page (FIM coverage)

https://www.fitko.de/produktmanagement/fim | 2026-12-01 | n/a | Official FITKO product description of the three Bausteine and XZuFi / XDatenfelder / XProzess
https://docs.fitko.de/fim/docs/ | 2026-12-01 | docs “noch in Entwicklung” | FIM documentation entry
https://docs.fitko.de/fim/docs/einstieg/fim_einleitung/ | 2026-12-01 | n/a | Einleitung / Über FIM
https://docs.fitko.de/fim/docs/einstieg/schnelleinstieg/ | 2026-12-01 | n/a | Schnelleinstieg
https://docs.fitko.de/fim/docs/leistungen_neu/intro_leistungen_neu/ | 2026-12-01 | n/a | Baustein Leistungen overview (links to Leistungsschlüssel, Leistungskatalog, XZuFi)
https://docs.fitko.de/fim/docs/leistungen_neu/fachkonzept/intro_fachkonzept/ | 2026-12-01 | n/a | Leistungen Fachkonzept intro
https://docs.fitko.de/fim/docs/leistungen_neu/fachkonzept/leistungsschlüssel/ | 2026-12-01 | n/a (page last-update not relied on as a version) | Current 14-digit Leistungsschlüssel structure (Instanz/LG/LK/VK/VD places)
https://docs.fitko.de/fim/docs/leistungen_neu/fachkonzept/leistungskatalog/ | 2026-12-01 | n/a | Leistungskatalog Fachkonzept page
https://docs.fitko.de/fim/docs/leistungen_neu/technik/xzufi/ | 2026-12-01 | stub, last update 6 March 2025 | XZuFi page — content is only “Beispieltext”
https://docs.fitko.de/fim/docs/leistungen_neu/technik/schulungsumgebung/ | 2026-12-01 | stub, last update 6 March 2025 | Schulungsumgebung page — content is only “Beispieltext”
https://docs.fitko.de/fim/docs/prozesse/einleitung/ | 2026-12-01 | n/a | Baustein Prozesse introduction
https://docs.fitko.de/fim/docs/prozesse/fachkonzept/fachkonzept_einleitung/ | 2026-12-01 | n/a | Prozesse Fachkonzept intro
https://docs.fitko.de/fim/docs/prozesse/technik/sammelrepo/ | 2026-12-01 | SR releases through v1.4; page last update 20 Oct 2025 | Prozesse Sammelrepository: API-Key, certificate, admin role, XProzess 2.0 basis
https://docs.fitko.de/fim/docs/quer/werkzeuge_infrastruktur/ | 2026-12-01 | n/a | Tools and infrastructure index (links to API, portal, Sammelrepo)
https://docs.fitko.de/fim/docs/quer/api/ | 2026-12-01 | last update 14 March 2026 | Short pointer to the public FIM Portal API
https://docs.fitko.de/fim/docs/quer/codelisten/ | 2026-12-01 | n/a | Codelisten in the FIM context
https://docs.fitko.de/fim/docs/quer/leistungszuschnitt/lz_einleitung/ | 2026-12-01 | n/a | Leistungszuschnitt introduction
https://docs.fitko.de/fim/docs/quer/fimportal/fim_portal_overview/ | 2026-12-01 | last update 7 August 2026 | FIM Portal overview (new portal since 2025-02-01)
https://docs.fitko.de/fim/docs/quer/fimportal/fim_portal_sources/ | 2026-12-01 | last update 31 March 2026 | Data sources: XZuFi/LeiKa, PVOG, FRED Classic/FRED3, BOB (NK 60), KATE (NK 99), Prozesse Sammelrepository; XDF3 interface gap as of mid-January 2026
https://docs.fitko.de/fim/docs/quer/fimportal/fim_portal_differences/ | 2026-12-01 | warning dated 07.10.2024; last update 26 April 2026 | Portal vs LeiKa vs Landesredaktion vs Schulsystem; login URL for LeiKa Schulsystem
https://docs.fitko.de/fim/docs/datenfelder/Fachkonzept/Relationen/ | 2026-12-01 | refers to XDatenfelder 3 relations | Relations ABL/ERS/EQU/VKN (XDF3)
https://docs.fitko.de/fim/docs/datenfelder/VB_Einleitung/ | 2026-12-01 | n/a | Datenfelder Verbindliche Bestimmungen / intro
https://docs.fitko.de/fim/docs/zentrale-bundesredaktion/einleitung/ | 2026-12-01 | n/a | Zentrale Bundesredaktion
https://docs.fitko.de/fim/docs/faq/fim_baustein_datenfelder/ | 2026-12-01 | n/a | FAQ Baustein Datenfelder
https://docs.fitko.de/fim-xoev/docs/ | 2026-12-01 | stand May 2023 (on that site) | FIM–XÖV interoperability documentation (includes the example identifier form F60000228V1.2 as an illustration of FIM numeric field names; not used here as a field-name catalog)
https://docs.fitko.de/fim-xoev/docs/terms/fim/ | 2026-12-01 | n/a | Glossary entry for FIM

### Local copies

All successfully fetched files are under `/workspace/knowledge/fit-connect/sources/fim/` (`fimportal.de/`, `xrepository.de/`, `docs.fitko.de/`, `it-planungsrat.de/`, `fitko.de/`). Notes with citations: `/workspace/knowledge/fit-connect/notes/fim.md`.
