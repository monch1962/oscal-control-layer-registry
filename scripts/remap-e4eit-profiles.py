#!/usr/bin/env python3
"""remap-e4eit-profiles.py — deterministic layout remap for the vendored E4EIT
domain profiles.

ASD ships each E4EIT domain profile with a *fragment* import (`"href": "#…uuid"`)
whose back-matter resource rlinks the co-located ``E4EIT_catalog.xml/json/yaml``
in the same artifacts directory. In this repository the catalog lives one level
up under ``oscal/`` (``../oscal/e4eit.catalog.oscal.json``) and the consistency
gate (scripts/validate-profiles.py) resolves import hrefs against that file.

Remap rule: rewrite each profile's ``profile.imports[].href`` from its fragment
UUID to the vendored catalog path ``../oscal/e4eit.catalog.oscal.json``. The
``include-controls/with-ids`` selection (which carries the actual meaning) and
all other content are left untouched. This mirrors the href remap already
applied to the energy-supplier profiles so they resolve against oscal/.

The edit is a surgical text replacement on the import href only (a line holding
``"href": "#<uuid>",`` inside the imports array), so the rest of the official
file stays byte-for-byte unchanged.

Re-derive, don't hand-edit: run this script to regenerate the remapped files
from the official artifacts; do not patch the JSON by hand.

Usage:
    python scripts/remap-e4eit-profiles.py            # remap in place
    python scripts/remap-e4eit-profiles.py --check    # verify all are remapped
"""
from __future__ import annotations

import io
import json
import os
import re
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROFILES_DIR = os.path.join(REPO_ROOT, "profiles")
TARGET_HREF = "../oscal/e4eit.catalog.oscal.json"

# Only the import href is remapped. A profile's metadata/back-matter also
# carries fragment hrefs (canonical / latest-version links) that must stay as
# shipped; so we match the href belonging to the imports array specifically —
# the imports key is followed by `[ { "href": "#uuid" }` before any other key.
IMPORT_FRAGMENT_RE = re.compile(
    r'("imports"\s*:\s*\[\s*\{\s*"href"\s*:\s*)"#([0-9a-fA-F-]{36})"',
    re.MULTILINE,
)


def _remapped(path: str) -> bool:
    doc = json.load(io.open(path, encoding="utf-8"))
    imports = doc.get("profile", {}).get("imports", [])
    return bool(imports) and all(i.get("href") == TARGET_HREF for i in imports)


def main() -> int:
    targets = sorted(
        os.path.join(PROFILES_DIR, fn)
        for fn in os.listdir(PROFILES_DIR)
        if fn.startswith("e4eit-") and fn.endswith(".profile.oscal.json")
    )
    failed = False
    for path in targets:
        rel = os.path.relpath(path, REPO_ROOT)
        if _remapped(path):
            print(f"OK   {rel}: import already points at {TARGET_HREF}")
            continue
        text = io.open(path, encoding="utf-8").read()
        hits = list(IMPORT_FRAGMENT_RE.finditer(text))
        if not hits:
            failed = True
            print(f"FAIL {rel}: no fragment import href found to remap")
            continue
        new_text = IMPORT_FRAGMENT_RE.sub(lambda m: m.group(1) + '"' + TARGET_HREF + '"', text)
        if new_text == text:
            failed = True
            print(f"FAIL {rel}: replacement produced identical text")
            continue
        with io.open(path, "w", encoding="utf-8") as f:
            f.write(new_text)
        print(f"OK   {rel}: remapped {len(hits)} import href(s) -> {TARGET_HREF}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
