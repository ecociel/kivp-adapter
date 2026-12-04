# Schemas für Metadaten und Datasets

Dieses Schema verwendet [JSON Schema 2020-12](https://json-schema.org/).
Die Dokumentation zu diesem Schema finden Sie unter [docs.fitko.de](https://docs.fitko.de/fit-connect/docs/metadata/overview/). Veröffentlichte Schemata sind unter [schema.fitko.de/fit-connect/metadata](https://schema.fitko.de/fit-connect/metadata/) verfügbar.

## Handhabung unterschiedlicher Major-Versionen

Derzeit pflegen wir zwei Hauptversionen des Schemas (3.x und 2.x).
Die neueste Version ist 3.x wird im `main` Zweig verwaltet.

Wenn Sie Änderungen auf die Version 2.x rückübertragen (backporten) müssen, verwenden Sie den `version-2.x` Zweig.

Releases werden für beide Zweige via `git tag` erstellt. Allerdings wird die `latest` Version nur vom `main`-Zweig aus geschrieben.

Ein weiterer Unterschied betrifft die Veröffentlichung von Releases für Metadaten und Datasets:

Releases für Metadaten 3.x und Datasets werden in demselben Repository und im selben Branch gepflegt, die Versionierung und Veröffentlichung erfolgt aber vollkommen getrennt.
Deshalb wurden separate Tag-Pattern eingeführt:
- Ein Tag der Form `metadata-<version>` löst die Veröffentlichung des Metadaten-Schemas aus.
- Ein Tag der Form `dataset-<dataset-short-name>-<version>` löst die Veröffentlichung des Schemas für Dataset `dataset-short-name` aus.

## How to bundle and lint schema

```shell
yarn                        # Abhängigkeiten installieren
yarn bundle                 # Dateien des Metadaten-Schemas (`antragsmetadaten.schema.json) zu einer einzigen Datei zusammenführen
yarn bundle-datasets        # Dateien der Datasets zu einer einzigen Schema-Datei zusammenführen
yarn lint                   # Linting durchführen
yarn test                   # Beispiel-Schemata testen (nur Metadaten-Schema)
yarn test_higher_version    # Schemata testen, die nicht mit der aktuellen Version kompatibel sind (nur Metadaten-Schema)
yarn test_datasets          # Beispiele gegen die Dataset-Schemas testen (`examples_datasets/`)
yarn test_datasets_fail     # Ungültige Beispiele gegen die Dataset-Schemas testen (`examples_datasets_fail/`)
```
