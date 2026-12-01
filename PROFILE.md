# Profile of the FIM Stammdatenschema sample set

Computed 2026-12-01 14:41 (Europe/Zurich) by `samples/tools/profile_schemas.py` from the downloaded `xdf.xml` files under `samples/fim-schemas/`.
Every identifier and name below appears in those files or in the accompanying `meta.json` (API). No field names were invented.

Parsed schemas: **50** of 50 selected.

## Coverage of this set

- XDF 2.0: 33; XDF 3.0.0: 17
- Hauptnummernkreis: 00 (Bundesredaktion)=17, 01 (Landesredaktion Schleswig-Holstein)=2, 02 (Landesredaktion Hamburg)=2, 03 (Landesredaktion Niedersachsen)=4, 05 (Landesredaktion Nordrhein-Westfalen)=11, 06 (Landesredaktion Hessen)=2, 07 (Landesredaktion Rheinland-Pfalz)=4, 12 (Landesredaktion Brandenburg)=1, 13 (Landesredaktion Mecklenburg-Vorpommern)=4, 17 (Virtuelle Landesredaktion (Bottom-Up))=2, 60 (FIM-Bausteine / BOB)=1
- Field-count range: 18 (S00000000138 Antrag Ausstellung Schwerbehindertenausweises) … 256 (S00000123 Antrag Leistungen zur Sicherung des Lebensunterhalts)
- Median field count: 49
- Smallest 5: 18 S00000000138 (Antrag Ausstellung Schwerbehindertenausweises); 18 S00000138 (Antrag auf Ausstellung eines Schwerbehindertenausweises); 21 S07000117 (Wasserbuch Bereitstellung); 22 S05000069 (Ermäßigung / Befreiung von der Hundesteuer); 26 S00000225 (Beschleunigtes Fachkräfteverfahren zur Erlangung einer Aufenthaltserlaubnis Bewilligung)
- Largest 5: 173 S00000159 (Wohngeld Mietzuschuss - Erstantrag); 241 S05000080 (Baugenehmigung Erteilung § 65 BauO NRW 2018); 241 S05000104 (Bauvorbescheid Erteilung); 245 S05000083 (Baugenehmigung Erteilung im vereinfachten Baugenehmigungsverfahren  § 64 BauO NRW 2018); 256 S00000123 (Antrag Leistungen zur Sicherung des Lebensunterhalts)

## Data types used (`datentyp`)

Counts are unique fields per schema, then summed / in how many schemas the type appears.

| datentyp | unique fields (sum) | schemas | of which in XDF2 fields | of which in XDF3 fields |
| --- | ---: | ---: | ---: | ---: |
| `text` | 2368 | 50/50 | 1716 | 652 |
| `bool` | 557 | 42/50 | 409 | 148 |
| `file` | 291 | 44/50 | 221 | 70 |
| `num_int` | 190 | 45/50 | 129 | 61 |
| `date` | 167 | 37/50 | 116 | 51 |
| `num_currency` | 140 | 17/50 | 101 | 39 |
| `num` | 123 | 18/50 | 113 | 10 |
| `obj` | 20 | 16/50 | 18 | 2 |
| `text_latin` | 8 | 1/50 | 0 | 8 |

## Field kinds (`feldart`)

| feldart | unique fields (sum) | schemas |
| --- | ---: | ---: |
| `input` | 3073 | 50/50 |
| `select` | 593 | 50/50 |
| `label` | 190 | 23/50 |
| `locked` | 8 | 4/50 |

## Most frequently reused field groups (G-IDs)

A group is counted once per schema in which its G-ID appears (any version). The name shown is the most common `name` / `bezeichnungEingabe` / `bezeichnung` string attached to that ID in the files.

