# Interim source manifest (2026-12-01)

This is an **interim** manifest written 2026-12-01 for the initial repository scaffold. It will be replaced by the full knowledge-base manifest once that file is finished. It lists only the OpenAPI / JSON Schema files included under `docs/reference/openapi/` in this commit, plus SDK-landscape source rows.

Fetch dates are 2026-12-01 (Europe/Zurich). Exact fetch URLs were not recorded in `fetch_log.tsv` for these binary/spec downloads. URLs below are official published locations documented in FITKO sources already in the knowledge base (schema `$id`, git.fitko.de CI / `AGENTS.md`, or the FIM Portal Swagger UI). Where that evidence is missing, the URL is marked **URL to be confirmed** rather than guessed.

| repo path | original URL | fetch date | version | covers |
| --- | --- | --- | --- | --- |
| docs/reference/openapi/fit-connect/destination-api_latest-v1.yaml | https://schema.fitko.de/fit-connect/destination-api/latest-v1/destination-api.yaml | 2026-12-01 | 1.12.0 | FIT-Connect Destination API V1 (manage destinations, keys, limits; OpenAPI 3.1.0) |
| docs/reference/openapi/fit-connect/destination-api_latest-v2.yaml | https://schema.fitko.de/fit-connect/destination-api/latest-v2/destination-api.yaml | 2026-12-01 | 2.3.0 | FIT-Connect Destination API V2 (OpenAPI 3.1.0) |
| docs/reference/openapi/fit-connect/destination-api_latest-v3.yaml | https://schema.fitko.de/fit-connect/destination-api/latest-v3/destination-api.yaml | 2026-12-01 | 3.1.0 | FIT-Connect Destination API V3 (OpenAPI 3.1.0) |
| docs/reference/openapi/fit-connect/submission-api_latest-v1.yaml | https://schema.fitko.de/fit-connect/submission-api/latest-v1/submission-api.yaml | 2026-12-01 | 1.14.0 | FIT-Connect Submission API V1 (send/receive submissions and replies; OpenAPI 3.1.0) |
| docs/reference/openapi/fit-connect/submission-api_latest-v2.yaml | https://schema.fitko.de/fit-connect/submission-api/latest-v2/submission-api.yaml | 2026-12-01 | 2.0.0 | FIT-Connect Submission API V2 (OpenAPI 3.1.0) |
| docs/reference/openapi/fit-connect/submission-api_latest-v3.yaml | https://schema.fitko.de/fit-connect/submission-api/latest-v3/submission-api.yaml | 2026-12-01 | 3.1.1 | FIT-Connect Submission API V3 (OpenAPI 3.1.0) |
| docs/reference/openapi/fit-connect/submission-api_latest-pu-v2.yaml | URL to be confirmed | 2026-12-01 | 2.0.0-pu | Submission API V2 public-usage variant (`info.version` 2.0.0-pu); official schema.fitko.de path not recorded in the fetch log or FITKO CI/AGENTS sources checked |
| docs/reference/openapi/fit-connect/routing-api_1.4.0.yaml | https://schema.fitko.de/fit-connect/routing-api/1.4.0/routing-api.yaml | 2026-12-01 | 1.4.0 | FIT-Connect Routing API 1.4.0 (routes, areas, info; OpenAPI 3.0.0) |
| docs/reference/openapi/fit-connect/routing-api_2.1.0.yaml | https://schema.fitko.de/fit-connect/routing-api/2.1.0/routing-api.yaml | 2026-12-01 | 2.1.0 | FIT-Connect Routing API 2.1.0 (OpenAPI 3.0.0) |
| docs/reference/openapi/fit-connect/metadata_latest.schema.json | https://schema.fitko.de/fit-connect/metadata/latest/metadata.schema.json | 2026-12-01 | latest (JSON Schema `$id`; no OpenAPI `info.version`) | FIT-Connect submission metadata JSON Schema (draft 2020-12) |
| docs/reference/openapi/pvog/bereitstelldienst_api-docs.json | URL to be confirmed | 2026-12-01 | 6.23.0 | PVOG Bereitstelldienst REST-API (OpenAPI 3.1.0). Swagger UI is documented at https://pvog.fitko.net/bereitstelldienst/api/swagger-ui/index.html; the exact api-docs fetch URL was not in the fetch log |
| docs/reference/openapi/pvog/sammlerdienst_api-docs.json | URL to be confirmed | 2026-12-01 | 7.21.1 | PVOG Sammlerdienst REST-API (OpenAPI 3.1.0). Swagger UI documented at https://pvog.fitko.net/sammlerdienst/api/swagger-ui/index.html |
| docs/reference/openapi/pvog/suchdienst_api-docs.json | URL to be confirmed | 2026-12-01 | 11.20.0 | PVOG Suchdienst REST-API (OpenAPI 3.1.0). Swagger UI documented at https://pvog.fitko.net/suchdienst/api/swagger-ui/index.html |
| docs/reference/openapi/fim/openapi.json | https://fimportal.de/openapi.json | 2026-12-01 | 0.26.9 | FIM Portal API (OpenAPI 3.1.0); path taken from the FIM Portal Swagger UI (`docs.html` loads `/openapi.json`) |

## SDK sources

Rows copied from the knowledge-base file `MANIFEST-sdk-rows.md` (SDK-landscape research, fetch date 2026-12-01). Columns in this section follow that file: URL | fetch date | version/commit | covers.

Append-only source register for the SDK-landscape research. **Do not merge this into `MANIFEST.md` here**; another worker owns that file. Columns: URL | fetch date | version/commit | covers.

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
