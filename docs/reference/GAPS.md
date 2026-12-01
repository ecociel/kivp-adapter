# GAPS: what's missing, ambiguous, contradictory or version-dependent

As of 2026-12-01 (times in Europe/Zurich). Citation format: `[path | URL]`. Paths are relative to the KB root.

## A. Could not be fetched

| URL | Result | Impact |
|---|---|---|
| https://pvog.fitko.net/validator-backend/api/v3/api-docs | **401** Unauthorized | No machine-readable Validator API (Validator 8.15.3 is listed on the PVOG environments page) |
| https://pvog.fitko.net/{service}/api/v3/api-docs/swagger-config | 500 / 404 | None; the api-docs themselves were fetched |
| https://schema.fitko.de/fit-connect/routing-api/latest-v1/…, …/latest-v2/… | **404** | Routing specs fetched by explicit version (1.4.0, 2.1.0) instead. "latest" for routing = 2.1.0 |
| https://www.fitko.de/projektmanagement/fit-connect (linked from the FIT-Connect dashboard) | **404** | Used https://www.fitko.de/produktmanagement/fit-connect instead |
| https://git.fitko.de/fit-connect/fit-connect-tools (Python tools repo linked from the docs dashboard) | **302** (redirect; not in the public group project list) | Probably private or moved. Relevant to the SDK worker |
| xoev.de XSD download URL for XZuFi | **500** | XSD bundle fetched via the XRepository API instead |
| https://anbindung.pvog.cloud-bdc.dataport.de/ (still referenced in sending/get-destination.md, pvog.fitko.de/api/bereitstelldienst, kompass pvog page) | TLS error (curl exit 60) | Legacy PVOG host; current hosts are pvog.fitko.net and stage.pvog.fitko.net |
| https://ssp.id.bund.de/ip?id=kb_search… (BundID/ZBP developer knowledge base, linked from docs.fitko.de/fit-connect/docs/zbp) | 200, but a JavaScript (ServiceNow) shell with no extractable content | **BundID/ZBP developer docs are not in this KB.** Needs a browser or an account |
| https://www.xrepository.de/details/urn:xoev-de:fim:standard:xzufi | 200, SPA shell | Content fetched via the XRepository REST API instead |
| JS-rendered OpenAPI viewers on docs.fitko.de (apis/submission-api etc.) | Spec not embedded in HTML | Specs fetched from schema.fitko.de and git.fitko.de instead |

## B. Contradictions in the primary sources