| G-ID | schemas | name(s) in files | versions seen |
| --- | ---: | --- | --- |
| `G60000086` | 27/50 | Anschrift Inland Straßenanschrift (27) | 1.1, 1.2, 2.1 |
| `G60000091` | 25/50 | Anschrift Ausland (25) | 1.1, 1.2, 2.1, 3.0 |
| `G60000092` | 25/50 | Anschriftzone (25) | 1.1, 2.0 |
| `G60000087` | 23/50 | Anschrift Inland Postfachanschrift (23) | 1.1, 2.1 |
| `G60000088` | 23/50 | Anschrift Inland (23) | 1.1, 1.2, 2.1 |
| `G60000083` | 16/50 | Geburtsdatum (teilbekannt) (17) | 1.1, 2.0 |
| `G60000093` | 16/50 | Anschrift Inland oder Ausland mit Frage (16) | 1.3, 2.1, 3.1 |
| `G60000000083` | 13/50 | Geburtsdatum (teilbekannt) (13) | 1.1.0, 2.0.0, 2.7.0 |
| `G60000085` | 13/50 | Kommunikation (wenig) (14) | 1.1, 1.2, 1.3, 1.4 |
| `G60000000086` | 12/50 | Anschrift Inland Straßenanschrift (12) | 1.2.0, 2.1.0, 2.8.0 |
| `G60000111` | 8/50 | Ansprechpartner (8) | 1.3, 2.0, 2.1 |
| `G60000183` | 8/50 | Kommunikation (wenig, ohne De-Mail) (8) | 1.1, 2.0 |
| `G60000000091` | 7/50 | Anschrift Ausland (7) | 1.2.0, 3.0.0, 3.8.0 |
| `G60000000092` | 7/50 | Anschriftzone (7) | 1.1.0, 2.0.0, 2.8.0 |
| `G60000025` | 7/50 | Signatur (Unterschriftsbereich) (7) | 1.2, 1.4 |
| `G60000000087` | 6/50 | Anschrift Inland Postfachanschrift (6) | 1.1.0, 2.1.0, 2.9.0 |
| `G60000000088` | 6/50 | Anschrift Inland (6) | 1.2.0, 2.1.0, 2.10.0 |
| `G60000000093` | 6/50 | Anschrift Inland oder Ausland mit Frage (6) | 1.3.0, 3.1.0, 3.10.0 |
| `G00000113` | 5/50 | Ort Inland (ohne Ortsteil) (5) | 1.2 |
| `G60000000183` | 5/50 | Kommunikation (wenig, ohne De-Mail) (5) | 2.0.0, 2.7.0 |
| `G60000019` | 5/50 | Zeitraum (5) | 1.2, 1.3 |
| `G00000237` | 4/50 | Anschrift Inland Straßenanschrift (3), Anschrift Inland Straßenanschrift (mit Zusatzangaben, Hausnummer keine Pflicht) (1) | 1.1, 1.5 |
| `G60000110` | 4/50 | Kommunikation (eine Pflichtangabe) (4) | 1.2, 1.4 |
| `G00000002115` | 3/50 | Antragsteller - Natürliche Person (ohne GV, mit Ausland) - zenBRed (3) | 1.0.0 |
| `G00000040` | 3/50 | Straßenangaben (3) | 1.2 |
| `G05000011747` | 3/50 | Kommunikation (Telefon Pflicht) (5) | 1.0.0, 4.0.0, 4.2.0 |
| `G05000586` | 3/50 | Ort Inland (ohne Ortsteil) (3) | 1.0 |
| `G05000631` | 3/50 | Bauhherrschaft §53 BauO NRW 2018 Natürliche Person (3) | 1.0 |
| `G05000632` | 3/50 | Bauhherrschaft §53 BauO NRW Juristische Person (3) | 1.0 |
| `G05000633` | 3/50 | vertreten durch: (§ 53 Absatz 3 BauO NRW 2018) (3) | 1.0 |
| `G05000634` | 3/50 | Entwurfsverfassende (§ 54 Absatz 1 BauO NRW 2018)  natürliche Person (3) | 1.0 |
| `G05000635` | 3/50 | Entwurfsverfassende (§ 54 Absatz 1 BauO NRW 2018) Juristische Person (3) | 1.0 |
| `G05000637` | 3/50 | Baugrundstück (3) | 2.0 |
| `G05000638` | 3/50 | Auswahl Ausnahme, Befreiung, Abweichung (3) | 2.0 |
| `G05000640` | 3/50 | Bezeichnung des Vorhabens (Errichtung, Änderung, Nutzungsänderung gemäß § 60 BauO NRW 2018) (3) | 1.0 |
| `G05000641` | 3/50 | Bei Vorbescheid (§ 77 BauO NRW 2018) (3) | 2.0 |
| `G05000642` | 3/50 | Fragestellung (3) | 1.0 |
| `G05000643` | 3/50 | Bindungen zur Beurteilung des Vorhabens (3) | 1.0 |
| `G05000644` | 3/50 | Bindung zur Beurteilung des Vorhabens (3) | 1.0 |
| `G05000648` | 3/50 | Signatur (Unterschriftsbereich) Für die Bauherrschaft (3) | 1.0 |

## Most frequently reused fields (F-IDs)

