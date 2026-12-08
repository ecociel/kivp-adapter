"""Parse XDatenfelder 2 or 3 Stammdatenschema XML into immutable domain types."""
from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from types import MappingProxyType
from typing import Mapping, NamedTuple

from lxml import etree

LSL_RE = re.compile(r"\b\d{14}\b")
LSL_LABEL_RE = re.compile(
    r"(LeiKa(?:[\s-]*Nr\.?|nummer)?|Leistungsschl(?:üssel|ussel))\s*:?\s*",
    flags=re.IGNORECASE,
)
CODELIST_KEYS = frozenset({
    "canonicalIdentification",
    "canonicalVersionUri",
    "version",
    "kennung",
    "name",
    "genericode",
    "uri",
    "id",
})


class FieldId(NamedTuple):
    id: str
    version: str

    def __str__(self) -> str:
        return f"{self.id}V{self.version}"


class GroupId(NamedTuple):
    id: str
    version: str

    def __str__(self) -> str:
        return f"{self.id}V{self.version}"


class RuleId(NamedTuple):
    id: str
    version: str

    def __str__(self) -> str:
        return f"{self.id}V{self.version}"


class InlineValue(NamedTuple):
    code: str
    name: str | None = None


@dataclass(frozen=True)
class ParsedRule:
    rule_id: RuleId
    name: str | None
    rule_type: str | None
    definition: str | None
    script: str | None
    scope_id: str | None


@dataclass(frozen=True)
class ParsedField:
    field_id: FieldId
    name: str | None
    names: tuple[tuple[str, str], ...]
    feldart: str | None
    datentyp: str | None
    praezisierung: tuple[tuple[str, str], ...]
    code_list: tuple[tuple[str, str], ...] | None
    inline_werte: tuple[InlineValue, ...]
    rules: tuple[ParsedRule, ...]

    def code_list_dict(self) -> dict[str, str]:
        return dict(self.code_list) if self.code_list is not None else {}

    def praezisierung_dict(self) -> dict[str, str]:
        return dict(self.praezisierung)


@dataclass(frozen=True)
class ParsedGroup:
    group_id: GroupId
    name: str | None
    names: tuple[tuple[str, str], ...]
    rules: tuple[ParsedRule, ...]


@dataclass(frozen=True)
class StrukturNode:
    anzahl: str
    depth: int
    field_id: FieldId | None = None
    group_id: GroupId | None = None
    children: tuple[StrukturNode, ...] = ()


@dataclass(frozen=True)
class ParsedSchema:
    path: str
    schema_id: str | None
    version: str | None
    name: str | None
    names: tuple[tuple[str, str], ...]
    xdf_version: str | None
    namespace: str
    root_nodes: tuple[StrukturNode, ...]
    fields: Mapping[FieldId, ParsedField]
    groups: Mapping[GroupId, ParsedGroup]
    regeln: tuple[ParsedRule, ...]
    anzahl_counts: tuple[tuple[str, int], ...]
    max_nesting_depth: int
    leistungsschluessel_in_xml: tuple[str, ...]
    leistungsschluessel_unlabeled: tuple[str, ...]


def _ln(el: etree._Element) -> str:
    return etree.QName(el).localname


def _child(el: etree._Element, name: str) -> etree._Element | None:
    return next((c for c in el if _ln(c) == name), None)


def _children(el: etree._Element, name: str) -> list[etree._Element]:
    return [c for c in el if _ln(c) == name]


def _text(el: etree._Element | None) -> str | None:
    if el is None:
        return None
    t = "".join(el.itertext()).strip()
    return t or None


def _code_value(el: etree._Element | None) -> str | None:
    if el is None:
        return None
    c = _child(el, "code")
    if c is not None:
        return _text(c)
    return _text(el)


def _ident(el: etree._Element) -> tuple[str | None, str | None]:
    ident_el = _child(el, "identifikation")
    if ident_el is None:
        ident_el = el
    return _text(_child(ident_el, "id")), _text(_child(ident_el, "version"))


def _all_names(el: etree._Element) -> tuple[tuple[str, str], ...]:
    pairs: list[tuple[str, str]] = []
    for key in ("name", "bezeichnung", "bezeichnungEingabe", "bezeichnungAusgabe"):
        val = _text(_child(el, key))
        if val is not None:
            pairs.append((key, val))
    return tuple(pairs)


def _first_name(el: etree._Element) -> str | None:
    for key in ("name", "bezeichnung", "bezeichnungEingabe"):
        val = _text(_child(el, key))
        if val is not None:
            return val
    return None


