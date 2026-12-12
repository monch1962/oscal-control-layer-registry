#!/usr/bin/env python3
"""generate-pspf-catalog.py — build the PSPF Release 2026 reference catalog.

Renders an OSCAL catalog of the Australian Government Protective Security
Policy Framework (PSPF) Release 2026, from an analyst-authored source
(data/pspf/source.json). This is an analyst-maintained, UNOFFICIAL rendition.

PROVENANCE / HONESTY: the PSPF is Australian Government policy (Department of
Home Affairs), Crown-copyright, published as PDFs — it is NOT statutory text
(s.182A does not apply) and no redistributable machine encoding exists. The
source.json 'statement' fields are analyst PLAIN-LANGUAGE PARAPHRASES of each
requirement's intent, grounded in the pinned PSPF Release 2026 PDF and its
"List of Requirements" spreadsheet (both vendored + hashed). This catalogue is
for planning and assessment scoping only; it is not the authoritative
instrument, does not certify compliance, and is not endorsed by Home Affairs.
For the authoritative obligation read the pinned PSPF Release 2026 policy.

Two-clock provenance is kept: 'published' = PSPF Release 2026 issue date
(1 July 2026), 'last-modified' = render day. In-force requirement count is 220
(requirement numbers 1..223, excluding retired 91/92 and the un-rendered
numbering gap 113).

Usage:
    python scripts/generate-pspf-catalog.py [--check]
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(REPO_ROOT, "data", "pspf")
OUT_PATH = os.path.join(REPO_ROOT, "oscal", "pspf.catalog.oscal.json")
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"
CANONICAL = "https://www.protectivesecurity.gov.au/pspf-annual-release"

# Domain code -> canonical OSCAL name (order of appearance in the PSPF)
DOMAIN_ORDER = [
    ("GOV", "Governance"),
    ("RISK", "Risk"),
    ("INFO", "Information"),
    ("TECH", "Technology"),
    ("PER", "Personnel"),
    ("PHYS", "Physical"),
]
DOMAIN_NAME = dict(DOMAIN_ORDER)
# Control id stem
STEM = "pspf"


def _part(part_id: str, name: str, prose: str) -> dict:
    return {"id": part_id, "name": name, "prose": prose.strip()}


def build() -> str:
    src = json.load(io.open(os.path.join(SRC_DIR, "source.json"), encoding="utf-8"))
    reqs = src["requirements"]

    # ---- source hash & deterministic uuids (whole pspf/ tree) ----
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
    rsrc2 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}2"

    # ---- group/control ids ----
    def grp_id(parts):  # parts = ("GOV","01") or ("GOV",) or ("GOV","01","leaf?")
        return f"{STEM}-g-" + "-".join(parts)

    def ctrl_id(num: int) -> str:
        return f"{STEM}-{num:04d}"

    # group the requirements by domain, preserving section order
    # section_number was stripped in source.json; re-derive from section number order
    domain_sections = {}
    bynum = {}
    for r in reqs:
        bynum[r["number"]] = r
    # rebuild section_number from known mapping (section grid is stable)
    SECTION_MAP = {
        "WoAG Protective Security Roles": "01", "Entity Protective Security Roles and Responsibilities": "02",
        "Security Planning, Incidents and Training": "03", "Protective Security Reporting": "04",
        "Security Risk Management": "05", "Third Party Risk Management": "06",
        "Countering Foreign Interference and Espionage": "07", "Contingency Planning": "08",
        "Classifications and Caveats": "09", "Information Holdings": "10", "Information Disposal": "11",
        "Information Sharing": "12", "Technology Lifecycle Management": "13", "Cyber Security Strategies": "14",
        "Cyber Security Programs": "15", "Pre-Employment Eligibility": "16", "Access to Resources": "17",
        "Security Clearances": "18", "Personnel Security Vetting Process": "19",
        "Maintenance and Ongoing Assessment": "21", "Separation": "22",
        "Physical Security Lifecycle": "23", "Security Zones": "24",
        "Physical Security Measures and Controls": "25",
    }
    for r in reqs:
        r["_secnum"] = SECTION_MAP.get(r["section"])
        domain_sections.setdefault(r["domain"], {})
        domain_sections[r["domain"]].setdefault(r["_secnum"], []).append(r)

    # ---- build nested groups: domain -> section -> controls ----
    def to_control(r) -> dict:
        cid = ctrl_id(r["number"])
        parts = [_part(f"{cid}-statement", "statement", r["statement"])]
        props = [
            {"name": "status", "value": "unofficial"},
            {"name": "maintainer", "value": "analyst-maintained"},
            {"name": "requirement", "value": f"Requirement {r['number']:04d}"},
            {"name": "domain", "value": r["domain"]},
            {"name": "obligation-paragraph", "value": str(r["number"])},
            {"name": "applicability", "value": r.get("applicability") or "All entities"},
        ]
        for key, name in (("start_date", "start-date"), ("decision", "decision"),
                          ("qtype", "reporting-question-type"),
                          ("qmandatory", "reporting-mandatory"),
                          ("qscored", "reporting-scored")):
            if r.get(key):
                props.append({"name": name, "value": str(r[key])})
        return {
            "id": cid,
            "class": "obligation",
            "title": r["statement"],
            "parts": parts,
            "props": props,
        }

    def to_section(snum, rows) -> dict:
        sec_title = rows[0]["section"]
        return {
            "id": f"{grp_id((rows[0]['domain'], snum))}",
            "title": f"{snum}. {sec_title}" if snum else sec_title,
            "controls": [to_control(r) for r in sorted(rows, key=lambda x: x["number"])],
        }

    groups = []
    for dcode, dname in DOMAIN_ORDER:
        if dcode not in domain_sections:
            continue
        secs = domain_sections[dcode]
        section_groups = []
        for snum in sorted(secs, key=lambda s: int(s)):
            section_groups.append(to_section(snum, secs[snum]))
        groups.append({
            "id": grp_id((dcode,)),
            "title": dname,
            "groups": section_groups,
        })

    # ---- metadata ----
    fmt = lambda d: f"{d}T00:00:00Z"
    props = [
        {"name": "status", "value": "unofficial"},
        {"name": "maintainer", "value": "analyst-maintained"},
        {"name": "authority", "value": "Australian Government — Department of Home Affairs"},
        {"name": "framework", "value": "Australian Government Protective Security Policy Framework, Release 2026"},
        {"name": "published", "value": fmt("2026-07-01")},
        {"name": "verified-at", "value": "2026-12-11"},
        {"name": "requirement-count", "value": str(len(reqs))},
        {"name": "benchmark-sources-hash", "value": src_sha},
        {
            "name": "provenance",
            "value": (
                "Analyst-maintained, unofficial paraphrase catalogue of the PSPF Release 2026 "
                "(Crown-copyright Australian Government policy, Department of Home Affairs; NOT "
                "statutory text). The 'statement' fields are analyst plain-language paraphrases of "
                "each numbered PSPF requirement's intent, grounded in the pinned PSPF Release 2026 "
                "policy and its List of Requirements; they do NOT reproduce the policy text. For "
                "planning/assessment scoping only — not the authoritative instrument, does not "
                "certify compliance, not endorsed by Home Affairs. For the authoritative obligation "
                "read the pinned PDF at protectivesecurity.gov.au. Two-clock: 'published' is the "
                "Release 2026 issue date (1 Jul 2026), 'last-modified' is the render date. In-force "
                "count 220 requirements."
            ),
        },
        {
            "name": "licence",
            "value": (
                "Catalog content: CC0 (public domain), analyst-authored. The underlying PSPF "
                "remains subject to Commonwealth (Crown) copyright; this catalog does not reproduce "
                "the policy's text."
            ),
        },
    ]
    metadata = {
        "title": "Protective Security Policy Framework Release 2026 — analyst-maintained OSCAL catalogue",
        "published": fmt("2026-07-01"),
        "last-modified": fmt("2026-12-11"),
        "version": "1.0.0",
        "oscal-version": "1.2.3",
        "props": props,
        "links": [
            {"href": CANONICAL, "rel": "source"},
            {"href": "https://www.protectivesecurity.gov.au/", "rel": "canonical"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }
    resources = [
        {
            "uuid": rsrc1,
            "title": "PSPF Release 2026 (authoritative, Department of Home Affairs)",
            "rlinks": [{"href": CANONICAL, "media-type": "text/html"}],
        },
        {
            "uuid": rsrc2,
            "title": "PSPF Release 2026 — vendored policy PDF (source data, pinned)",
            "rlinks": [{"href": "data/pspf/pspf-release-2026.pdf", "media-type": "application/pdf"}],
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


def count_controls(groups):
    n = 0
    for g in groups:
        n += len(g.get("controls", []))
        n += count_controls(g.get("groups", []))
    return n


def main() -> int:
    want = build()
    if "--check" in sys.argv:
        try:
            have = io.open(OUT_PATH, encoding="utf-8").read()
        except FileNotFoundError:
            have = ""
        ok = have == want
        print(
            "OK: pspf catalog matches vendored analyst source data."
            if ok
            else "ERROR: pspf catalog is stale. Run: python scripts/generate-pspf-catalog.py"
        )
        return 0 if ok else 1
    with io.open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(want)
    print("Wrote oscal/pspf.catalog.oscal.json (PSPF Release 2026).")
    return 0


if __name__ == "__main__":
    sys.exit(main())