| F-ID | schemas | name(s) in files | datentyp |
| --- | ---: | --- | --- |
| `F60000227` | 29/50 | Familienname (29) | text |
| `F60000228` | 29/50 | Vornamen (31) | text |
| `F60000242` | 29/50 | E-Mail (29) | text |
| `F60000243` | 29/50 | Straße (29) | text |
| `F60000244` | 29/50 | Hausnummer (29) | text |
| `F60000246` | 29/50 | Postleitzahl (29) | text |
| `F60000247` | 29/50 | Ort (30) | text |
| `F60000240` | 28/50 | Telefon (28) | text |
| `F60000248` | 28/50 | Anschrift Zusatzangaben (28) | text |
| `F60000261` | 27/50 | Staat (28) | text |
| `F60000262` | 25/50 | ZeileAnschrift (25) | text |
| `F60000229` | 24/50 | Doktorgrade (24) | text |
| `F60000241` | 24/50 | Telefax (24) | text |
| `F60000249` | 24/50 | Postfach (24) | text |
| `F60000263` | 21/50 | Abfrage Anschrift Inland oder Ausland (21) | text |
| `F60000319` | 21/50 | Eingetragener Name / Organisationsname (17), Organisationsname (4) | text |
| `F60000230` | 18/50 | Geburtsname (19) | text |
| `F60000322` | 17/50 | Funktion / Rolle (Person) (17) | text |
| `F60000231` | 16/50 | Tag (ohne Monat und Jahr) (16) | num_int |
| `F60000232` | 16/50 | Monat (16) | num_int |
| `F60000233` | 16/50 | Jahr (16) | num_int |
| `F60000234` | 16/50 | Geburtsort (17) | text |
| `F60000000227` | 15/50 | Familienname (15) | text, text_latin |
| `F60000000228` | 15/50 | Vornamen (15) | text, text_latin |
| `F60000000243` | 15/50 | Straße (15) | text, text_latin |
| `F60000000244` | 15/50 | Hausnummer (15) | text |
| `F60000000246` | 15/50 | Postleitzahl (15) | text |
| `F60000000247` | 15/50 | Ort (15) | text, text_latin |
| `F60000000248` | 15/50 | Anschrift Zusatzangaben (15) | text |
| `F60000236` | 15/50 | Staatsangehörigkeit (15) | text |
| `F60000000231` | 14/50 | Tag (ohne Monat und Jahr) (14) | num_int |
| `F60000000232` | 14/50 | Monat (14) | num_int |
| `F60000000233` | 14/50 | Jahr (14) | num_int |
| `F60000000242` | 14/50 | E-Mail (14) | text, text_latin |
| `F60000332` | 13/50 | Geschlecht (14) | text |
| `F60000345` | 13/50 | De-Mail-Adresse (14) | text |
| `F60000000240` | 12/50 | Telefon (12) | text |
| `F60000000230` | 11/50 | Geburtsname (11) | text, text_latin |
| `F60000000263` | 10/50 | Abfrage Anschrift Inland oder Ausland (10) | text |
| `F60000053` | 10/50 | Unterschrift (10) | obj |

## Recurrence of name / address / birth date / contact

Patterns were applied only to names that already appear on F/G elements in the XDF files. Each bullet lists the IDs and file-provided names, plus how many schemas of this set contain at least one match.

### name (Personenname / Familienname / Vorname)

Present in **50/50** schemas, across 82 distinct IDs.

