"""Canonical FIM schema domain types, Baukasten registry, and XDF2/XDF3 ID normalization."""
from __future__ import annotations

import re
from dataclasses import dataclass
from enum import Enum
from types import MappingProxyType
from typing import Mapping, NamedTuple

XDF2_ID_RE = re.compile(r"^([FGRS])(\d{2})(\d{6})$")
XDF3_ID_RE = re.compile(r"^([FGRS])(\d{2})(\d{3})(\d{6})$")


class DataType(Enum):
    TEXT = "text"
    TEXT_LATIN = "text_latin"
    INTEGER = "integer"
    DECIMAL = "decimal"
    CURRENCY = "currency"
    DATE = "date"
    BOOLEAN = "boolean"
    FILE = "file"
    OBJECT = "object"


class Cardinality(NamedTuple):
    min: int
    max: int | None

    def __str__(self) -> str:
        max_str = "*" if self.max is None else str(self.max)
        return f"{self.min}:{max_str}"

    @classmethod
    def from_xdf(cls, anzahl: str | None) -> Cardinality:
        if not anzahl:
            return cls(0, 1)
        parts = anzahl.strip().split(":")
        if len(parts) != 2:
            return cls(0, 1)
        try:
            min_val = int(parts[0])
            max_val = None if parts[1] == "*" else int(parts[1])
        except ValueError:
            return cls(0, 1)
        return cls(min_val, max_val)


@dataclass(frozen=True)
class CodeList:
    urn: str
    version: str | None = None


@dataclass(frozen=True)
class BaukastenField:
    id_xdf2: str | None
    id_xdf3: str | None
    semantic_name: str
    data_type: DataType
    concept_id: str | None = None
    code_list: CodeList | None = None


@dataclass(frozen=True)
class BaukastenGroup:
    id_xdf2: str | None
    id_xdf3: str | None
    semantic_name: str
    fields: tuple[BaukastenField, ...]


@dataclass(frozen=True)
class Concept:
    id: str
    label_de: str
    data_type: DataType
    cardinality: Cardinality = Cardinality(0, 1)
    code_list: CodeList | None = None
    match_tokens: tuple[str, ...] = ()


@dataclass(frozen=True)
class JsonSchemaField:
    json_path: str
    schema_type: str
    format: str | None
    cardinality: Cardinality
    fim_id_xdf2: str | None = None
    fim_id_xdf3: str | None = None
    baukasten_id: str | None = None
    semantic_concept: str | None = None
    code_list: CodeList | None = None


@dataclass(frozen=True)
class JsonSchemaMapping:
    schema_id: str
    fields: tuple[JsonSchemaField, ...]


def strip_fim_version(fim_id: str) -> str:
    head, _, _ = fim_id.strip().partition("V")
    return head


def normalize_fim_id_to_xdf3(fim_id: str) -> str:
    """Convert 9-char XDF 2.0 ID (F<NK><6d>) to 12-char XDF 3.0.0 ID (F<NK>000<6d>)."""
    base = strip_fim_version(fim_id)
    match = XDF2_ID_RE.match(base)
    if match:
        prefix, nk, seq = match.groups()
        return f"{prefix}{nk}000{seq}"
    return base


def to_xdf2_fim_id(fim_id: str) -> str | None:
    """Convert 12-char XDF 3.0.0 ID with Unternummernkreis 000 back to 9-char XDF 2.0 ID."""
    base = strip_fim_version(fim_id)
    if XDF2_ID_RE.match(base):
        return base
    match = XDF3_ID_RE.match(base)
    if match:
        prefix, nk, sub_nk, seq = match.groups()
        if sub_nk == "000":
            return f"{prefix}{nk}{seq}"
    return None


def fim_id_variants(fim_id: str) -> tuple[str | None, str]:
    xdf3 = normalize_fim_id_to_xdf3(fim_id)
    return to_xdf2_fim_id(xdf3), xdf3