def _parse_praezisierung(field: etree._Element) -> tuple[tuple[str, str], ...]:
    el = _child(field, "praezisierung")
    if el is None:
        return ()
    if el.attrib:
        return tuple(
            (etree.QName(k).localname, str(v))
            for k, v in sorted(el.attrib.items())
            if v is not None and str(v) != ""
        )
    raw = _text(el)
    if not raw:
        return ()
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        return (("raw", raw),)
    if isinstance(parsed, dict):
        return tuple(
            (str(k), str(v))
            for k, v in sorted(parsed.items())
            if v is not None and str(v) != ""
        )
    return (("raw", raw),)


def _code_list_ref(field: etree._Element) -> tuple[tuple[str, str], ...] | None:
    ref = _child(field, "codelisteReferenz")
    if ref is None:
        ref = _child(field, "codeliste")
    if ref is None:
        return None

    rec: dict[str, str] = {}
    for el in ref.iter():
        name = _ln(el)
        if name in CODELIST_KEYS and name not in rec:
            val = _text(el)
            if val is not None:
                rec[name] = val
    for k, v in ref.attrib.items():
        rec[f"@{etree.QName(k).localname}"] = v
    if not rec:
        raw = (_text(ref) or "")[:200]
        if raw:
            rec["raw"] = raw
    return tuple(sorted(rec.items())) if rec else None


def _inline_werte(field: etree._Element) -> tuple[InlineValue, ...]:
    container = _child(field, "werte")
    if container is None:
        return ()
    wert_els = _children(container, "wert")
    if not wert_els:
        wert_els = list(container)

    values: list[InlineValue] = []
    for w in wert_els:
        code = _text(_child(w, "code"))
        name = _text(_child(w, "name")) or _text(_child(w, "bezeichnung"))
        if code is not None:
            values.append(InlineValue(code=code, name=name))
        else:
            raw = _text(w)
            if raw is not None:
                values.append(InlineValue(code=raw, name=name))
    return tuple(values)


def _parse_regel(r: etree._Element, scope_id: str | None) -> ParsedRule:
    rid, rver = _ident(r)
    rule_type = _code_value(_child(r, "typ"))
    definition = _text(_child(r, "freitextRegel")) or _text(_child(r, "definition"))
    script = _text(_child(r, "script"))
    return ParsedRule(
        rule_id=RuleId(rid or "", rver or ""),
        name=_first_name(r),
        rule_type=rule_type,
        definition=definition,
        script=script,
        scope_id=scope_id,
    )


def _collect_direct_regeln(el: etree._Element, scope_id: str | None) -> tuple[ParsedRule, ...]:
    return tuple(_parse_regel(r, scope_id) for r in _children(el, "regel"))


def _extract_leistungsschluessel(schema_el: etree._Element) -> tuple[tuple[str, ...], tuple[str, ...]]:
    xml_text = etree.tostring(schema_el, encoding="unicode")
    labeled: set[str] = set()
    for match in LSL_LABEL_RE.finditer(xml_text):
        tail = xml_text[match.end() : match.end() + 400]
        labeled.update(LSL_RE.findall(tail))

    schema_level: set[str] = set()
    for key in ("beschreibung", "definition", "bezug"):
        el = _child(schema_el, key)
        if el is not None:
            schema_level.update(LSL_RE.findall(_text(el) or ""))

    all_ids = set(LSL_RE.findall(xml_text))
    accepted = labeled | schema_level
    return tuple(sorted(accepted)), tuple(sorted(all_ids - accepted))


def _resolve_struktur_target(
    st: etree._Element,
) -> tuple[etree._Element | None, etree._Element | None]:
    ent = _child(st, "enthaelt")
    if ent is None:
        return None, None
    field_el = _child(ent, "datenfeld")
    group_el = _child(ent, "datenfeldgruppe")
    if field_el is None and group_el is None:
        local = _ln(ent)
        if local == "datenfeld":
            field_el = ent
        elif local == "datenfeldgruppe":
            group_el = ent
        else:
            field_el = _child(st, "datenfeld")
            group_el = _child(st, "datenfeldgruppe")
    return field_el, group_el


def _detect_xdf_version(ns: str) -> str | None:
    if "xdatenfelder_3" in ns:
        return "3.0.0"
    if "xdatenfelder_2" in ns or ns.endswith("xdatenfelder"):
        return "2.0"
    return None


def parse_xdf_bytes(raw: bytes, *, source_name: str = "<bytes>") -> ParsedSchema:
    root = etree.fromstring(raw)
    return _parse_root(root, source_name)


def parse_xdf_file(path: str | Path) -> ParsedSchema:
    path_str = str(path)
    root = etree.parse(path_str).getroot()
    return _parse_root(root, path_str)