| ID | kind | schemas | name(s) in files |
| --- | --- | ---: | --- |
| `F60000227` | F | 29/50 | Familienname (29) |
| `F60000228` | F | 29/50 | Vornamen (31) |
| `F60000230` | F | 18/50 | Geburtsname (19) |
| `F60000319` | F | 17/50 | Eingetragener Name / Organisationsname (17) |
| `F60000000227` | F | 15/50 | Familienname (15) |
| `F60000000228` | F | 15/50 | Vornamen (15) |
| `F60000000230` | F | 11/50 | Geburtsname (11) |
| `F60000000319` | F | 9/50 | Eingetragener Name / Organisationsname (9), Eingetragener Name im Register oder Verzeichnis (1) |
| `F60000292` | F | 8/50 | Ausstellende Behörde Name (8) |
| `F00000013` | F | 4/50 | Familienname (4) |
| `F60000000292` | F | 4/50 | Ausstellende Behörde Name (4) |
| `F60000290` | F | 4/50 | Geldinstitut Name (4) |
| `F05001602` | F | 3/50 | Betriebsnachfolger Name (3) |
| `F00000000013` | F | 2/50 | Familienname (2) |
| `F00000045` | F | 2/50 | Vorname (2) |
| `F00000080` | F | 2/50 | Früherer Familienname (2) |
| `F00000154` | F | 2/50 | Vornamen (2) |
| `F00001141` | F | 2/50 | Name Versicherungsunternehmen (2) |
| `F00001169` | F | 2/50 | Bezeichnung der Behörde / des Jugendamtes (2) |
| `F13000631` | F | 2/50 | Gebräuchlicher Vorname (2) |
| `G17000527` | G | 2/50 | Antragsteller natürliche Person (nur Familienname, Vornamen) (2) |
| `F00000000080` | F | 1/50 | Früherer Familienname (1) |
| `F00000000154` | F | 1/50 | Vornamen (1) |
| `F00000000214` | F | 1/50 | Name berufliche Tätigkeit (1) |
| `F00000001435` | F | 1/50 | Verpflichtung gegenüber Behörde Name (1) |
| `F00001118` | F | 1/50 | Name der Person, für die Leistungen beantragt wurden (1) |
| `F00001124` | F | 1/50 | Krankenkasse Name (1) |
| `F00001918` | F | 1/50 | Name des Arbeitgebers (1) |
| `F00002906` | F | 1/50 | Führerschein - Abweichender Name (ja/nein) (1) |
| `F00002907` | F | 1/50 | Führerschein - Abweichender Name (1) |
| … | | | 52 further IDs with at least one match |

### address / Anschrift

Present in **50/50** schemas, across 143 distinct IDs.

| ID | kind | schemas | name(s) in files |
| --- | --- | ---: | --- |
| `F60000243` | F | 29/50 | Straße (29) |
| `F60000244` | F | 29/50 | Hausnummer (29) |
| `F60000246` | F | 29/50 | Postleitzahl (29) |
| `F60000248` | F | 28/50 | Anschrift Zusatzangaben (28) |
| `G60000086` | G | 27/50 | Anschrift Inland Straßenanschrift (27) |
| `F60000262` | F | 25/50 | ZeileAnschrift (25) |
| `G60000091` | G | 25/50 | Anschrift Ausland (25) |
| `G60000092` | G | 25/50 | Anschriftzone (25) |
| `G60000087` | G | 23/50 | Anschrift Inland Postfachanschrift (23) |
| `G60000088` | G | 23/50 | Anschrift Inland (23) |
| `F60000263` | F | 21/50 | Abfrage Anschrift Inland oder Ausland (21) |
| `G60000093` | G | 16/50 | Anschrift Inland oder Ausland mit Frage (16) |
| `F60000000243` | F | 15/50 | Straße (15) |
| `F60000000244` | F | 15/50 | Hausnummer (15) |
| `F60000000246` | F | 15/50 | Postleitzahl (15) |
| `F60000000248` | F | 15/50 | Anschrift Zusatzangaben (15) |
| `G60000000086` | G | 12/50 | Anschrift Inland Straßenanschrift (12) |
| `F60000000263` | F | 10/50 | Abfrage Anschrift Inland oder Ausland (10) |
| `F00000016` | F | 7/50 | Hausnummer (7) |
| `F00000053` | F | 7/50 | Straße (7) |
| `F00000054` | F | 7/50 | Postleitzahl (7) |
| `F00000084` | F | 7/50 | Hausnummerzusatz (7) |
| `F60000000262` | F | 7/50 | ZeileAnschrift (7) |
| `G60000000091` | G | 7/50 | Anschrift Ausland (7) |
| `G60000000092` | G | 7/50 | Anschriftzone (7) |
| `F60000245` | F | 6/50 | Hausnummerzusatz (6) |
| `G60000000087` | G | 6/50 | Anschrift Inland Postfachanschrift (6) |
| `G60000000088` | G | 6/50 | Anschrift Inland (6) |
| `G60000000093` | G | 6/50 | Anschrift Inland oder Ausland mit Frage (6) |
| `G00000113` | G | 5/50 | Ort Inland (ohne Ortsteil) (5) |
| … | | | 113 further IDs with at least one match |

### birth date / Geburtsdatum

Present in **36/50** schemas, across 22 distinct IDs.

