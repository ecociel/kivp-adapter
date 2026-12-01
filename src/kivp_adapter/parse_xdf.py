"""Parse XDatenfelder 2 or 3 Stammdatenschema XML.

All counts and names come from the file. Element lookup is namespace-agnostic.
"""
from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass
from typing import NamedTuple

from lxml import etree

LSL_RE = re.compile(r"\b\d{14}\b")


def _ln(el: etree._Element) -> str:
    """Local name without namespace."""
    return etree.QName(el).localname


def _child(el: etree._Element, name: str) -> etree._Element | None:
    """First child matching local name."""
    return next((c for c in el if _ln(c) == name), None)


def _children(el: etree._Element, name: str) -> list[etree._Element]:
    """All children matching local name."""
    return [c for c in el if _ln(c) == name]


def _text(el: etree._Element | None) -> str | None:
    """Joined text content, stripped."""
    if el is None:
        return None
    t = "".join(el.itertext()).strip()
    return t or None


def _code_value(el: etree._Element | None) -> str | None:
    """Code element value: <code> child or character content."""
    if el is None:
        return None
    c = _child(el, "code")
    if c is not None:
        return _text(c)
    return _text(el)


def _ident(el: etree._Element) -> tuple[str | None, str | None]:
    """(id, version) from identifikation child or element itself."""
    ident_el = _child(el, "identifikation") or el
    return _text(_child(ident_el, "id")), _text(_child(ident_el, "version"))


def _first_name(el: etree._Element) -> str | None:
    """First non-empty name/bezeichnung* field."""
    for key in ("name", "bezeichnung", "bezeichnungEingabe"):
        if t := _text(_child(el, key)):
            return t
    return None


def _all_names(el: etree._Element) -> dict[str, str]:
    """All name/bezeichnung* fields."""
    out = {}
    for key in ("name", "bezeichnung", "bezeichnungEingabe", "bezeichnungAusgabe"):
        if t := _text(_child(el, key)):
            out[key] = t
    return out


def _collect_regeln(el: etree._Element) -> list[dict[str, str | None]]:
    """Regel identifiers and names."""
    found = []
    for r in _children(el, "regel"):
        rid, rver = _ident(r)
        found.append({"id": rid, "version": rver, "name": _first_name(r)})
    return found


def _code_list_ref(field: etree._Element) -> dict[str, str | None] | None:
    """Code list reference metadata."""
    ref = _child(field, "codelisteReferenz") or _child(field, "codeliste")
    if ref is None:
        return None
    
    rec = {}
    for el in ref.iter():
        name = _ln(el)
        if name in {
            "canonicalIdentification",
            "canonicalVersionUri",
            "version",
            "kennung",
            "name",
            "genericode",
            "uri",
            "id",
        }:
            if val := _text(el):
                rec[name] = val
    
    return rec or None


def _inline_werte(field: etree._Element) -> list[str]:
    """Inline value list."""
    return [_text(w) for w in _children(field, "wert") if _text(w)]


class FieldId(NamedTuple):
    """Unique field identifier with version."""
    id: str
    version: str
    
    def __str__(self) -> str:
        return f"{self.id}V{self.version}"


class GroupId(NamedTuple):
    """Unique group identifier with version."""
    id: str
    version: str
    
    def __str__(self) -> str:
        return f"{self.id}V{self.version}"


@dataclass(frozen=True)
class ParsedStructur:
    """A struktur element: use of a field or group."""
    enthaelt: str
    anzahl: str | None
    field_id: FieldId | None
    group_id: GroupId | None
    

@dataclass(frozen=True)
class ParsedField:
    """A datenfeldgruppe field."""
    field_id: FieldId
    name: str | None
    feldart: str | None
    datentyp: str | None
    code_list: dict[str, str | None] | None
    inline_werte: tuple[str, ...]
    

@dataclass(frozen=True)
class ParsedGroup:
    """A datenfeldgruppe group."""
    group_id: GroupId
    name: str | None
    

@dataclass(frozen=True)
class ParsedSchema:
    """Parsed Stammdatenschema."""
    schema_id: str | None
    version: str | None
    name: str | None
    xdf_version: str | None
    namespace: str
    struktur_tree: list[tuple[int, ParsedStructur]]
    fields: dict[FieldId, ParsedField]
    groups: dict[GroupId, ParsedGroup]
    regeln: list[dict[str, str | None]]
    

