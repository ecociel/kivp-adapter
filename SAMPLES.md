# FIM Stammdatenschema samples

Fetched 2026-12-01 (Europe/Zurich) from the public FIM Portal API at https://fimportal.de (OpenAPI 0.26.9).
Each row is one downloaded Stammdatenschema. Field/group/depth counts are computed from `xdf.xml` by `samples/tools/profile_schemas.py` (via `parse_xdf.py`); they are not guessed.

Selection criteria and the full candidate list live in `samples/tools/selection.json`. The catalog dump used to choose them is `samples/_work/schema-catalog.json` (`GET /api/v1/schemas?is_latest=true`, 1384 latest schemas).

Source URL is the XDatenfelder download: `https://fimportal.de/api/v1/schemas/{S-ID}/{version}/xdf`.

| S-ID | version | name | Leistungsschlüssel | Nummernkreis owner | XDF | fields | groups | max depth | source URL | fetch date |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |
| S00000000094 | 1.2.0 | Benachrichtigung über die Beschäftigung einer schwangeren oder stillenden Frau | — | 00000 (00 — Bundesredaktion) | 3.0.0 | 29 | 13 | 5 | https://fimportal.de/api/v1/schemas/S00000000094/1.2.0/xdf | 2026-12-01 |
| S00000000138 | 1.2.0 | Antrag Ausstellung Schwerbehindertenausweises | — | 00000 (00 — Bundesredaktion) | 3.0.0 | 18 | 4 | 3 | https://fimportal.de/api/v1/schemas/S00000000138/1.2.0/xdf | 2026-12-01 |
| S00000000140 | 1.4.0 | Verpflichtungserklärung Aufenthaltserlaubnis | — | 00000 (00 — Bundesredaktion) | 3.0.0 | 42 | 21 | 5 | https://fimportal.de/api/v1/schemas/S00000000140/1.4.0/xdf | 2026-12-01 |
| S00000000159 | 2.1.0 | Erstantrag Wohngeld Mietzuschuss | — | 00000 (00 — Bundesredaktion) | 3.0.0 | 170 | 106 | 10 | https://fimportal.de/api/v1/schemas/S00000000159/2.1.0/xdf | 2026-12-01 |
| S00000000201 | 1.2.0 | Antrag Fahrerlaubnis Erweiterung | — | 00000 (00 — Bundesredaktion) | 3.0.0 | 37 | 4 | 3 | https://fimportal.de/api/v1/schemas/S00000000201/1.2.0/xdf | 2026-12-01 |
| S00000000258 | 1.2.0 | Antrag Ausstellung mehrsprachiger Auszug Sterberegister | — | 00000 (00 — Bundesredaktion) | 3.0.0 | 35 | 20 | 6 | https://fimportal.de/api/v1/schemas/S00000000258/1.2.0/xdf | 2026-12-01 |
| S00000000312 | 1.2.0 | Anzeige Meldung Reisepass | — | 00000 (00 — Bundesredaktion) | 3.0.0 | 36 | 18 | 6 | https://fimportal.de/api/v1/schemas/S00000000312/1.2.0/xdf | 2026-12-01 |
| S00000000313 | 1.2.0 | Anzeige Meldung Kinderreisepass | — | 00000 (00 — Bundesredaktion) | 3.0.0 | 36 | 18 | 6 | https://fimportal.de/api/v1/schemas/S00000000313/1.2.0/xdf | 2026-12-01 |
| S00000113 | 1.0 | Antrag Unterhaltsvorschuss | — | 00000 (00 — Bundesredaktion) | 2.0 | 156 | 94 | 8 | https://fimportal.de/api/v1/schemas/S00000113/1.0/xdf | 2026-12-01 |
| S00000123 | 1.1 | Antrag Leistungen zur Sicherung des Lebensunterhalts | — | 00000 (00 — Bundesredaktion) | 2.0 | 256 | 149 | 8 | https://fimportal.de/api/v1/schemas/S00000123/1.1/xdf | 2026-12-01 |
| S00000124 | 1.2 | Antrag Fahrerlaubnis Erteilung (erstmalig) | — | 00000 (00 — Bundesredaktion) | 2.0 | 42 | 5 | 3 | https://fimportal.de/api/v1/schemas/S00000124/1.2/xdf | 2026-12-01 |
| S00000138 | 1.0 | Antrag auf Ausstellung eines Schwerbehindertenausweises | — | 00000 (00 — Bundesredaktion) | 2.0 | 18 | 4 | 3 | https://fimportal.de/api/v1/schemas/S00000138/1.0/xdf | 2026-12-01 |
| S00000159 | 1.4 | Wohngeld Mietzuschuss - Erstantrag | — | 00000 (00 — Bundesredaktion) | 2.0 | 173 | 107 | 10 | https://fimportal.de/api/v1/schemas/S00000159/1.4/xdf | 2026-12-01 |
| S00000196 | 1.0 | Hilfe zum Lebensunterhalt Bewilligung | — | 00000 (00 — Bundesredaktion) | 2.0 | 121 | 54 | 8 | https://fimportal.de/api/v1/schemas/S00000196/1.0/xdf | 2026-12-01 |
| S00000219 | 1.0 | Antrag Gleichwertigkeit ausländischer Berufsqualifikationen zulassungspflichtiges Handwerk (Meisterprüfung) Feststellung | — | 00000 (00 — Bundesredaktion) | 2.0 | 31 | 10 | 5 | https://fimportal.de/api/v1/schemas/S00000219/1.0/xdf | 2026-12-01 |
| S00000225 | 1.1 | Beschleunigtes Fachkräfteverfahren zur Erlangung einer Aufenthaltserlaubnis Bewilligung | 99010021017000 | 00000 (00 — Bundesredaktion) | 2.0 | 26 | 11 | 5 | https://fimportal.de/api/v1/schemas/S00000225/1.1/xdf | 2026-12-01 |
| S00000311 | 1.0 | Anzeige Meldung Personalausweis | 99008001014000, 99008001014001, 99008001014002, 99008001014003 | 00000 (00 — Bundesredaktion) | 2.0 | 36 | 18 | 6 | https://fimportal.de/api/v1/schemas/S00000311/1.0/xdf | 2026-12-01 |
| S01000000010 | 1.0.0 | Anzeige des Betriebs einer Röntgeneinrichtung oder der wesentlichen Änderung des Betriebs Entgegennahme | — | 01000 (01 — Landesredaktion Schleswig-Holstein) | 3.0.0 | 46 | 40 | 5 | https://fimportal.de/api/v1/schemas/S01000000010/1.0.0/xdf | 2026-12-01 |
| S01000000096 | 1.0.0 | Anzeige gemeinnütziger und gewerblicher Abfallsammlungen | — | 01000 (01 — Landesredaktion Schleswig-Holstein) | 3.0.0 | 113 | 50 | 6 | https://fimportal.de/api/v1/schemas/S01000000096/1.0.0/xdf | 2026-12-01 |
| S02000000030 | 2.0.0 | Antrag Erteilung Zustimmung Kündigung schwerbehinderter Menschen | 99015005001000 | 02000 (02 — Landesredaktion Hamburg) | 3.0.0 | 117 | 57 | 7 | https://fimportal.de/api/v1/schemas/S02000000030/2.0.0/xdf | 2026-12-01 |
| S02000000112 | 1.0.0 | Antrag Erlaubnis Erteilung zum gemeinschaftlichen Eigenanbau und Weitergabe von Cannabis in Anbauvereinigungen | — | 02000 (02 — Landesredaktion Hamburg) | 3.0.0 | 30 | 12 | 4 | https://fimportal.de/api/v1/schemas/S02000000112/1.0.0/xdf | 2026-12-01 |
| S03000000853 | 1.0.0 | Auszahlungsantrag für Zuwendungen nach dem Zuwendungsrecht | — | 03000 (03 — Landesredaktion Niedersachsen) | 3.0.0 | 49 | 13 | 4 | https://fimportal.de/api/v1/schemas/S03000000853/1.0.0/xdf | 2026-12-01 |
| S03000328 | 1.0 | Antrag auf Hilfe zur Pflege (FIM-Bundesstammdatenschema) | 99107014017000 | 03000 (03 — Landesredaktion Niedersachsen) | 2.0 | 98 | 37 | 7 | https://fimportal.de/api/v1/schemas/S03000328/1.0/xdf | 2026-12-01 |
| S03000337 | 1.0 | Anmeldung einer Bestattung inkl. Nachweise (FIM-Stammdatenschema) | 99101002058000 | 03000 (03 — Landesredaktion Niedersachsen) | 2.0 | 42 | 21 | 6 | https://fimportal.de/api/v1/schemas/S03000337/1.0/xdf | 2026-12-01 |
| S03000364 | 1.0 | Anzeige eines Sterbefalls (FIM-Bundesstammdatenschema) | 99101011000000 | 03000 (03 — Landesredaktion Niedersachsen) | 2.0 | 68 | 33 | 6 | https://fimportal.de/api/v1/schemas/S03000364/1.0/xdf | 2026-12-01 |
| S05000001296 | 3.2.0 | Anzeige der Gewerbeanmeldung | — | 05000 (05 — Landesredaktion Nordrhein-Westfalen) | 3.0.0 | 81 | 36 | 7 | https://fimportal.de/api/v1/schemas/S05000001296/3.2.0/xdf | 2026-12-01 |
| S05000001297 | 2.2.0 | Anzeige der Gewerbeummeldung | — | 05000 (05 — Landesredaktion Nordrhein-Westfalen) | 3.0.0 | 87 | 39 | 7 | https://fimportal.de/api/v1/schemas/S05000001297/2.2.0/xdf | 2026-12-01 |
| S05000001307 | 1.0.0 | Antrag auf Erlaubnis für Immobilienmakler, Darlehensvermittler, Bauträger, Baubetreuer und Wohnimmobilienverwalter | — | 05000 (05 — Landesredaktion Nordrhein-Westfalen) | 3.0.0 | 83 | 51 | 11 | https://fimportal.de/api/v1/schemas/S05000001307/1.0.0/xdf | 2026-12-01 |
| S05000049 | 1.1 | Antrag auf Kindertagesbetreuung | 99041004034000, 99071005080000, 99071007002000, 99071007068000, 99107007010000, 99107007149000 | 05000 (05 — Landesredaktion Nordrhein-Westfalen) | 2.0 | 125 | 23 | 4 | https://fimportal.de/api/v1/schemas/S05000049/1.1/xdf | 2026-12-01 |
| S05000058 | 1.0 | Antrag auf Erteilung / Verlängerung Bewohnerparkausweis | 99108001001000, 99108001020000 | 05000 (05 — Landesredaktion Nordrhein-Westfalen) | 2.0 | 31 | 8 | 3 | https://fimportal.de/api/v1/schemas/S05000058/1.0/xdf | 2026-12-01 |
| S05000069 | 1.0 | Ermäßigung / Befreiung von der Hundesteuer | 99102013010000, 99102013149000 | 05000 (05 — Landesredaktion Nordrhein-Westfalen) | 2.0 | 22 | 11 | 4 | https://fimportal.de/api/v1/schemas/S05000069/1.0/xdf | 2026-12-01 |
| S05000073 | 1.1 | Antrag planungsrechtliche Auskunft | 99012011023000 | 05000 (05 — Landesredaktion Nordrhein-Westfalen) | 2.0 | 37 | 16 | 5 | https://fimportal.de/api/v1/schemas/S05000073/1.1/xdf | 2026-12-01 |
| S05000078 | 1.0 | OZG-RDS_Umtausch einer deutschen Fahrerlaubnis in einen EU-Kartenführerschein, die bis zum 18.01.2013 erteilt wurden oder wegen Änderungen der bisherigen Angaben | — | 05000 (05 — Landesredaktion Nordrhein-Westfalen) | 2.0 | 53 | 16 | 5 | https://fimportal.de/api/v1/schemas/S05000078/1.0/xdf | 2026-12-01 |
| S05000080 | 1.0 | Baugenehmigung Erteilung § 65 BauO NRW 2018 | 99012008001000 | 05000 (05 — Landesredaktion Nordrhein-Westfalen) | 2.0 | 241 | 80 | 6 | https://fimportal.de/api/v1/schemas/S05000080/1.0/xdf | 2026-12-01 |
| S05000083 | 1.0 | Baugenehmigung Erteilung im vereinfachten Baugenehmigungsverfahren  § 64 BauO NRW 2018 | 99012008001001 | 05000 (05 — Landesredaktion Nordrhein-Westfalen) | 2.0 | 245 | 80 | 6 | https://fimportal.de/api/v1/schemas/S05000083/1.0/xdf | 2026-12-01 |
| S05000104 | 1.0 | Bauvorbescheid Erteilung | 99012008001000, 99012010001000 | 05000 (05 — Landesredaktion Nordrhein-Westfalen) | 2.0 | 241 | 80 | 6 | https://fimportal.de/api/v1/schemas/S05000104/1.0/xdf | 2026-12-01 |
| S06000178 | 0.4 | SDS - Antrag Führerschein Ausstellung | — | 06000 (06 — Landesredaktion Hessen) | 2.0 | 50 | 12 | 4 | https://fimportal.de/api/v1/schemas/S06000178/0.4/xdf | 2026-12-01 |
| S06000358 | 1.0 | Einbuergerung | — | 06000 (06 — Landesredaktion Hessen) | 2.0 | 161 | 59 | 6 | https://fimportal.de/api/v1/schemas/S06000358/1.0/xdf | 2026-12-01 |
| S07000000219 | 1.2.0 | Antrag auf Eintragung in einen Jagdschein | — | 07000 (07 — Landesredaktion Rheinland-Pfalz) | 3.0.0 | 32 | 13 | 5 | https://fimportal.de/api/v1/schemas/S07000000219/1.2.0/xdf | 2026-12-01 |
| S07000020 | 1.1 | Einleiten von Abwasser in öffentliche Abwasseranlagen Zulassung vorzeitiger Beginn | — | 07000 (07 — Landesredaktion Rheinland-Pfalz) | 2.0 | 26 | 15 | 6 | https://fimportal.de/api/v1/schemas/S07000020/1.1/xdf | 2026-12-01 |
| S07000107 | 1.0 | Antrag auf Bergbau Bewilligung - erstmalig | — | 07000 (07 — Landesredaktion Rheinland-Pfalz) | 2.0 | 61 | 27 | 6 | https://fimportal.de/api/v1/schemas/S07000107/1.0/xdf | 2026-12-01 |
| S07000117 | 1.0 | Wasserbuch Bereitstellung | — | 07000 (07 — Landesredaktion Rheinland-Pfalz) | 2.0 | 21 | 12 | 6 | https://fimportal.de/api/v1/schemas/S07000117/1.0/xdf | 2026-12-01 |
| S12000007 | 1.0 | Antrag auf Ausbildungsduldung nach § 60c AufenthG | — | 12000 (12 — Landesredaktion Brandenburg) | 2.0 | 32 | 13 | 5 | https://fimportal.de/api/v1/schemas/S12000007/1.0/xdf | 2026-12-01 |
| S13000061 | 4.2 | Vorlage Genehmigungsfreistellung Errichtung einer Anlage | 99012100101000 | 13000 (13 — Landesredaktion Mecklenburg-Vorpommern) | 2.0 | 66 | 40 | 7 | https://fimportal.de/api/v1/schemas/S13000061/4.2/xdf | 2026-12-01 |
| S13000183 | 3.0 | Abmeldung Wohnsitz Anzeige | — | 13000 (13 — Landesredaktion Mecklenburg-Vorpommern) | 2.0 | 35 | 21 | 7 | https://fimportal.de/api/v1/schemas/S13000183/3.0/xdf | 2026-12-01 |
| S13000247 | 1.0 | Anmeldung Wohnsitz Anzeige | — | 13000 (13 — Landesredaktion Mecklenburg-Vorpommern) | 2.0 | 61 | 29 | 5 | https://fimportal.de/api/v1/schemas/S13000247/1.0/xdf | 2026-12-01 |
| S13000267 | 3.0 | Baubeginnsanzeige | 99012081261000 | 13000 (13 — Landesredaktion Mecklenburg-Vorpommern) | 2.0 | 49 | 28 | 7 | https://fimportal.de/api/v1/schemas/S13000267/3.0/xdf | 2026-12-01 |
| S17000305 | 2.1 | Antrag zur Verrechnung der Wasserentnahme | — | 17000 (17 — Virtuelle Landesredaktion (Bottom-Up)) | 2.0 | 43 | 20 | 6 | https://fimportal.de/api/v1/schemas/S17000305/2.1/xdf | 2026-12-01 |
| S17000391 | 1.2 | Förderabgabe für Bergbautätigkeiten (Rheinland-Pfalz) | — | 17000 (17 — Virtuelle Landesredaktion (Bottom-Up)) | 2.0 | 34 | 21 | 6 | https://fimportal.de/api/v1/schemas/S17000391/1.2/xdf | 2026-12-01 |
| S60000011 | 2.2 | BOB | — | 60000 (60 — FIM-Bausteine / BOB) | 2.0 | 122 | 101 | 11 | https://fimportal.de/api/v1/schemas/S60000011/2.2/xdf | 2026-12-01 |