| ID | kind | schemas | name(s) in files |
| --- | --- | ---: | --- |
| `F60000234` | F | 16/50 | Geburtsort (17) |
| `G60000083` | G | 16/50 | Geburtsdatum (teilbekannt) (17) |
| `G60000000083` | G | 13/50 | Geburtsdatum (teilbekannt) (13) |
| `F60000235` | F | 9/50 | Geburtsland / Staat der Geburt (10) |
| `F60000000234` | F | 8/50 | Geburtsort (8) |
| `F60000000235` | F | 4/50 | Geburtsland / Staat der Geburt (4) |
| `F05000351` | F | 2/50 | Geburtsdatum (2) |
| `F00000066` | F | 1/50 | Geburtsdatum (1) |
| `F00001254` | F | 1/50 | Eheliches Kind (1) |
| `F05000003` | F | 1/50 | Geburtsdatum (1) |
| `F05000756` | F | 1/50 | Geburtsdatum des Hundes (1) |
| `F05001089` | F | 1/50 | Geburtsdatum (1) |
| `F05001147` | F | 1/50 | Geburtsdatum (1) |
| `F05001179` | F | 1/50 | Geburtsdatum (1) |
| `F06002970` | F | 1/50 | Geburtsdatum (1) |
| `F06006680` | F | 1/50 | BundID-Geburtsdatum (1) |
| `F06006681` | F | 1/50 | BundID-Geburtsort (1) |
| `G00000000234` | G | 1/50 | Geburtsdatum (teilbekannt) (1) |
| `G00000234` | G | 1/50 | Geburtsdatum (teilbekannt) (1) |
| `G00000407` | G | 1/50 | Angaben zum Kind (Vorname & Name & Geburtsdatum) (1) |
| `G01000000170` | G | 1/50 | Geburtsdatum (StrSch) (1) |
| `G60000229` | G | 1/50 | Natürliche Person (wenig, ohne Geburtsdatum) (1) |

### contact / Kontakt

Present in **46/50** schemas, across 55 distinct IDs.

| ID | kind | schemas | name(s) in files |
| --- | --- | ---: | --- |
| `F60000242` | F | 29/50 | E-Mail (29) |
| `F60000240` | F | 28/50 | Telefon (28) |
| `F60000241` | F | 24/50 | Telefax (24) |
| `F60000000242` | F | 14/50 | E-Mail (14) |
| `F60000345` | F | 13/50 | De-Mail-Adresse (14) |
| `F60000000240` | F | 12/50 | Telefon (12) |
| `F60000000241` | F | 9/50 | Telefax (9) |
| `G60000111` | G | 8/50 | Ansprechpartner (8) |
| `G60000183` | G | 8/50 | Kommunikation (wenig, ohne De-Mail) (8) |
| `G60000000183` | G | 5/50 | Kommunikation (wenig, ohne De-Mail) (5) |
| `G05000011747` | G | 3/50 | Kommunikation (Telefon Pflicht) (5) |
| `G13000681` | G | 3/50 | Ansprechpartner (3) |
| `G17000529` | G | 2/50 | Ansprechpartner (2) |
| `G17001257` | G | 2/50 | Kommunikation (eine Pflichtangabe, ohne De-Mail) (2) |
| `G60000225` | G | 2/50 | Ansprechpartner (wenig) (2) |
| `F00000002408` | F | 1/50 | Einverständnis E-Mail (1) |
| `F00000002483` | F | 1/50 | E-Mail Personalangelegenheit (1) |
| `F00002330` | F | 1/50 | Kontakte bei Heimunterbringung (1) |
| `F01000000590` | F | 1/50 | Telefon (AÜ) (1) |
| `F01000000594` | F | 1/50 | Fax (AÜ) (1) |
| `F01000000595` | F | 1/50 | E-Mail-Adresse (AÜ) (1) |
| `F02000000777` | F | 1/50 | Mobiltelefon (1) |
| `F02000000784` | F | 1/50 | Benennung Kontaktperson (1) |
| `F03000020640` | F | 1/50 | Telefon (1) |
| `F03000020641` | F | 1/50 | Mobiltelefon (1) |
| `F05000067` | F | 1/50 | Telefon (1) |
| `F05000877` | F | 1/50 | Dienstliches Telefon (1) |
| `F05001109` | F | 1/50 | E-Mail (1) |
| `F05001236` | F | 1/50 | Telefon (1) |
| `F05001237` | F | 1/50 | E-Mail (1) |
| … | | | 25 further IDs with at least one match |

## Code-list usage

- Fields with `codelisteReferenz` / `codeliste`: 441 unique-field occurrences; in 47/50 schemas.
- Fields with inline `werte` lists: 113 unique-field occurrences; in 16/50 schemas.
- Distinct code-list identifications: 187.

