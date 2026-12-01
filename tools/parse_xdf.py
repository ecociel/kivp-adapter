"""Parse an XDatenfelder 2 or 3 Stammdatenschema XML with lxml.

Counts and names come only from the file. Element lookup is by local-name
so both XDF namespaces work.
"""
from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass, field
from typing import Any

from lxml import etree

LSL_RE = re.compile(r"\b\d{14}\b")


def ln(el) -> str:
    return etree.QName(el).localname


def child(el, name: str):
    for c in el:
        if ln(c) == name:
            return c
    return None


def children(el, name: str):
    return [c for c in el if ln(c) == name]


def text(el) -> str | None:
    if el is None:
        return None
    t = "".join(el.itertext()).strip()
    return t or None


def code_value(el) -> str | None:
    """A Code.* element is either a <code> child or character content."""
    if el is None:
        return None
    c = child(el, "code")
    if c is not None:
        return text(c)
    return text(el)


def ident(el) -> tuple[str | None, str | None]:
    ident_el = child(el, "identifikation")
    if ident_el is None:
        ident_el = el
    return text(child(ident_el, "id")), text(child(ident_el, "version"))


def first_name(el) -> str | None:
    for key in ("name", "bezeichnung", "bezeichnungEingabe"):
        t = text(child(el, key))
        if t:
            return t
    return None


def all_names(el) -> dict[str, str]:
    out = {}
    for key in ("name", "bezeichnung", "bezeichnungEingabe", "bezeichnungAusgabe"):
        t = text(child(el, key))
        if t:
            out[key] = t
    return out


def collect_regeln(el) -> list[dict]:
    found = []
    for r in children(el, "regel"):
        rid, rver = ident(r)
        found.append({"id": rid, "version": rver, "name": first_name(r)})
    return found


def code_list_ref(field) -> dict | None:
    ref = child(field, "codelisteReferenz")
    if ref is None:
        ref = child(field, "codeliste")
    if ref is None:
        return None
    rec = {}
    for el in ref.iter():
        name = ln(el)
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
            t = text(el)
            if t and name not in rec:
                rec[name] = t
    for k, v in ref.attrib.items():
        rec[f"@{etree.QName(k).localname}"] = v
    if not rec:
        rec["raw"] = (text(ref) or "")[:200]
    return rec or None


def has_werte(field) -> int:
    w = child(field, "werte")
    if w is None:
        return 0
    return len(children(w, "wert")) or len(list(w))


@dataclass
class ParsedSchema:
    path: str
    xdf_namespace: str | None
    xdf_version_guess: str | None
    schema_id: str | None
    schema_version: str | None
    name: str | None
    names: dict
    field_count: int
    group_count: int
    rule_count: int
    max_nesting_depth: int
    fields: list[dict] = field(default_factory=list)
    groups: list[dict] = field(default_factory=list)
    rules: list[dict] = field(default_factory=list)
    datentyp: Counter = field(default_factory=Counter)
    feldart: Counter = field(default_factory=Counter)
    anzahl: Counter = field(default_factory=Counter)
    code_lists: list[dict] = field(default_factory=list)
    fields_with_codeliste: int = 0
    fields_with_werte: int = 0
    leistungsschluessel_in_xml: list[str] = field(default_factory=list)
    leistungsschluessel_unlabeled: list[str] = field(default_factory=list)

    def as_dict(self) -> dict[str, Any]:
        return {
            "path": self.path,
            "xdf_namespace": self.xdf_namespace,
            "xdf_version_guess": self.xdf_version_guess,
            "schema_id": self.schema_id,
            "schema_version": self.schema_version,
            "name": self.name,
            "names": self.names,
            "field_count": self.field_count,
            "group_count": self.group_count,
            "rule_count": self.rule_count,
            "max_nesting_depth": self.max_nesting_depth,
            "fields": self.fields,
            "groups": self.groups,
            "rules": self.rules,
            "datentyp": dict(self.datentyp),
            "feldart": dict(self.feldart),
            "anzahl": dict(self.anzahl),
            "code_lists": self.code_lists,
            "fields_with_codeliste": self.fields_with_codeliste,
            "fields_with_werte": self.fields_with_werte,
            "leistungsschluessel_in_xml": self.leistungsschluessel_in_xml,
            "leistungsschluessel_unlabeled": self.leistungsschluessel_unlabeled,
        }


