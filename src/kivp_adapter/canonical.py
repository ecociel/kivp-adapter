"""Candidate canonical schema designs for KIVP-adapter.

Three approaches:
1. FIM-Baukasten: Group-based (G6000xxxx/F6000xxxx IDs) normalized across XDF2/XDF3
2. Flat vocabulary: Typed concept dictionary with semantic normalization
3. JSON-Schema-based: Direct structural mapping with extensions
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import NamedTuple


class DataType(Enum):
    """Semantic data types."""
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
    """Field cardinality (min:max, * = unbounded)."""
    min: int
    max: int | None  # None = unbounded
    
    def __str__(self) -> str:
        max_str = "*" if self.max is None else str(self.max)
        return f"{self.min}:{max_str}"
    
    @classmethod
    def from_xdf(cls, anzahl: str | None) -> Cardinality:
        """Parse XDF anzahl string like '0:1', '1:*'."""
        if not anzahl:
            return cls(0, 1)
        
        parts = anzahl.split(":")
        if len(parts) != 2:
            return cls(0, 1)
        
        min_val = int(parts[0])
        max_val = None if parts[1] == "*" else int(parts[1])
        return cls(min_val, max_val)


@dataclass(frozen=True)
class CodeList:
    """Code list reference."""
    urn: str
    version: str | None = None


# Design 1: FIM-Baukasten (Group-Based)
# ======================================
# Based on the most frequently reused G/F IDs from PROFILE.md.
# Normalizes across XDF2 (8-digit) and XDF3 (12-digit) by tracking both.

@dataclass(frozen=True)
class BaukastenField:
    """A reusable FIM Baukasten field."""
    id_xdf2: str | None  # F60000227 or None
    id_xdf3: str | None  # F60000000227 or None
    semantic_name: str  # familienname, vornamen, email, etc.
    data_type: DataType
    code_list: CodeList | None = None
    

@dataclass(frozen=True)
class BaukastenGroup:
    """A reusable FIM Baukasten group."""
    id_xdf2: str | None  # G60000086 or None
    id_xdf3: str | None  # G60000000086 or None
    semantic_name: str  # anschrift_inland_strasse, geburtsdatum_teilbekannt, etc.
    fields: tuple[BaukastenField, ...]
    

# Common Baukasten fields from PROFILE.md top 20:
BAUKASTEN_FIELDS = (
    BaukastenField("F60000227", "F60000000227", "familienname", DataType.TEXT),
    BaukastenField("F60000228", "F60000000228", "vornamen", DataType.TEXT),
    BaukastenField("F60000242", "F60000000242", "email", DataType.TEXT),
    BaukastenField("F60000243", "F60000000243", "strasse", DataType.TEXT),
    BaukastenField("F60000244", "F60000000244", "hausnummer", DataType.TEXT),
    BaukastenField("F60000246", "F60000000246", "postleitzahl", DataType.TEXT),
    BaukastenField("F60000247", "F60000000247", "ort", DataType.TEXT),
    BaukastenField("F60000240", "F60000000240", "telefon", DataType.TEXT),
    BaukastenField("F60000248", "F60000000248", "anschrift_zusatz", DataType.TEXT),
    BaukastenField("F60000261", None, "staat", DataType.TEXT,
                   CodeList("urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staat")),
    BaukastenField("F60000262", "F60000000262", "zeile_anschrift", DataType.TEXT),
    BaukastenField("F60000229", "F60000000229", "doktorgrade", DataType.TEXT),
    BaukastenField("F60000241", "F60000000241", "telefax", DataType.TEXT),
    BaukastenField("F60000249", None, "postfach", DataType.TEXT),
    BaukastenField("F60000230", "F60000000230", "geburtsname", DataType.TEXT),
    BaukastenField("F60000231", "F60000000231", "geburtstag", DataType.INTEGER),
    BaukastenField("F60000232", "F60000000232", "geburtsmonat", DataType.INTEGER),
    BaukastenField("F60000233", "F60000000233", "geburtsjahr", DataType.INTEGER),
    BaukastenField("F60000234", "F60000000234", "geburtsort", DataType.TEXT),
    BaukastenField("F60000236", None, "staatsangehoerigkeit", DataType.TEXT,
                   CodeList("urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staatsangehoerigkeit")),
    BaukastenField("F60000332", None, "geschlecht", DataType.TEXT,
                   CodeList("urn:xpersonenstand:schluesseltabelle:geschlecht")),
)


# Design 2: Flat Concept Vocabulary
# ==================================
# Semantic concepts independent of XDF structure.

@dataclass(frozen=True)
class Concept:
    """A semantic concept in the flat vocabulary."""
    id: str  # person.name.family, person.birth.date, address.postal_code, etc.
    label_de: str
    data_type: DataType
    cardinality: Cardinality = Cardinality(0, 1)
    code_list: CodeList | None = None
    

CONCEPT_VOCABULARY = (
    # Person
    Concept("person.name.family", "Familienname", DataType.TEXT),
    Concept("person.name.given", "Vornamen", DataType.TEXT),
    Concept("person.name.birth", "Geburtsname", DataType.TEXT),
    Concept("person.name.title", "Titel/Doktorgrade", DataType.TEXT),
    Concept("person.birth.date", "Geburtsdatum", DataType.DATE),
    Concept("person.birth.place", "Geburtsort", DataType.TEXT),
    Concept("person.birth.country", "Geburtsland", DataType.TEXT,
            code_list=CodeList("urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staat")),
    Concept("person.gender", "Geschlecht", DataType.TEXT,
            code_list=CodeList("urn:xpersonenstand:schluesseltabelle:geschlecht")),
    Concept("person.nationality", "Staatsangehörigkeit", DataType.TEXT,
            code_list=CodeList("urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staatsangehoerigkeit")),
    
    # Address
    Concept("address.type", "Anschrift Inland/Ausland", DataType.TEXT,
            code_list=CodeList("urn:de:fim:codeliste:anschrift-inland-oder-ausland")),
    Concept("address.street", "Straße", DataType.TEXT),
    Concept("address.house_number", "Hausnummer", DataType.TEXT),
    Concept("address.house_number_ext", "Hausnummerzusatz", DataType.TEXT),
    Concept("address.postal_code", "Postleitzahl", DataType.TEXT),
    Concept("address.city", "Ort", DataType.TEXT),
    Concept("address.additional", "Anschrift Zusatzangaben", DataType.TEXT),
    Concept("address.po_box", "Postfach", DataType.TEXT),
    Concept("address.country", "Staat", DataType.TEXT,
            code_list=CodeList("urn:de:bund:destatis:bevoelkerungsstatistik:schluessel:staat")),
    Concept("address.line", "Adresszeile (Ausland)", DataType.TEXT,
            cardinality=Cardinality(0, None)),  # unbounded
    
    # Contact
    Concept("contact.email", "E-Mail", DataType.TEXT),
    Concept("contact.phone", "Telefon", DataType.TEXT),
    Concept("contact.fax", "Telefax", DataType.TEXT),
    Concept("contact.demail", "De-Mail-Adresse", DataType.TEXT),
    
    # Organization
    Concept("organization.name", "Organisationsname", DataType.TEXT),
    Concept("organization.legal_form", "Rechtsform", DataType.TEXT,
            code_list=CodeList("urn:xoev-de:xunternehmen:codeliste:rechtsformen")),
)


# Design 3: JSON-Schema-Based
# ============================
# Direct structural mapping from JSON Schema with KIVP extensions.

@dataclass(frozen=True)
class JsonSchemaField:
    """A field in the JSON-Schema-based model."""
    json_path: str  # e.g., "properties.antragsteller.properties.name.properties.familienname"
    schema_type: str  # string, number, integer, boolean, object, array
    format: str | None  # date, email, uri, etc.
    cardinality: Cardinality
    # KIVP extensions:
    fim_id_xdf2: str | None = None
    fim_id_xdf3: str | None = None
    semantic_concept: str | None = None  # links to flat vocabulary
    code_list: CodeList | None = None


@dataclass(frozen=True)
class JsonSchemaMapping:
    """A complete JSON-Schema-based canonical schema."""
    schema_id: str
    fields: tuple[JsonSchemaField, ...]


def identify_baukasten_field(fim_id: str) -> BaukastenField | None:
    """Identify a Baukasten field by its FIM ID (XDF2 or XDF3)."""
    for field in BAUKASTEN_FIELDS:
        if field.id_xdf2 == fim_id or field.id_xdf3 == fim_id:
            return field
    return None


def map_datatype(xdf_datentyp: str | None) -> DataType:
    """Map XDF datentyp to canonical DataType."""
    mapping = {
        "text": DataType.TEXT,
        "text_latin": DataType.TEXT_LATIN,
        "num_int": DataType.INTEGER,
        "num": DataType.DECIMAL,
        "num_currency": DataType.CURRENCY,
        "date": DataType.DATE,
        "bool": DataType.BOOLEAN,
        "file": DataType.FILE,
        "obj": DataType.OBJECT,
    }
    return mapping.get(xdf_datentyp or "", DataType.TEXT)