| code list identification | schemas | other keys from the file |
| --- | ---: | --- |
| `urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staat` | 39/50 | id=C60000045, version=2023-02-24, canonicalVersionUri=urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staat_2023-02-24 |
| `urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staatsangehoerigkeit` | 25/50 | id=C60000046, version=2023-02-24, canonicalVersionUri=urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staatsangehoerigkeit_2023-02-24 |
| `urn:de:fim:codeliste:anschrift-inland-oder-ausland` | 21/50 | id=C60000006, version=2021-06-18, canonicalVersionUri=urn:de:fim:codeliste:anschrift-inland-oder-ausland_2021-06-18 |
| `urn:xpersonenstand:schluesseltabelle:geschlecht` | 20/50 | id=C60000018, version=3, canonicalVersionUri=urn:xpersonenstand:schluesseltabelle:geschlecht_3 |
| `urn:xoev-de:xunternehmen:codeliste:rechtsformen` | 9/50 | id=C60000048, version=2.2, canonicalVersionUri=urn:xoev-de:xunternehmen:codeliste:rechtsformen_2.2 |
| `urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:bundesland` | 5/50 | id=C60000014, version=2010-04-01, canonicalVersionUri=urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:bundesland_2010-04-01 |
| `urn:de:fim:codeliste:natuerliche-person-juristische-person-personenhandelsgesellschaft` | 5/50 | id=C17000242, version=2021-10-07, canonicalVersionUri=urn:de:fim:codeliste:natuerliche-person-juristische-person-personenhandelsgesellschaft_2021-10-07 |
| `urn:xoev-de:xunternehmen:codeliste:artdereintragung` | 5/50 | id=C60000038, version=2, canonicalVersionUri=urn:xoev-de:xunternehmen:codeliste:artdereintragung_2 |
| `urn:de:fim:codeliste:gesetzlicher-vertreter-bevollmaechtigter` | 4/50 | id=C60000030, version=2021-06-18, canonicalVersionUri=urn:de:fim:codeliste:gesetzlicher-vertreter-bevollmaechtigter_2021-06-18 |
| `urn:xoev-de:xjustiz:codeliste:reg.rechtsform` | 4/50 | id=C60000011, version=2.0, canonicalVersionUri=urn:xoev-de:xjustiz:codeliste:reg.rechtsform_2.0 |
| `urn:xoev-de:xunternehmen:codeliste:registergerichte` | 4/50 | id=C60000039, version=14, canonicalVersionUri=urn:xoev-de:xunternehmen:codeliste:registergerichte_14 |
| `Art der Arbeitskräfte` | 3/50 | id=C05000151, version=0.1, canonicalVersionUri=Art der Arbeitskräfte_0.1 |
| `Art der Bindung` | 3/50 | id=C05000144, version=1, canonicalVersionUri=Art der Bindung_1 |
| `Baubeschreibung Trinkwasserversorgung` | 3/50 | id=C05000146, version=1, canonicalVersionUri=Baubeschreibung Trinkwasserversorgung_1 |
| `Bodennutzungsart` | 3/50 | id=C05000149, version=0.1, canonicalVersionUri=Bodennutzungsart_0.1 |
| `Flächenart` | 3/50 | id=C05000148, version=0.1, canonicalVersionUri=Flächenart_0.1 |
| `Gebäudeklassen (§ 2 Absatz 3 BauO NRW 2018)` | 3/50 | id=C05000143, version=1, canonicalVersionUri=Gebäudeklassen (§ 2 Absatz 3 BauO NRW 2018)_1 |
| `Gehaltene Tierart` | 3/50 | id=C05000150, version=0.1, canonicalVersionUri=Gehaltene Tierart_0.1 |
| `urn:de:dsmeld:schluesseltabelle:familienstand` | 3/50 | id=C60000001, version=2, canonicalVersionUri=urn:de:dsmeld:schluesseltabelle:familienstand_2 |
| `urn:de:fim:codeliste:Vertretung` | 3/50 | id=C17000053, version=2020-07-20, canonicalVersionUri=urn:de:fim:codeliste:Vertretung_2020-07-20 |
| `urn:de:fim:codeliste:familienstand-gekuerzt` | 3/50 | id=C00000065, version=2021-06-18, canonicalVersionUri=urn:de:fim:codeliste:familienstand-gekuerzt_2021-06-18 |
| `urn:de:fim:codeliste:zustimmung` | 3/50 | id=C05000073, version=2021-01-11, canonicalVersionUri=urn:de:fim:codeliste:zustimmung_2021-01-11 |
| `urn:xoev-de:xunternehmen:codeliste:handwerkskammern` | 3/50 | id=C60000029, version=5, canonicalVersionUri=urn:xoev-de:xunternehmen:codeliste:handwerkskammern_5 |
| `urn:de:fim:codeliste:art-verzeichnis-register` | 2/50 | id=C17000923, version=2022-09-26, canonicalVersionUri=urn:de:fim:codeliste:art-verzeichnis-register_2022-09-26 |
| `urn:de:fim:codeliste:arteinmaligeeinnahmenwohngeld` | 2/50 | id=C00000084, version=2020-03-26, canonicalVersionUri=urn:de:fim:codeliste:arteinmaligeeinnahmenwohngeld_2020-03-26 |
| `urn:de:fim:codeliste:bodenschaetze-bergbau-3-3-BBergG` | 2/50 | id=C17000288, version=2022-02-23, canonicalVersionUri=urn:de:fim:codeliste:bodenschaetze-bergbau-3-3-BBergG_2022-02-23 |
| `urn:de:fim:codeliste:einnahmenartwohngeld` | 2/50 | id=C00000032, version=2020-10-08, canonicalVersionUri=urn:de:fim:codeliste:einnahmenartwohngeld_2020-10-08 |
| `urn:de:fim:codeliste:erwerbsstatuswohngeld` | 2/50 | id=C00000180, version=2020-10-08, canonicalVersionUri=urn:de:fim:codeliste:erwerbsstatuswohngeld_2020-10-08 |
| `urn:de:fim:codeliste:funktion-oder-rolle-einer-Person` | 2/50 | id=C13000188, version=2024-04-09, canonicalVersionUri=urn:de:fim:codeliste:funktion-oder-rolle-einer-Person_2024-04-09 |
| `urn:de:fim:codeliste:identifikationsdokumenteinternational` | 2/50 | id=C60000008, version=2020-08-19, canonicalVersionUri=urn:de:fim:codeliste:identifikationsdokumenteinternational_2020-08-19 |