def _parse_root(root: etree._Element, path_str: str) -> ParsedSchema:
    ns = etree.QName(root).namespace or ""
    schema_el = root if _ln(root) == "stammdatenschema" else next(
        (el for el in root.iter() if _ln(el) == "stammdatenschema"),
        None,
    )
    if schema_el is None:
        raise ValueError(f"No stammdatenschema element in {path_str}")

    schema_id, schema_version = _ident(schema_el)
    schema_name = _first_name(schema_el)
    schema_names = _all_names(schema_el)

    fields_seen: dict[FieldId, ParsedField] = {}
    groups_seen: dict[GroupId, ParsedGroup] = {}
    rules_seen: dict[RuleId, ParsedRule] = {}
    anzahl_counts: Counter[str] = Counter()
    max_depth = 0

    def remember_rules(rules: tuple[ParsedRule, ...]) -> None:
        for rule in rules:
            if rule.rule_id not in rules_seen:
                rules_seen[rule.rule_id] = rule

    def walk(container: etree._Element, depth: int, scope_id: str | None) -> tuple[StrukturNode, ...]:
        nonlocal max_depth
        max_depth = max(max_depth, depth)
        remember_rules(_collect_direct_regeln(container, scope_id))

        nodes: list[StrukturNode] = []
        for st in _children(container, "struktur"):
            anzahl = _text(_child(st, "anzahl")) or "?"
            anzahl_counts[anzahl] += 1
            field_el, group_el = _resolve_struktur_target(st)

            if field_el is not None:
                fid, fver = _ident(field_el)
                if not fid or not fver:
                    continue
                field_id = FieldId(fid, fver)
                field_rules = _collect_direct_regeln(field_el, fid)
                remember_rules(field_rules)
                if field_id not in fields_seen:
                    fields_seen[field_id] = ParsedField(
                        field_id=field_id,
                        name=_first_name(field_el),
                        names=_all_names(field_el),
                        feldart=_code_value(_child(field_el, "feldart")),
                        datentyp=_code_value(_child(field_el, "datentyp")),
                        praezisierung=_parse_praezisierung(field_el),
                        code_list=_code_list_ref(field_el),
                        inline_werte=_inline_werte(field_el),
                        rules=field_rules,
                    )
                nodes.append(StrukturNode(anzahl=anzahl, depth=depth, field_id=field_id))

            elif group_el is not None:
                gid, gver = _ident(group_el)
                if not gid or not gver:
                    continue
                group_id = GroupId(gid, gver)
                group_rules = _collect_direct_regeln(group_el, gid)
                remember_rules(group_rules)
                if group_id not in groups_seen:
                    groups_seen[group_id] = ParsedGroup(
                        group_id=group_id,
                        name=_first_name(group_el),
                        names=_all_names(group_el),
                        rules=group_rules,
                    )
                child_nodes = walk(group_el, depth + 1, gid)
                nodes.append(
                    StrukturNode(
                        anzahl=anzahl,
                        depth=depth,
                        group_id=group_id,
                        children=child_nodes,
                    )
                )

        return tuple(nodes)

    root_nodes = walk(schema_el, 1, schema_id)
    lsl_in_xml, lsl_unlabeled = _extract_leistungsschluessel(schema_el)

    return ParsedSchema(
        path=path_str,
        schema_id=schema_id,
        version=schema_version,
        name=schema_name,
        names=schema_names,
        xdf_version=_detect_xdf_version(ns),
        namespace=ns,
        root_nodes=root_nodes,
        fields=MappingProxyType(fields_seen),
        groups=MappingProxyType(groups_seen),
        regeln=tuple(rules_seen.values()),
        anzahl_counts=tuple(sorted(anzahl_counts.items())),
        max_nesting_depth=max_depth,
        leistungsschluessel_in_xml=lsl_in_xml,
        leistungsschluessel_unlabeled=lsl_unlabeled,
    )


def compute_stats(schema: ParsedSchema) -> dict[str, int | dict[str, int]]:
    datentyp_counts = Counter(f.datentyp for f in schema.fields.values() if f.datentyp)
    feldart_counts = Counter(f.feldart for f in schema.fields.values() if f.feldart)
    fields_with_codelist = sum(1 for f in schema.fields.values() if f.code_list is not None)
    fields_with_inline = sum(1 for f in schema.fields.values() if f.inline_werte)

    return {
        "field_count": len(schema.fields),
        "group_count": len(schema.groups),
        "max_depth": schema.max_nesting_depth,
        "regel_count": len(schema.regeln),
        "datentyp": dict(datentyp_counts),
        "feldart": dict(feldart_counts),
        "fields_with_codelist": fields_with_codelist,
        "fields_with_inline_werte": fields_with_inline,
        "anzahl": dict(schema.anzahl_counts),
    }
