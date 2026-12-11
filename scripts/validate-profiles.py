#!/usr/bin/env python3
"""validate-profiles.py — validate the vendored OSCAL profiles under profiles/
against the pinned NIST OSCAL profile schema (v1.2.3) and confirm control-id
integrity against the catalogues they import.

Companion to validate-oscal.py (which gates the vendored *catalogues*). This
gates the *profiles*. It fails (exit 1) on any of:
  1. No NIST profile schema at schemas/oscal_profile_schema.json.
  2. A *.profile.oscal.json under profiles/ is not structurally valid OSCAL Profile
     JSON per the pinned schema.
  3. An import href does not resolve to a real catalogue file in this repo.
  4. A with-ids control selected by an import does not exist in that catalogue.
  5. An alter.control-id is not selected by any import (a modification can
     never target a control the profile does not bring into scope).

The NIST schemas use \\p{...} unicode-property regex escapes that Python's
stdlib `re` rejects on py3.11+. We override the `pattern` keyword to use the
`regex` module (pip install jsonschema regex), same as validate-oscal.py.

Run:    python scripts/validate-profiles.py
Depends on the vendored catalogues in oscal/ (validate-oscal.py can be run
first so the whole chain is green).
"""
from __future__ import annotations

import io
import json
import os
import sys

from jsonschema import Draft7Validator, FormatChecker, ValidationError
from jsonschema.validators import extend

try:
    import regex as _regex  # noqa: N813
except ImportError:  # pragma: no cover
    _regex = None

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROFILES_DIR = os.path.join(REPO_ROOT, "profiles")
SCHEMA_PATH = os.path.join(REPO_ROOT, "schemas", "oscal_profile_schema.json")


def _pattern_regex(validator, patrn, instance, schema):
    if not isinstance(instance, str) or _regex is None:
        return
    if _regex.search(patrn, instance) is None or not _regex.fullmatch(patrn, instance):
        yield ValidationError(f"{instance!r} does not match {patrn!r}")


def _resolve(href: str) -> str:
    """Profile hrefs are relative to profiles/ (e.g. ../oscal/catalog.json)."""
    return os.path.normpath(os.path.join(PROFILES_DIR, href))


def _catalog_ids(path: str) -> set[str]:
    """Collect every control id in a catalogue, recursing through nested groups."""
    ref = json.load(io.open(path, encoding="utf-8"))
    out: set[str] = set()

    def _walk(items):
        for g in items:
            for c in g.get("controls", []):
                out.add(c["id"])
            _walk(g.get("groups", []))

    if "catalog" in ref:
        _walk(ref["catalog"].get("groups", []))
    return out


def main() -> int:
    if not os.path.isfile(SCHEMA_PATH):
        print("validate-profiles: FAILED — missing schema at", SCHEMA_PATH)
        return 1
    schema = json.load(io.open(SCHEMA_PATH, encoding="utf-8"))
    NistValidator = extend(Draft7Validator, validators={"pattern": _pattern_regex})
    validator = NistValidator(schema, format_checker=FormatChecker())

    profiles = sorted(
        os.path.join(PROFILES_DIR, fn)
        for fn in os.listdir(PROFILES_DIR)
        if fn.endswith(".profile.oscal.json")
    )
    if not profiles:
        print("validate-profiles: FAILED — no *.profile.oscal.json found under", PROFILES_DIR)
        return 1

    failed = False
    for path in profiles:
        rel = os.path.relpath(path, REPO_ROOT).replace(os.sep, "/")
        doc = json.load(io.open(path, encoding="utf-8"))
        prof = doc.get("profile", {})
        errors = sorted(validator.iter_errors(doc), key=lambda e: list(e.path))
        if errors:
            failed = True
            print(f"FAIL {rel}: {len(errors)} schema error(s)")
            for e in errors[:10]:
                where = "/".join(str(p) for p in e.path) or "<root>"
                print(f"   - {where}: {e.message[:150]}")
            continue

        problems: list[str] = []
        selected: set[str] = set()
        for imp in prof.get("imports", []):
            src = _resolve(imp["href"])
            if not os.path.isfile(src):
                problems.append(f"import href {imp['href']!r} -> missing {src!r}")
                continue
            have = _catalog_ids(src)
            for sel in imp.get("include-controls", []):
                for cid in sel.get("with-ids", []):
                    selected.add(cid)
                    if cid not in have:
                        problems.append(
                            f"control {cid!r} not in {os.path.relpath(src, REPO_ROOT)}"
                        )
        for a in prof.get("modify", {}).get("alters", []):
            cid = a.get("control-id", "")
            if cid and cid not in selected:
                problems.append(f"alter targets {cid!r} but it is not selected by any import")

        if problems:
            failed = True
            print(f"FAIL {rel}: integrity check")
            for p in problems[:10]:
                print(f"   - {p}")
        else:
            print(
                f"OK   {rel}: valid OSCAL profile per NIST schema v1.2.3; "
                f"{len(selected)} selected controls, {len(prof.get('modify', {}).get('alters', []))} alters resolve"
            )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())