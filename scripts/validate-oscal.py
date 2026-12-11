#!/usr/bin/env python3
"""validate-oscal.py — validate every vendored OSCAL catalog (.oscal.json)
against the pinned NIST OSCAL catalog schema (v1.2.3) stored in schemas/.

This is the machine-readable-content gate, separate from validate-catalogs.py
which only checks index<->card<->source consistency. It fails (exit 1) on any
of:
  1. No NIST catalog schema at schemas/oscal_catalog_schema.json.
  2. A vendored *.catalog.oscal.json under oscal/ — or a *.resolved-catalog
     .oscal.json under profiles/resolved/ (the resolved-profile catalogs) — is
     not structurally valid OSCAL Catalog JSON per the pinned schema.

Filename convention: a NIST-valid OSCAL document ends in .oscal.json, with a
type segment before it (.catalog., .profile., .resolved-catalog.). This gate
covers the catalog-flavoured ones; validate-profiles.py covers .profile.oscal.json.

The NIST OSCAL schemas use \\p{...} unicode-property regex escapes that Python's
stdlib `re` rejects on py3.11+. We override the `pattern` keyword to use the
`regex` module (pip install jsonschema regex) so the schema validates as
published.

Like the other gates this runs offline (no network): schema and catalogs are
both vendored in the repo. Run:
    python scripts/validate-oscal.py
"""
from __future__ import annotations

import io
import json
import os
import sys

from jsonschema import Draft7Validator, FormatChecker, ValidationError
from jsonschema.validators import extend

try:
    import regex as _regex  # noqa: N813  (deliberately distinct from stdlib `re`)
except ImportError:  # pragma: no cover
    _regex = None

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OSCAL_DIR = os.path.join(REPO_ROOT, "oscal")
RESOLVED_DIR = os.path.join(REPO_ROOT, "profiles", "resolved")
SCHEMA_PATH = os.path.join(REPO_ROOT, "schemas", "oscal_catalog_schema.json")

CATALOG_SUFFIX = ".catalog.oscal.json"
RESOLVED_SUFFIX = ".resolved-catalog.oscal.json"


def _pattern_regex(validator, patrn, instance, schema):
    """Use the `regex` module for pattern/fullmatch so \\p{...} works."""
    if not isinstance(instance, str) or _regex is None:
        return
    if _regex.search(patrn, instance) is None or not _regex.fullmatch(patrn, instance):
        yield ValidationError(f"{instance!r} does not match {patrn!r}")


def main() -> int:
    if not os.path.isfile(SCHEMA_PATH):
        print("validate-oscal: FAILED — missing schema at", SCHEMA_PATH)
        return 1
    schema = json.load(io.open(SCHEMA_PATH, encoding="utf-8"))
    NistValidator = extend(Draft7Validator, validators={"pattern": _pattern_regex})
    validator = NistValidator(schema, format_checker=FormatChecker())

    targets = []
    for base in (OSCAL_DIR, RESOLVED_DIR):
        if not os.path.isdir(base):
            continue
        for fn in sorted(os.listdir(base)):
            if fn.endswith(CATALOG_SUFFIX) or fn.endswith(RESOLVED_SUFFIX):
                targets.append(os.path.join(base, fn))
    targets.sort()
    if not targets:
        print("validate-oscal: FAILED — no *.catalog.oscal.json / *.resolved-catalog.oscal.json found")
        return 1

    any_fail = False
    for path in targets:
        rel = os.path.relpath(path, REPO_ROOT).replace(os.sep, "/")
        doc = json.load(io.open(path, encoding="utf-8"))
        errors = sorted(validator.iter_errors(doc), key=lambda e: list(e.path))
        if not errors:
            print(f"OK   {rel}: valid OSCAL catalog per NIST schema v1.2.3")
            continue
        any_fail = True
        print(f"FAIL {rel}: {len(errors)} schema error(s)")
        for e in errors[:10]:
            where = "/".join(str(p) for p in e.path) or "<root>"
            print(f"   - {where}: {e.message[:150]}")
        if len(errors) > 10:
            print(f"     ...and {len(errors)-10} more")
    return 1 if any_fail else 0


if __name__ == "__main__":
    sys.exit(main())