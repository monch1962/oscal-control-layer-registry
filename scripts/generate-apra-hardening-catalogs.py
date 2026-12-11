#!/usr/bin/env python3
"""generate-apra-hardening-catalogs.py — build the APRA CPS 234 (Information
Security) and CPS 230 (Operational Risk Management) reference catalogs.

These are analyst-maintained, unofficial renditions of two Australian Prudential
Regulation Authority prudential standards. Unlike the CIS hardening catalogs
(vendored Apache/MIT machine-readable source), no redistributable machine
encoding of an APRA standard exists — the standards are published as regulator
PDFs (Crown copyright). Following the repo's CIRMP/SOCI analyst-maintained
precedent, this generator renders an *analyst-authored* structured source
(data/apra-hardening/<std>/source.json) whose statements PARAPHRASE each
paragraph's intent in plain language.

IMPORTANT (honesty / provenance): the source.json 'statement' fields are
analyst paraphrases, NOT a reproduction of Crown-copyright regulator text.
This catalogue is for planning and assessment scoping only; it does not
certify compliance, replaces legal advice, nor claims APRA authorship or
endorsement. For the authoritative obligation read the source standard at
the 'canonical_url' in each source. Two-clock provenance is kept: 'published'
= the standard's commencement/registration date, 'last-modified' = render day.

Usage:
    python scripts/generate-apra-hardening-catalogs.py cps-234 [--check]
    python scripts/generate-apra-hardening-catalogs.py cps-230 [--check]
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# which standard to build: id -> (out filename, canonical OSCAL title)
STD_DIR = os.path.join(REPO_ROOT, "data", "apra-hardening")
OUT_PATH = os.path.join(REPO_ROOT, "oscal")
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"

STD_TITLES = {
    "cps-234": "APRA Prudential Standard CPS 234 Information Security — analyst-maintained OSCAL catalogue",
    "cps-230": "APRA Prudential Standard CPS 230 Operational Risk Management — analyst-maintained OSCAL catalogue",
}


def _part(part_id: str, name: str, prose: str) -> dict:
    return {"id": part_id, "name": name, "prose": prose.strip()}


def build(which: str) -> str:
    src_dir = os.path.join(STD_DIR, which)
    src = json.load(io.open(os.path.join(src_dir, "source.json"), encoding="utf-8"))
    meta = src["source"]
    # ensure the OSCAL catalog ids are letter-leading: 'cps234-13.1' etc.
    stem = which.replace("-", "")

    # ---- source hash & deterministic uuids ----
    src_sha = hashlib.sha256()
    for fn in sorted(os.listdir(src_dir)):
        p = os.path.join(src_dir, fn)
        if os.path.isfile(p):
            src_sha.update(os.path.basename(p).encode())
            src_sha.update(io.open(p, "rb").read())
    src_sha = src_sha.hexdigest()[:16]

    mhash = hashlib.sha256()
    mhash.update(src_sha.encode())
    digest = mhash.hexdigest()
    b3 = f"4{digest[12:15]}"
    b4 = f"8{digest[15:18]}"
    catalog_uuid = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:32]}"
    rsrc1 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}1"
    rsrc2 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}2"

    # ---- control ids ----
    def ctrl_id(cit: str) -> str:
        # '13' -> 'cps234-13'; '53' -> 'cps230-53'. Group ids reused as parent.
        return f"{stem}-{cit}"

    def to_oscal_control(c) -> dict:
        cit = str(c["citation"])
        cid = ctrl_id(cit)
        parts = [_part(f"{cid}-statement", "statement", c["statement"])]
        if c.get("guidance"):
            parts.append(_part(f"{cid}-guidance", "guidance", c["guidance"]))
        ctrl = {
            "id": cid,
            "class": "obligation",
            "title": c["title"],
            "parts": parts,
            "props": [
                {"name": "status", "value": "unofficial"},
                {"name": "maintainer", "value": "analyst-maintained"},
                {"name": "citation", "value": f"{meta['title']}, para {cit}"},
                {"name": "obligation-paragraph", "value": cit},
            ],
        }
        return ctrl

    def grp_id(gid: str) -> str:
        # Group ids must be unique from control ids document-wide. A group
        # node's id is its first paragraph, so a group and its first control
        # would collide; use a distinct '-g' stem for groups.
        return f"{stem}-g-{str(gid)}"

    def to_oscal_group(g) -> dict:
        ctrls = [to_oscal_control(c) for c in g.get("controls", [])]
        subs = [to_oscal_group(s) for s in g.get("groups", [])]
        out = {"id": grp_id(g["id"]), "title": g["title"]}
        if subs and ctrls:
            out["groups"] = subs
            # avoid mixed subgroup+control at same level
            out["groups"].append({"id": grp_id(g["id"]), "title": g["title"], "controls": ctrls})
        elif subs:
            out["groups"] = subs
        elif ctrls:
            out["controls"] = ctrls
        return out

    groups = [to_oscal_group(g) for g in src["groups"]]

    # ---- metadata (two-clock provenance) ----
    fmt = lambda d: f"{d}T00:00:00Z"
    props = [
        {"name": "status", "value": "unofficial"},
        {"name": "maintainer", "value": "analyst-maintained"},
        {"name": "authority", "value": meta["authority"]},
        {"name": "standard", "value": meta["title"]},
        {"name": "legislation-id", "value": meta["legislation_id"]},
        {
            "name": "commenced",
            "value": fmt(meta["commenced"]),
        },
        {"name": "verified-at", "value": meta["verified_at"]},
        {"name": "benchmark-sources-hash", "value": src_sha},
        {
            "name": "provenance",
            "value": (
                f"Analyst-maintained, unofficial paraphrase catalogue of {meta['title']} "
                f"({meta['legislation_id']}). Statements PARAPHRASE each paragraph's intent "
                f"in plain language for planning/assessment scoping; they are NOT a reproduction "
                f"of the Crown-copyright regulator text. Does not certify compliance, is not "
                f"legal advice, and APRA has not reviewed it. For the authoritative obligation "
                f"read {meta['canonical_url']}. Two-clock: 'commenced' is the standard's date, "
                f"'last-modified' is the render date."
            ),
        },
        {
            "name": "licence",
            "value": (
                "Catalog content: CC0 (public domain), analyst-authored. "
                "Underlying prudential standard remains subject to Commonwealth (Crown) "
                "copyright / APRA terms of use; this catalog does not reproduce the standard's text."
            ),
        },
    ]
    metadata = {
        "title": STD_TITLES[which],
        "published": fmt(meta["commenced"]),
        "last-modified": fmt(meta["verified_at"]),
        "version": "1.0.0",
        "oscal-version": "1.2.3",
        "props": props,
        "links": [
            {"href": meta["canonical_url"], "rel": "source"},
            {"href": f"https://www.legislation.gov.au/{meta['legislation_id']}", "rel": "canonical"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }
    resources = [
        {
            "uuid": rsrc1,
            "title": f"{meta['title']} (authoritative, APRA)",
            "rlinks": [{"href": meta["canonical_url"], "media-type": "text/html"}],
        },
        {
            "uuid": rsrc2,
            "title": f"{meta['title']} — legislation.gov.au",
            "rlinks": [{"href": f"https://www.legislation.gov.au/{meta['legislation_id']}", "media-type": "text/html"}],
        },
    ]
    doc = {
        "catalog": {
            "uuid": catalog_uuid,
            "metadata": metadata,
            "groups": groups,
            "back-matter": {"resources": resources},
        }
    }
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    which = None
    for a in sys.argv[1:]:
        if not a.startswith("--"):
            which = a
    if which not in STD_TITLES:
        print(f"Specify a standard: {', '.join(STD_TITLES)}")
        return 2
    out = os.path.join(OUT_PATH, f"{which}.catalog.oscal.json")
    want = build(which)
    if "--check" in sys.argv:
        try:
            have = io.open(out, encoding="utf-8").read()
        except FileNotFoundError:
            have = ""
        ok = have == want
        print(
            f"OK: {which} catalog matches vendored analyst source data."
            if ok
            else f"ERROR: {which} catalog is stale. Run: python scripts/generate-apra-hardening-catalogs.py {which}"
        )
        return 0 if ok else 1
    with io.open(out, "w", encoding="utf-8") as f:
        f.write(want)
    print(f"Wrote oscal/{os.path.basename(out)} ({STD_TITLES[which]}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())