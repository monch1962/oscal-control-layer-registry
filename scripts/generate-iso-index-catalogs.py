#!/usr/bin/env python3
"""generate-iso-index-catalogs.py — build CC0 control-index OSCAL catalogs for
ISO/IEC 27017 and ISO/IEC 27701.

PROVENANCE / HONESTY GATE — this is an INDEX, not a full-standard rendering:
ISO/IEC 27017, 27018 and 27701 are sold, ISO/IEC-copyright standards. Their
normative control text is NOT freely redistributable, and no redistributable
machine encoding of it exists. What DOES exist (and is freely redistributable,
CC0) is a community control-index: the control code + control title (label) +
category, as published by the MONARC project (Jeremy Dannenmuller) in its
public referential objects. These catalogs therefore contain ONLY those
control identifiers and titles — the ISO normative requirement prose is
deliberately NOT included. They are for control scoping / crosswalking an
ISO-set, not for reading the standard's requirements.

EDITION PINNING: the CC0 community encodings cover the WITHDRAWN editions —
ISO/IEC 27017:2015 and ISO/IEC 27701:2019. Both were revised (27017:2026,
27701:2025) and control identifiers/structure change in the new editions, so
treat everything here as edition-specific and do not assume current-edition
equivalence. ISO/IEC 27018 has NO redistributable encoding -> handled as a gap
card, not a catalog (see cards/catalogs/Community/ISO-27018.md).

These catalogs are unofficial and analyst-maintained; CIS/ISO has not reviewed
them. For the authoritative requirements buy the standard from iso.org.

Usage:
    python scripts/generate-iso-index-catalogs.py 27017 [--check]
    python scripts/generate-iso-index-catalogs.py 27701 [--check]
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(REPO_ROOT, "data", "iso")
OUT_DIR = os.path.join(REPO_ROOT, "oscal")
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"

STD = {
    "27017": {
        "src": "iso-27017-control-index-mosp.json",
        "out": "iso-27017.catalog.oscal.json",
        "title": "ISO/IEC 27017:2015 control index — CC0 control identifiers/titles (not the normative text)",
        "standard": "ISO/IEC 27017:2015 Code of practice for information security controls for cloud services (withdrawn edition; superseded by 27017:2026)",
        "category": "ISO/IEC 27017 — cloud-service information security controls (control index)",
        "ordered": False,
        "published": "2015-01-01T00:00:00Z",
        "source_title": "MONARC MOSP object 5233 (CC0) — ISO/IEC 27017 control index",
        "source_url": "https://objects.monarc.lu/object/get/5233",
    },
    "27701": {
        "src": "iso-27701-control-index-mosp.json",
        "out": "iso-27701.catalog.oscal.json",
        "title": "ISO/IEC 27701:2019 control index — CC0 control identifiers/titles (not the normative text)",
        "standard": "ISO/IEC 27701:2019 Privacy information management — Requirements and guidelines (PIMS) (withdrawn edition; superseded by 27701:2025)",
        "category": "ISO/IEC 27701 — privacy information management controls (control index)",
        "ordered": False,
        "published": "2019-08-01T00:00:00Z",
        "source_title": "MONARC MOSP object 5230 (CC0) — ISO/IEC 27701 control index",
        "source_url": "https://objects.monarc.lu/object/get/5230",
    },
}
AUTHOR = "Jeremy Dannenmuller / MONARC project (CC0 referential)"


def _part(part_id, name, prose):
    return {"id": part_id, "name": name, "prose": prose.strip()}


def build(which: str) -> str:
    meta = STD[which]
    data = json.load(io.open(os.path.join(SRC_DIR, meta["src"]), encoding="utf-8"))
    values = data["values"]

    # source hash (whole iso/ tree) + deterministic uuids
    src_sha = hashlib.sha256()
    for fn in sorted(os.listdir(SRC_DIR)):
        p = os.path.join(SRC_DIR, fn)
        if os.path.isfile(p):
            src_sha.update(os.path.basename(p).encode())
            src_sha.update(io.open(p, "rb").read())
    src_sha = src_sha.hexdigest()[:16]
    digest = hashlib.sha256(src_sha.encode()).hexdigest()
    b3 = f"4{digest[12:15]}"
    b4 = f"8{digest[15:18]}"
    catalog_uuid = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:32]}"
    rsrc1 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}1"

    # group controls by category (control-index grouping: category -> controls)
    by_cat = {}
    for v in values:
        cid = f"iso{which}-{v['code']}"
        by_cat.setdefault(v["category"], []).append(
            {
                "id": cid,
                "title": v["label"],
                "parts": [_part(f"{cid}-index", "statement",
                                f"Control {v['code']}: {v['label']} (control index only — ISO normative text not included)")],
                "props": [
                    {"name": "status", "value": "unofficial"},
                    {"name": "maintainer", "value": "analyst-maintained"},
                    {"name": "iso-control-code", "value": v["code"]},
                    {"name": "edition", "value": which},
                ],
            }
        )
    groups = [{"id": f"iso{which}-cat-{i}", "title": cat,
               "controls": sorted(ctrls, key=lambda c: c["id"])}
              for i, (cat, ctrls) in enumerate(sorted(by_cat.items()))]

    provenance = (
        f"{meta['standard']}. This catalogue is a CC0 control-INDEX of {len(values)} "
        f"controls (code + title + category from {AUTHOR}); it intentionally does NOT "
        f"contain the ISO normative requirement text (that text is ISO/IEC-copyright and "
        f"is not redistributable). Edition-pinned to the withdrawn 2015/2019 edition; "
        f"control identifiers change in the current 2026/2025 editions. For planning/crosswalking "
        f"an ISO-aligned scope only; unofficial, not reviewed by ISO; buy the authoritative "
        f"standard from iso.org."
    )
    metadata = {
        "title": meta["title"],
        "published": meta["published"],
        "last-modified": "2026-12-12T00:00:00Z",
        "version": "1.0.0",
        "oscal-version": "1.2.3",
        "props": [
            {"name": "status", "value": "unofficial"},
            {"name": "maintainer", "value": "analyst-maintained"},
            {"name": "index-only", "value": "true"},
            {"name": "standard", "value": meta["standard"]},
            {"name": "category", "value": meta["category"]},
            {"name": "benchmark-sources-hash", "value": src_sha},
            {"name": "verified-at", "value": "2026-12-12"},
            {"name": "provenance", "value": provenance},
            {"name": "licence", "value": "Catalog content CC0 (public domain); source index CC0 (MONARC). ISO normative text is ISO/IEC-copyright and is intentionally not reproduced."},
        ],
        "links": [
            {"href": meta["source_url"], "rel": "source"},
            {"href": "https://www.iso.org/", "rel": "canonical"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }
    resources = [
        {"uuid": rsrc1, "title": meta["source_title"],
         "rlinks": [{"href": meta["source_url"], "media-type": "application/json"}]},
    ]
    doc = {"catalog": {"uuid": catalog_uuid, "metadata": metadata,
                       "groups": groups, "back-matter": {"resources": resources}}}
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def count_controls(groups):
    n = 0
    for g in groups:
        n += len(g.get("controls", []))
        n += count_controls(g.get("groups", []))
    return n


def main() -> int:
    args = [a for a in sys.argv[1:] if a != "--check"]
    check = "--check" in sys.argv
    if len(args) != 1 or args[0] not in STD:
        print("usage: generate-iso-index-catalogs.py {27017|27701} [--check]")
        return 2
    which = args[0]
    want = build(which)
    out = os.path.join(OUT_DIR, STD[which]["out"])
    if check:
        try:
            have = io.open(out, encoding="utf-8").read()
        except FileNotFoundError:
            have = ""
        ok = have == want
        print(f"OK: {out} matches vendored CC0 index source."
              if ok else f"ERROR: {out} stale. Run generate-iso-index-catalogs.py {which}")
        return 0 if ok else 1
    with io.open(out, "w", encoding="utf-8") as f:
        f.write(want)
    print(f"Wrote oscal/{STD[which]['out']} ({STD[which]['title']}, {count_controls(json.loads(want)['catalog']['groups'])} controls).")
    return 0


if __name__ == "__main__":
    sys.exit(main())