## Notes on columns

- **Leistungsschlüssel:** taken from Dokumentsteckbrief → Prozesse (`prozesse[].id` when it is a 14-digit key) and from 14-digit tokens in the XDF XML that are explicitly labelled LeiKa-Nr. / Leistungsschlüssel (e.g. in `beschreibung`). Empty means no such link was present in those public sources. Unlabelled 14-digit tokens, if any, are not put in this column; see PROFILE.md.
- **Nummernkreis owner:** the five-digit `nummernkreis` from the API, with the two-digit Hauptnummernkreis decoded from the 2019 Fachkonzept table (notes/fim.md). XDF3 Unternummernkreis is the remaining three digits.
- **fields / groups:** unique F-IDs / G-IDs (id+version) appearing in the schema tree. **max depth:** deepest `struktur` nesting, where the Stammdatenschema itself is depth 1 (its direct children sit at depth 1).

## JSON Schema and fetch issues

| S-ID | version | schema.json | source | errors |
| --- | --- | --- | --- | --- |
| S00000000094 | 1.2.0 | yes (9503 B) | portal-immutable-url | — |
| S00000000138 | 1.2.0 | yes (5633 B) | portal-immutable-url | — |
| S00000000140 | 1.4.0 | yes (16396 B) | portal-immutable-url | — |
| S00000000159 | 2.1.0 | no | not-offered | POST converter -> 400: {"detail":"Cannot find code list 'urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staat' in XRepository"} |
| S00000000201 | 1.2.0 | yes (8836 B) | portal-immutable-url | — |
| S00000000258 | 1.2.0 | yes (12745 B) | portal-immutable-url | — |
| S00000000312 | 1.2.0 | yes (11294 B) | portal-immutable-url | — |
| S00000000313 | 1.2.0 | yes (11300 B) | portal-immutable-url | — |
| S00000113 | 1.0 | yes (50101 B) | portal-immutable-url | — |
| S00000123 | 1.1 | no | not-offered | POST converter -> 400: {"detail":"Missing code lists: ['urn:de:fim:codeliste:eheliches-kind_2021-06-23', 'urn:de:fim:codeliste:heizungsart_2019-04-03', 'urn:de:fim:codeliste:einnahmenartwohngeld_2020-10-08', 'urn:de:fim:codeliste:einforderu… |
| S00000124 | 1.2 | yes (9182 B) | portal-immutable-url | — |
| S00000138 | 1.0 | yes (5203 B) | portal-immutable-url | — |
| S00000159 | 1.4 | yes (51622 B) | portal-immutable-url | — |
| S00000196 | 1.0 | yes (35884 B) | portal-immutable-url | — |
| S00000219 | 1.0 | yes (11787 B) | portal-immutable-url | — |
| S00000225 | 1.1 | yes (7828 B) | portal-immutable-url | — |
| S00000311 | 1.0 | yes (10180 B) | portal-immutable-url | — |
| S01000000010 | 1.0.0 | yes (20810 B) | portal-immutable-url | — |
| S01000000096 | 1.0.0 | no | not-offered | POST converter -> 400: {"detail":"Missing code list information for select field 'F01000001686V0.1.0'"} |
| S02000000030 | 2.0.0 | yes (39057 B) | portal-immutable-url | — |
| S02000000112 | 1.0.0 | yes (10295 B) | portal-immutable-url | — |
| S03000000853 | 1.0.0 | yes (12180 B) | portal-immutable-url | — |
| S03000328 | 1.0 | yes (25085 B) | portal-immutable-url | — |
| S03000337 | 1.0 | yes (12253 B) | portal-immutable-url | — |
| S03000364 | 1.0 | no | not-offered | POST converter -> 400: {"detail":"Missing code lists: ['urn:de:fim:codeliste:anzeigestellendeperson_2022-06-09', 'urn:xpersonenstand:schluesseltabelle:geschlecht_3', 'urn:de:fim:codeliste:uhrzeitangabegenau_2022-08-02', 'urn:de:fim:codelist… |
| S05000001296 | 3.2.0 | no | not-offered | POST converter -> 413 Request Entity Too Large (XDF body exceeded the portal nginx limit) |
| S05000001297 | 2.2.0 | no | not-offered | POST converter -> 413 Request Entity Too Large (XDF body exceeded the portal nginx limit) |
| S05000001307 | 1.0.0 | no | not-offered | POST converter -> 413 Request Entity Too Large (XDF body exceeded the portal nginx limit) |
| S05000049 | 1.1 | no | not-offered | POST converter -> 400: {"detail":"Missing code lists: ['Art der Kinderbetreuung_0.1', 'urn:xpersonenstand:schluesseltabelle:geschlecht_3', 'urn:de:fim:codeliste:wochentage_2021-03-18', 'Besuch Kindertagesstätte/Schule_0.1', 'Leistungsbezug_… |
| S05000058 | 1.0 | yes (8731 B) | portal-immutable-url | — |
| S05000069 | 1.0 | yes (5490 B) | portal-immutable-url | — |
| S05000073 | 1.1 | yes (9937 B) | portal-immutable-url | — |
| S05000078 | 1.0 | yes (14964 B) | portal-immutable-url | — |
| S05000080 | 1.0 | yes (57382 B) | portal-immutable-url | — |
| S05000083 | 1.0 | yes (58085 B) | portal-immutable-url | — |
| S05000104 | 1.0 | yes (57361 B) | portal-immutable-url | — |
| S06000178 | 0.4 | yes (11682 B) | portal-immutable-url | — |
| S06000358 | 1.0 | no | not-offered | POST converter -> 400: {"detail":"Missing code lists: ['urn:de:fim:codeliste:HDAnmeldung_2024-08-06', 'urn:xpersonenstand:schluesseltabelle:geschlecht_3', 'urn:xoev-de:hzd:xunternehmen_1.0', 'urn:de:bund:destatis:bevoelkerungsstatistik:schl… |
| S07000000219 | 1.2.0 | yes (20282 B) | portal-immutable-url | — |
| S07000020 | 1.1 | yes (8461 B) | portal-immutable-url | — |
| S07000107 | 1.0 | yes (16962 B) | portal-immutable-url | — |
| S07000117 | 1.0 | yes (6837 B) | portal-immutable-url | — |
| S12000007 | 1.0 | yes (11906 B) | portal-immutable-url | — |
| S13000061 | 4.2 | yes (24379 B) | portal-immutable-url | — |
| S13000183 | 3.0 | yes (15774 B) | portal-immutable-url | — |
| S13000247 | 1.0 | yes (19202 B) | portal-immutable-url | — |
| S13000267 | 3.0 | yes (16798 B) | portal-immutable-url | — |
| S17000305 | 2.1 | yes (11829 B) | portal-immutable-url | — |
| S17000391 | 1.2 | yes (11339 B) | portal-immutable-url | — |
| S60000011 | 2.2 | yes (74476 B) | portal-immutable-url | — |

## FIT-Connect metadata schema examples (reference, not FIM samples)

Copied under `samples/fit-connect-metadata-schema/` from `sources/git.fitko.de/metadata-schema@5e5d98cae313/`.
These are Antragsmetadaten JSON Schemas and example payloads (including templates named kindergeld, ummeldung, schwerbehindertenausweis). They are not Stammdatenschemata and are not counted in the 50.