1. **RSA key length: 3072 vs 4096.**
   - crypto.md sets "asym. Schlüssellänge 3072 Bit" for X.509 certificates. [sources/docs.fitko.de/fit-connect/docs/details/crypto.md | https://docs.fitko.de/fit-connect/docs/details/crypto]
   - encrypt.md requires "mind. 4096 Bit" for the JWK, "gemäß den Vorgaben für kryptographische Verfahren", with code that rejects < 4096. [sources/docs.fitko.de/fit-connect/docs/sending/encrypt.md | https://docs.fitko.de/fit-connect/docs/sending/encrypt]
   - set-validation.md and process-and-acknowledge.md check ≥ 4096, and get-destination.md asks "Länge von 4096 Bit?".
   - The submission-api README's JWE minLength (776/683) assumes 4096-bit keys.
   - **Practical reading:** use 4096. Clarify with FITKO.
2. **Routing API v1 status.**
   - get-destination.md says V1 and V2 "parallel betrieben". [sources/docs.fitko.de/fit-connect/docs/sending/get-destination.md | https://docs.fitko.de/fit-connect/docs/sending/get-destination]
   - Live, v1 returns 404 "Version v1 is not available!" on TEST and PROD [sources/live-probe_2026-12-01.tsv], and the discontinuation table marks 1.x expired (TEST 05.08.2026, PROD 27.10.2026). [sources/docs.fitko.de/fit-connect/docs/development/discontinuation.md]
   - The page's own try-it links still point at `/v1/routes`.
3. **Who signs the DestinationSignature.**
   - get-destination.md says the SSP signs, and the Zustelldienst will in future.
   - abk_routingdienst.md says new signatures have come from the **Zustelldienst since 31.03.2026**. [sources/docs.fitko.de/fit-connect/docs/development/abk_routingdienst.md | https://docs.fitko.de/fit-connect/docs/development/abk_routingdienst]
4. **Sender OAuth scope.**
   - Docs say `send:region:DE` [sources/docs.fitko.de/fit-connect/docs/details/authentication/scopes-sender.md] and the token example shows `send:region:DE01010` [authentication.md].
   - The OpenAPI 3.1.1 spec lists `https://schema.fitko.de/fit-connect/oauth/scopes/send-submissions`. [sources/schema.fitko.de/submission-api_latest-v3.yaml]
   - FITKO also warns that scope names can change without a major release. Mitigation: request tokens without a scope.
5. **Routing API successor.**
   - The v3 migration guide says "Es wird keine Routing-API v 3 geben"; routing went 2.0.0 → 2.1.0. [sources/docs.fitko.de/fit-connect/docs/major-release/fit-connect_3_0/migration_guide_3_0.md]
   - Yet the discontinuation table marks Routing API **2.x** "abgekündigt", ending 05.08.2027 / 08.10.2027 / 27.10.2027.
   - The successor is undocumented: possibly a Routing 3.x, or the Submission API `GET /v3/search-destinations/by-process-message`. **Open question.**
6. **Spec `servers` vs reality.**
   - Submission specs list `https://submission-api-testing.fit-connect.fitko.dev`, which redirects (302) to docs.
   - The Routing 2.1.0 spec lists `/v1/` base paths.
   - The env page is authoritative. [notes/environments.md]
7. **Callbacks in docs vs v3.**
   - details/callbacks.md and receiving/notification.md describe v2-style callbacks, including per-submission callbacks.
   - In v3, Onlinedienste configure callbacks on their C-destination. [migration_guide_3_0.md]
8. **Pickup notification.**
   - receiving/overview.md mentions a 3-day e-mail only.
   - notifications-and-deletion-deadlines.md says e-mails go out after 3 **and 9** days.
   - overview.md says auto-reject after 14 days in `submitted`; the deadlines page says "als nicht zustellbar markiert" after 14 days, then deletion after a further 7.
9. **Leistungsschlüssel enforcement timing.**
   - The v3 migration guide describes strict validation of `publicService.identifier` against the destination in v3.
   - abk_leistungsschluessel.md says enforcement starts **step by step from 05.08.2027**. [sources/docs.fitko.de/fit-connect/docs/development/abk_leistungsschluessel.md]
   - Likely v3 is strict now and v2 is enforced from 2027. Not stated explicitly.
10. **PVOG deprecations vs live spec.**
    - The PVOG blog (2026-06-29) scheduled removal of `/v2/verwaltungsobjekte` (Bereitstelldienst) and several Suchdienst endpoints (`/v2/locations`, `/v3/servicedescriptions/jzufi`, `/v5/servicedescriptions/{ars}/detail`, …) for **November 2026**.
    - On 2026-12-01 the PROD OpenAPI docs still list them, marked deprecated. [sources/pvog.fitko.de/blog/2026/06/29/…/index.md; sources/pvog.fitko.net/*_api-docs.json]
    - Some replacements the blog names (e.g. `/v1/relations/jzufi-2-3`, `/v1/…/{id}/jzufi-2-3`) are themselves marked deprecated in Suchdienst 11.20.0, in favour of `/v2/…/jzufi-2-3`.
    - The blog's release number "9.17.4" also does not match the current Suchdienst version scheme (11.20.0).
11. **OZG "Stand" line.** gesetze-im-internet.de gives the Vollzitat as "zuletzt durch Art. 3 G v. 6.10.2026", but the Stand line says "Zuletzt geändert durch Art. 1 G v. 19.7.2024". The Art. 21 (22.7.2026) change is "dokumentarisch noch nicht abschließend bearbeitet". The OZG text in this KB was therefore cross-checked against the BGBl PDFs (§ 1a(5) ← BGBl. 2026 I Nr. 224 Art. 21; § 13 ← BGBl. 2026 I Nr. 289 Art. 3).
12. **Kompass pages are stale.**
    - kompass …/ozg.md (updated 18 Apr 2024) still cites the 31.12.2022 deadline and pre-2024 § numbering.
    - …/nutzerkonto-bund.md (29 Feb 2024) lists a "Basis" trust level that the current § 3(4) OZG no longer mentions.
    - Do not cite Kompass for current law.
13. **Routing API CHANGELOG is stale.** At tag 2.1.0 its top entry is "[2.0.0] - Unrelease". The submission-api source spec has `info.version: API_VERSION` (filled at build), so the version comes from the git tag or the schema.fitko.de bundle.

## C. Ambiguities and undocumented points

- **Which PVOG interface the Routingdienst queries** (Bereitstelldienst bulk XZuFi vs Suchdienst), and the exact XZuFi element path it reads, are not publicly documented. The mapping in notes/routing-and-pvog.md (Zuständigkeit.leistungID / gebietID / kommunikationssystem{kanal=004, kennung=DestinationSignature, kennungzusatz=DestinationID}) is an **inference** from the XSD and code list.
- **DVDV's current role.**
  - The 2022 technical report (step 1b) and the XZuFi code-list text say the Zustelldienst writes technical parameters to the DVDV and routing reads them.
  - Routing v2 no longer returns technical parameters; senders use the Submission API.
  - The current FAQ (§2.4) still says the DVDV is connected via its own microservice with a separate data store, fed automatically, and that no DVDV Eintragungskonzept is needed. [sources/docs.fitko.de/fit-connect/docs/faq.md]
  - Whether routing v2 still reads the DVDV is undocumented.
- **Linie6Plus only.** Maintenance instructions for entering the DestinationSignature exist only for Linie6Plus Infodienste (BB, HE, MV, NI, RP, SH, SL, ST, TH). Other Länder/Redaktionssysteme (e.g. BW, BY, BE, HB, HH, NW, SN, federal) are "Weitere Redaktionssysteme" with no concept published. [sources/docs.fitko.de/fit-connect/docs/organisation-tasks/routing.md]
- **Reply encryption key in v3.** C-destinations carry no public keys, so the reply's encryption key appears to travel in the submission metadata (reply-channel dataset). This was not fully verified against metadata schema 3.0.0.
- **IT.Niedersachsen hosts.** The env page mentions productive environments under `niedersachsen.de` operated by IT.Niedersachsen, but lists no hostnames.
- **Destination type B** (Wirtschafts-Zustellpunkt) is in the v3 enum but "noch nicht verfügbar".
- **OZG § 6 ordinance.** The standards ordinance due by the end of 2026 (*computed* from § 6(1)) was not located. Whether it names FIT-Connect or XZuFi is unknown.
- **Deadlines computed from statute wording** (§ 1a(1) end-2029, § 1a(2) from 01.01.2029, § 6(1) end-2026) are arithmetic from the promulgation date 23.07.2024, not stated dates.

## D. Version-dependent facts (re-check before relying on them)

- **Submission API v3:** PROD served **3.0.0** while TEST/STAGE served **3.1.1** on 2026-12-01. Docs and specs describe 3.1.1, and the docs portal "spiegelt die Versionen der Testumgebung wider". Features added in 3.1.x may not be on PROD yet; the 3.0.0→3.1.1 diff was not analysed.
- **API generations:**
  - v2 APIs (Submission 2.0.0, Destination 2.3.0, Routing 2.1.0) are deprecated, ending 05.08.2027 (TEST), 08.10.2027 (STAGE) and 27.10.2027 (PROD).
  - v1 is gone.
  - Metadata schema 1.x expired; metadata 3.0.0 belongs to v3.
- **Enforcement dates:**
  - DestinationSignature check becomes mandatory "bis zum 05.08.2027".
  - Leistungsschlüssel enforcement from 05.08.2027 (TEST) → 27.10.2027 (PROD).
- **PVOG versions:** Suchdienst 11.20.0, Sammlerdienst 7.21.1, Bereitstelldienst 6.23.0, Validator 8.15.3. Removals happen quarterly (Feb/May/Aug/Nov).
- **XZuFi:** 2.3.1 (PVOG processes 2.3.1 data). Code list kommunikationssystemtyp version 2, which fixed swapped Kennung/Kennungszusatz for code 004. Older data may carry the swapped values.
- **Zustelldienst JWKS** keys rotate. TEST listed 2 signing keys on 2026-12-01.

## E. Needs test-environment access (SSP account / credentials) to verify

None of these were attempted, because there are no credentials and none are allowed in this KB.

- The OAuth token response, actual granted scopes, and the 30-minute token lifetime.
- Creating a destination (type A) and reading the auto-created C-destination of a sender client. The `fromDestinationId` behaviour, including v2 inference of the C-destination.
- End-to-end submission on v3 (announce → upload → submit → `accept`/`reject` SET), including the strict `publicService.identifier` check and the 409 conflict case on events.
- `GET /v3/limits/{from}/{to}`. Documented as unauthenticated; not probed because real IDs are needed.
- Callback delivery and HMAC verification, the HEAD reachability check, and retry behaviour.
- TEST routing returning SSP-derived routes (`origin` field), and how a DestinationSignature issued by the Zustelldienst (iss) looks after 31.03.2026.
- Rate limits (429/RateLimit-Reset) and bot-detection rules beyond the User-Agent.
- Reply flow (Rückkanal) on v3, including where the reply encryption key comes from.
- PVOG Bereitstelldienst access (OAuth2 against https://pvog.fitko.net/auth/realms/pvog) and the Validator API (401).
- BundID/ZBP integration docs (behind the ssp.id.bund.de JS portal). ZBP integration also needs BPKI keys/certificates.