## Rules

- Schemas with at least one unique Regel (R-ID): 50/50.
- Regeln per schema: min 2, median 11, max 133.

| R-ID | schemas | name(s) in files |
| --- | ---: | --- |
| `R60000019` | 23/50 | Anschrift Inland Straßenanschrift / Anschrift Inland Postfachanschrift (23) |
| `R60000020` | 16/50 | Anschrift Inland (16) |
| `R60000021` | 16/50 | Anschrift Ausland (16) |
| `R60000023` | 16/50 | MonatLeer (17) |
| `R60000024` | 16/50 | Datumkorrekt (17) |
| `R60000000023` | 13/50 | MonatLeer (13) |
| `R60000000024` | 13/50 | Datumkorrekt (13) |
| `R60000018` | 13/50 | Mindestens eine Angabe (14) |
| `R60000050` | 8/50 | Mindestens eine Angabe (8) |
| `R60000000019` | 6/50 | Anschrift Inland Straßenanschrift / Anschrift Inland Postfachanschrift (6) |
| `R60000000020` | 6/50 | Anschrift Inland (6) |
| `R60000000021` | 6/50 | Anschrift Ausland (6) |
| `R60000000050` | 5/50 | Mindestens eine Angabe (5) |
| `R60000037` | 4/50 | MindestEineAngabe (4) |
| `R13000193` | 3/50 | Bevollmächtigter - Natürliche oder Juristische Person? (3) |
| `R13000195` | 3/50 | Vertreterdaten (3) |
| `R00000002521` | 2/50 | Abfrage Gesetzlicher Vertreter (zenBred, harm.) (2) |
| `R00000002548` | 2/50 | Zeitpunkt / Zeitraum des Verlusts/Diebstahl (2) |
| `R00000002549` | 2/50 | Anzeige erstattet (F00003330) (2) |
| `R00000002550` | 2/50 | Zeitpunkt / Zeitraum des Verlusts/Diebstahl (2) |

## Repetition / cardinality (`anzahl` on `struktur`)

Each `struktur` entry (a use of a field or group, including repeated uses of the same ID) contributes one `anzahl` value of the form `min:max` (`*` = unbounded), as in the XDatenfelder AnzahlString type.