BAUKASTEN_FIELDS: tuple[BaukastenField, ...] = (
    BaukastenField("F60000227", "F60000000227", "familienname", DataType.TEXT, "person.name.family"),
    BaukastenField("F60000228", "F60000000228", "vornamen", DataType.TEXT, "person.name.given"),
    BaukastenField("F60000242", "F60000000242", "email", DataType.TEXT, "contact.email"),
    BaukastenField("F60000243", "F60000000243", "strasse", DataType.TEXT, "address.street"),
    BaukastenField("F60000244", "F60000000244", "hausnummer", DataType.TEXT, "address.house_number"),
    BaukastenField("F60000246", "F60000000246", "postleitzahl", DataType.TEXT, "address.postal_code"),
    BaukastenField("F60000247", "F60000000247", "ort", DataType.TEXT, "address.city"),
    BaukastenField("F60000240", "F60000000240", "telefon", DataType.TEXT, "contact.phone"),
    BaukastenField("F60000248", "F60000000248", "anschrift_zusatz", DataType.TEXT, "address.additional"),
    BaukastenField(
        "F60000261",
        "F60000000261",
        "staat",
        DataType.TEXT,
        "address.country",
        CodeList("urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staat"),
    ),
    BaukastenField("F60000262", "F60000000262", "zeile_anschrift", DataType.TEXT, "address.line"),
    BaukastenField("F60000229", "F60000000229", "doktorgrade", DataType.TEXT, "person.name.title"),
    BaukastenField("F60000241", "F60000000241", "telefax", DataType.TEXT, "contact.fax"),
    BaukastenField("F60000249", "F60000000249", "postfach", DataType.TEXT, "address.po_box"),
    BaukastenField("F60000230", "F60000000230", "geburtsname", DataType.TEXT, "person.name.birth"),
    BaukastenField("F60000231", "F60000000231", "geburtstag", DataType.INTEGER, "person.birth.day"),
    BaukastenField("F60000232", "F60000000232", "geburtsmonat", DataType.INTEGER, "person.birth.month"),
    BaukastenField("F60000233", "F60000000233", "geburtsjahr", DataType.INTEGER, "person.birth.year"),
    BaukastenField("F60000234", "F60000000234", "geburtsort", DataType.TEXT, "person.birth.place"),
    BaukastenField(
        "F60000236",
        "F60000000236",
        "staatsangehoerigkeit",
        DataType.TEXT,
        "person.nationality",
        CodeList("urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staatsangehoerigkeit"),
    ),
    BaukastenField(
        "F60000332",
        "F60000000332",
        "geschlecht",
        DataType.TEXT,
        "person.gender",
        CodeList("urn:xpersonenstand:schluesseltabelle:geschlecht"),
    ),
)

BAUKASTEN_BY_XDF3_ID: Mapping[str, BaukastenField] = MappingProxyType({
    normalize_fim_id_to_xdf3(field.id_xdf3 or field.id_xdf2 or ""): field
    for field in BAUKASTEN_FIELDS
})

BAUKASTEN_BY_SEMANTIC: Mapping[str, BaukastenField] = MappingProxyType({
    field.semantic_name: field for field in BAUKASTEN_FIELDS
})