def parse_xdf_file(path: str) -> ParsedSchema:
    """Parse XDF XML file into structured representation."""
    tree = etree.parse(path)
    root = tree.getroot()
    ns = root.nsmap[None] if None in root.nsmap else root.tag.split("}")[0].lstrip("{")
    
    xdf_version: str | None = None
    if "xdatenfelder_2" in ns:
        xdf_version = "2.0"
    elif "xdatenfelder_3" in ns:
        xdf_version = "3.0.0"
    
    schema_el = _child(root, "stammdatenschema")
    if schema_el is None:
        raise ValueError("No stammdatenschema element")
    
    schema_id, schema_version = _ident(schema_el)
    schema_name = _first_name(schema_el)
    
    struktur_el = _child(schema_el, "struktur")
    struktur_tree: list[tuple[int, ParsedStructur]] = []
    if struktur_el is not None:
        struktur_tree = _walk_struktur(struktur_el, depth=1)
    
    fields: dict[FieldId, ParsedField] = {}
    groups: dict[GroupId, ParsedGroup] = {}
    
    # Walk the entire tree to find datenfeld and datenfeldgruppe elements
    for el in schema_el.iter():
        local = _ln(el)
        
        if local == "datenfeld":
            fid, fver = _ident(el)
            if not fid or not fver:
                continue
            
            field_id = FieldId(fid, fver)
            if field_id not in fields:  # Avoid duplicates
                fields[field_id] = ParsedField(
                    field_id=field_id,
                    name=_first_name(el),
                    feldart=_text(_child(el, "feldart")),
                    datentyp=_text(_child(el, "datentyp")),
                    code_list=_code_list_ref(el),
                    inline_werte=tuple(_inline_werte(el)),
                )
        
        elif local == "datenfeldgruppe":
            gid, gver = _ident(el)
            if not gid or not gver:
                continue
            
            group_id = GroupId(gid, gver)
            if group_id not in groups:  # Avoid duplicates
                groups[group_id] = ParsedGroup(
                    group_id=group_id,
                    name=_first_name(el),
                )
    
    return ParsedSchema(
        schema_id=schema_id,
        version=schema_version,
        name=schema_name,
        xdf_version=xdf_version,
        namespace=ns,
        struktur_tree=struktur_tree,
        fields=fields,
        groups=groups,
        regeln=_collect_regeln(schema_el),
    )


def _walk_struktur(struktur: etree._Element, depth: int) -> list[tuple[int, ParsedStructur]]:
    """Recursively walk struktur tree, returning (depth, ParsedStructur) pairs."""
    result: list[tuple[int, ParsedStructur]] = []
    
    for item in struktur:
        if _ln(item) != "enthaelt":
            continue
        
        ref = _text(item)
        if not ref:
            continue
        
        anzahl = _text(_child(item, "anzahl"))
        
        datenfeldgruppe = _child(item, "datenfeldgruppe")
        field_id: FieldId | None = None
        group_id: GroupId | None = None
        
        if datenfeldgruppe is not None:
            did, dver = _ident(datenfeldgruppe)
            if did and dver:
                typ = _text(_child(datenfeldgruppe, "feldart"))
                if typ in {"input", "select", "label", "locked"}:
                    field_id = FieldId(did, dver)
                else:
                    group_id = GroupId(did, dver)
        
        ps = ParsedStructur(
            enthaelt=ref,
            anzahl=anzahl,
            field_id=field_id,
            group_id=group_id,
        )
        result.append((depth, ps))
        
        sub_struktur = _child(datenfeldgruppe, "struktur") if datenfeldgruppe is not None else None
        if sub_struktur is not None:
            result.extend(_walk_struktur(sub_struktur, depth + 1))
    
    return result


def compute_stats(schema: ParsedSchema) -> dict[str, int | str | dict[str, int]]:
    """Compute basic statistics from parsed schema."""
    max_depth = max((d for d, _ in schema.struktur_tree), default=0)
    
    datentyp_counts = Counter(
        f.datentyp for f in schema.fields.values() if f.datentyp
    )
    feldart_counts = Counter(
        f.feldart for f in schema.fields.values() if f.feldart
    )
    
    fields_with_codelist = sum(
        1 for f in schema.fields.values() if f.code_list
    )
    fields_with_inline = sum(
        1 for f in schema.fields.values() if f.inline_werte
    )
    
    return {
        "field_count": len(schema.fields),
        "group_count": len(schema.groups),
        "max_depth": max_depth,
        "regel_count": len(schema.regeln),
        "datentyp": dict(datentyp_counts),
        "feldart": dict(feldart_counts),
        "fields_with_codelist": fields_with_codelist,
        "fields_with_inline_werte": fields_with_inline,
    }