| anzahl | struktur uses | schemas | XDF2 uses | XDF3 uses |
| --- | ---: | ---: | ---: | ---: |
| `0:1` | 13353 | 50/50 | 12161 | 1192 |
| `1:1` | 10756 | 50/50 | 8978 | 1778 |
| `0:*` | 755 | 33/50 | 637 | 118 |
| `2:5` | 412 | 32/50 | 395 | 17 |
| `1:*` | 134 | 29/50 | 72 | 62 |
| `0:2` | 5 | 3/50 | 5 | 0 |
| `1:2` | 5 | 1/50 | 5 | 0 |
| `0:10` | 5 | 1/50 | 5 | 0 |
| `0:4` | 4 | 2/50 | 4 | 0 |
| `1:8` | 2 | 1/50 | 0 | 2 |
| `1:3` | 2 | 1/50 | 2 | 0 |
| `0:9` | 2 | 1/50 | 2 | 0 |
| `0:5` | 2 | 2/50 | 2 | 0 |
| `1:7` | 1 | 1/50 | 1 | 0 |
| `0:7` | 1 | 1/50 | 1 | 0 |
| `0:3` | 1 | 1/50 | 1 | 0 |
| `1:10` | 1 | 1/50 | 1 | 0 |
| `1:4` | 1 | 1/50 | 1 | 0 |

## Differences observed between XDF 2.0 and XDF 3.0.0 in this set

- Schema identifier length: XDF2 S-IDs in this set have length [9]; XDF3 S-IDs have length [12]. This matches the documented XDF2 (type + 2-digit NK + 6-digit running number) vs XDF3 (type + 2-digit Haupt-NK + 3-digit Unter-NK + 6-digit running number) forms.
- Version part counts (from the XDF `identifikation/version` or, if missing, the API version): XDF2 {2: 33}; XDF3 {3: 17}.
- Explicit pairs in the selection (same service, both XDF versions):
  - Wohngeld Mietzuschuss Erstantrag: `S00000159` (XDF2) and `S00000000159` (XDF3).
  - Schwerbehindertenausweis: `S00000138` (XDF2) and `S00000000138` (XDF3).
  - `S00000159` v1.4: 173 fields, 107 groups, 119 rules, depth 10, datentyp={'text': 103, 'num_int': 4, 'file': 6, 'bool': 18, 'num_currency': 23, 'date': 15, 'num': 3, 'obj': 1}.
  - `S00000000159` v2.1.0: 170 fields, 106 groups, 120 rules, depth 10, datentyp={'text': 93, 'text_latin': 8, 'num_int': 4, 'file': 6, 'bool': 18, 'num_currency': 23, 'date': 14, 'num': 3, 'obj': 1}.
  - Exact F-ID string overlap: 0 (XDF2-only IDs 173, XDF3-only IDs 170). Exact ID overlap is expected to be low because XDF3 IDs are longer.
  - `S00000138` v1.0: 18 fields, 4 groups, 4 rules, depth 3, datentyp={'text': 10, 'num_int': 3, 'bool': 2, 'file': 3}.
  - `S00000000138` v1.2.0: 18 fields, 4 groups, 4 rules, depth 3, datentyp={'text': 10, 'num_int': 3, 'bool': 2, 'file': 3}.
  - Exact F-ID string overlap: 0 (XDF2-only IDs 18, XDF3-only IDs 18). Exact ID overlap is expected to be low because XDF3 IDs are longer.
- `datentyp` values seen only in XDF2 files of this set: none.
- `datentyp` values seen only in XDF3 files of this set: ['text_latin'].
- XML namespaces observed: `urn:xoev-de:fim:standard:xdatenfelder_3.0.0` (17); `urn:xoev-de:fim:standard:xdatenfelder_2` (33).
- API `stichwort` present for 17/50 schemas (the API documents this as empty for XDF2).

## Unlabelled 14-digit tokens in XDF text

None in this set. Every 14-digit token found in the XDF files was labelled LeiKa-Nr. / Leistungsschlüssel, or already came from the Dokumentsteckbrief process list.

## Gaps relevant to a canonical schema

- No public Stammdatenschema in the 1384-item latest catalog had 'Kindergeld' or 'Elterngeld' in its name/bezeichnung/beschreibung. The Familie slice therefore uses Unterhaltsvorschuss, Kindertagesbetreuung, Kinderreisepass and Mutterschutz. A Kindergeld *example payload* exists only in the FIT-Connect metadata templates (reference copy under `samples/fit-connect-metadata-schema/templates/kindergeld.example.json`).
- Latest schemas were absent from the public catalog for Hauptnummernkreis 04, 08, 09, 10, 11, 14, 15 and 16 (Bremen, Baden-Württemberg, Bayern, Saarland, Berlin, Sachsen, Sachsen-Anhalt, Thüringen).
- SH (01) had only Entwurf schemas; Hessen (06) had no gold/silber schemas (the two included are methodisch freigegeben and Entwurf).
- JSON Schema was taken from `json_schema_files` when the portal offered an immutable URL; otherwise from the public converter, or marked as not offered. See SAMPLES.md.