def parse_xdf(path: str | bytes) -> ParsedSchema:
    if isinstance(path, bytes):
        tree = etree.fromstring(path)
        path_s = "<bytes>"
    else:
        tree = etree.parse(str(path)).getroot()
        path_s = str(path)
    ns = etree.QName(tree).namespace

    schema_el = None
    if ln(tree) == "stammdatenschema":
        schema_el = tree
    else:
        for el in tree.iter():
            if ln(el) == "stammdatenschema":
                schema_el = el
                break
    if schema_el is None:
        raise ValueError(f"no stammdatenschema in {path_s}")

    sid, sver = ident(schema_el)
    guess = None
    if ns and "xdatenfelder_3" in ns:
        guess = "3.0.0"
    elif ns and "xdatenfelder_2" in ns or (ns and ns.endswith("xdatenfelder")):
        guess = "2.0"

    parsed = ParsedSchema(
        path=path_s,
        xdf_namespace=ns,
        xdf_version_guess=guess,
        schema_id=sid,
        schema_version=sver,
        name=first_name(schema_el),
        names=all_names(schema_el),
        field_count=0,
        group_count=0,
        rule_count=0,
        max_nesting_depth=0,
    )

    # Unique fields/groups/rules by (id, version) as they appear in the file
    fields_seen: dict[tuple, dict] = {}
    groups_seen: dict[tuple, dict] = {}
    rules_seen: dict[tuple, dict] = {}
    code_list_keys: dict[str, dict] = {}

    def remember_rule(r):
        rid, rver = ident(r)
        key = (rid, rver)
        if key not in rules_seen:
            rules_seen[key] = {"id": rid, "version": rver, "name": first_name(r)}

    def walk(container, depth: int, parent_group_id: str | None):
        parsed.max_nesting_depth = max(parsed.max_nesting_depth, depth)
        for r in children(container, "regel"):
            remember_rule(r)
        for st in children(container, "struktur"):
            anzahl = text(child(st, "anzahl")) or "?"
            parsed.anzahl[anzahl] += 1
            ent = child(st, "enthaelt")
            if ent is None:
                continue
            field_el = child(ent, "datenfeld")
            group_el = child(ent, "datenfeldgruppe")
            # some files may put the element directly in struktur
            if field_el is None and group_el is None:
                if ln(ent) == "datenfeld":
                    field_el = ent
                elif ln(ent) == "datenfeldgruppe":
                    group_el = ent
                else:
                    field_el = child(st, "datenfeld")
                    group_el = child(st, "datenfeldgruppe")
            if field_el is not None:
                fid, fver = ident(field_el)
                names = all_names(field_el)
                dt = code_value(child(field_el, "datentyp"))
                fa = code_value(child(field_el, "feldart"))
                cl = code_list_ref(field_el)
                nwerte = has_werte(field_el)
                rec = {
                    "id": fid,
                    "version": fver,
                    "names": names,
                    "name": names.get("name") or names.get("bezeichnungEingabe") or names.get("bezeichnung"),
                    "datentyp": dt,
                    "feldart": fa,
                    "anzahl": anzahl,
                    "parent_group_id": parent_group_id,
                    "codeliste": cl,
                    "werte_count": nwerte,
                    "rule_count": len(collect_regeln(field_el)),
                }
                key = (fid, fver)
                if key not in fields_seen:
                    fields_seen[key] = rec
                    if dt:
                        parsed.datentyp[dt] += 1
                    if fa:
                        parsed.feldart[fa] += 1
                    if cl:
                        parsed.fields_with_codeliste += 1
                        ident_key = (
                            cl.get("canonicalIdentification")
                            or cl.get("canonicalVersionUri")
                            or cl.get("kennung")
                            or cl.get("uri")
                            or json_fallback(cl)
                        )
                        code_list_keys.setdefault(ident_key, cl)
                    if nwerte:
                        parsed.fields_with_werte += 1
                for r in children(field_el, "regel"):
                    remember_rule(r)
            elif group_el is not None:
                gid, gver = ident(group_el)
                names = all_names(group_el)
                rec = {
                    "id": gid,
                    "version": gver,
                    "names": names,
                    "name": names.get("name") or names.get("bezeichnungEingabe") or names.get("bezeichnung"),
                    "anzahl": anzahl,
                    "parent_group_id": parent_group_id,
                    "rule_count": len(collect_regeln(group_el)),
                }
                key = (gid, gver)
                if key not in groups_seen:
                    groups_seen[key] = rec
                for r in children(group_el, "regel"):
                    remember_rule(r)
                walk(group_el, depth + 1, gid)

    walk(schema_el, 1, None)
    # schema-level rules
    for r in children(schema_el, "regel"):
        remember_rule(r)

    parsed.fields = list(fields_seen.values())
    parsed.groups = list(groups_seen.values())
    parsed.rules = list(rules_seen.values())
    parsed.field_count = len(parsed.fields)
    parsed.group_count = len(parsed.groups)
    parsed.rule_count = len(parsed.rules)
    parsed.code_lists = list(code_list_keys.values())

    # 14-digit keys appearing in the schema XML.
    # Count as Leistungsschlüssel when (a) labelled LeiKa-Nr. / Leistungsschlüssel
    # or (b) they appear in schema-level beschreibung, definition or bezug
    # (editors often list LeiKa keys there without a fixed label).
    xml_text = etree.tostring(schema_el, encoding="unicode")
    labeled: set[str] = set()
    for m in re.finditer(
        r"(LeiKa(?:[\s-]*Nr\.?|nummer)?|Leistungsschl(?:üssel|ussel))\s*:?\s*",
        xml_text,
        flags=re.I,
    ):
        tail = xml_text[m.end(): m.end() + 400]
        labeled.update(LSL_RE.findall(tail))
    schema_level: set[str] = set()
    for key in ("beschreibung", "definition", "bezug"):
        el = child(schema_el, key)
        if el is not None:
            schema_level.update(LSL_RE.findall(text(el) or ""))
    all_ids = set(LSL_RE.findall(xml_text))
    accepted = labeled | schema_level
    parsed.leistungsschluessel_in_xml = sorted(accepted)
    parsed.leistungsschluessel_unlabeled = sorted(all_ids - accepted)
    return parsed


def json_fallback(cl: dict) -> str:
    import json
    return json.dumps(cl, sort_keys=True, ensure_ascii=False)