# Ordered most-specific first so compound German terms do not collide with substrings.
CONCEPT_VOCABULARY: tuple[Concept, ...] = (
    Concept("address.house_number_ext", "Hausnummerzusatz", DataType.TEXT, match_tokens=("hausnummerzusatz", "hausnummernzusatz")),
    Concept("contact.demail", "De-Mail-Adresse", DataType.TEXT, match_tokens=("de-mail", "demail")),
    Concept("address.additional", "Anschrift Zusatzangaben", DataType.TEXT, match_tokens=("anschrift zusatzangaben", "adresszusatz", "anschriftzusatz")),
    Concept("address.type", "Anschrift Inland/Ausland", DataType.TEXT, code_list=CodeList("urn:de:fim:codeliste:anschrift-inland-oder-ausland"), match_tokens=("inland/ausland", "inland oder ausland", "anschriftart")),
    Concept("person.name.family", "Familienname", DataType.TEXT, match_tokens=("familienname", "nachname")),
    Concept("person.name.given", "Vornamen", DataType.TEXT, match_tokens=("vornamen", "vorname")),
    Concept("person.name.birth", "Geburtsname", DataType.TEXT, match_tokens=("geburtsname",)),
    Concept("person.name.title", "Titel/Doktorgrade", DataType.TEXT, match_tokens=("doktorgrad", "doktorgrade", "akademischer grad")),
    Concept("person.birth.date", "Geburtsdatum", DataType.DATE, match_tokens=("geburtsdatum",)),
    Concept("person.birth.place", "Geburtsort", DataType.TEXT, match_tokens=("geburtsort",)),
    Concept("person.birth.country", "Geburtsland", DataType.TEXT, code_list=CodeList("urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staat"), match_tokens=("geburtsland", "geburtsstaat")),
    Concept("person.gender", "Geschlecht", DataType.TEXT, code_list=CodeList("urn:xpersonenstand:schluesseltabelle:geschlecht"), match_tokens=("geschlecht",)),
    Concept("person.nationality", "Staatsangehörigkeit", DataType.TEXT, code_list=CodeList("urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staatsangehoerigkeit"), match_tokens=("staatsangehörigkeit", "staatsangehoerigkeit")),
    Concept("address.street", "Straße", DataType.TEXT, match_tokens=("straße", "strasse")),
    Concept("address.house_number", "Hausnummer", DataType.TEXT, match_tokens=("hausnummer",)),
    Concept("address.postal_code", "Postleitzahl", DataType.TEXT, match_tokens=("postleitzahl", "plz")),
    Concept("address.city", "Ort", DataType.TEXT, match_tokens=("ort", "wohnort", "stadt")),
    Concept("address.po_box", "Postfach", DataType.TEXT, match_tokens=("postfach",)),
    Concept("address.country", "Staat", DataType.TEXT, code_list=CodeList("urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staat"), match_tokens=("staat",)),
    Concept("address.line", "Adresszeile (Ausland)", DataType.TEXT, cardinality=Cardinality(0, None), match_tokens=("adresszeile", "anschriftzeile", "zeile der anschrift")),
    Concept("contact.email", "E-Mail", DataType.TEXT, match_tokens=("e-mail", "email")),
    Concept("contact.phone", "Telefon", DataType.TEXT, match_tokens=("telefon",)),
    Concept("contact.fax", "Telefax", DataType.TEXT, match_tokens=("telefax", "fax")),
    Concept("organization.name", "Organisationsname", DataType.TEXT, match_tokens=("organisationsname", "firmenname", "name der organisation")),
    Concept("organization.legal_form", "Rechtsform", DataType.TEXT, code_list=CodeList("urn:xoev-de:xunternehmen:codeliste:rechtsformen"), match_tokens=("rechtsform",)),
)

DATATYPE_MAP: Mapping[str, DataType] = MappingProxyType({
    "text": DataType.TEXT,
    "text_latin": DataType.TEXT_LATIN,
    "num_int": DataType.INTEGER,
    "num": DataType.DECIMAL,
    "num_currency": DataType.CURRENCY,
    "date": DataType.DATE,
    "bool": DataType.BOOLEAN,
    "file": DataType.FILE,
    "obj": DataType.OBJECT,
})


def identify_baukasten_field(fim_id: str) -> BaukastenField | None:
    return BAUKASTEN_BY_XDF3_ID.get(normalize_fim_id_to_xdf3(fim_id))


def match_semantic_concept(field_name: str | None) -> Concept | None:
    if not field_name:
        return None
    normalized = " ".join(field_name.strip().lower().split())
    words = set(re.findall(r"[a-zäöüß0-9-]+", normalized))
    for concept in CONCEPT_VOCABULARY:
        for token in concept.match_tokens:
            if " " in token:
                if token in normalized:
                    return concept
            elif len(token) <= 4:
                if token in words:
                    return concept
            elif token in normalized:
                return concept
    return None


def map_datatype(xdf_datentyp: str | None) -> DataType:
    return DATATYPE_MAP.get(xdf_datentyp or "", DataType.TEXT)
