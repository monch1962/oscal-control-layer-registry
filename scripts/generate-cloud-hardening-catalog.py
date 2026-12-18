#!/usr/bin/env python3
"""generate-cloud-hardening-catalog.py — build the CIS Amazon Web Services
Foundations hardening reference catalog from vendored source data.

The source of truth is the CIS Amazon Web Services Foundations Benchmark v7.1.0,
vendored in this repo as Prowler's Apache-2.0 framework file
`prowler/compliance/aws/cis_7.0_aws.json` (data/cloud-hardening/prowler-cis-7.0/).
Prowler (prowler-cloud/prowler, Apache-2.0) encodes the benchmark's control ids,
sections, level/profile, automated/manual assessment status, and the full
remediation, audit and rationale prose per requirement; this generator renders
those into a NIST-valid OSCAL catalog.

The control TEXT is CIS benchmark content (CIS retains copyright — see metadata
licence props / back-matter). Prowler's Apache-2.0 license covers the framework
file (the machine-readable structure), not the benchmark prose itself. This
catalog is an unofficial, analyst-maintained rendering for hardening planning;
it does not certify compliance and CIS has not reviewed it.

Structure: Prowler records one Requirements[] entry per CIS control. Each has an
'Id' ('2.1.1'), a 'Description' (short title), 'Checks' (the implementing
Prowler check ids) and a single 'Attributes' dict carrying Section, SubSection,
Profile ('Level 1'/'Level 2'), AssessmentStatus ('Automated'/'Manual'),
Description (full statement), RationaleStatement, RemediationProcedure,
AuditProcedure, ImpactStatement, DefaultValue and References. Numeric-prefix
nesting of ids builds the OSCAL group tree; Section/SubSection titles enrich it.

Derive, don't hand-edit: run this script to regenerate the committed catalog
from the vendored JSON. Run `--check` to assert the committed catalog is fresh
(byte-identical to this generation), as the offline CI gate does.

Usage:
    python scripts/generate-cloud-hardening-catalog.py          # write
    python scripts/generate-cloud-hardening-catalog.py --check  # freshness gate
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(REPO_ROOT, "data", "cloud-hardening", "prowler-cis-7.0")
OUT_PATH = os.path.join(REPO_ROOT, "oscal", "aws-hardening.catalog.oscal.json")
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"

FACTS = {
    "title": "CIS Amazon Web Services Foundations Benchmark v7.1.0 — Cloud Hardening Controls",
    "catalog-version": "1.0.0",
    "benchmark": "CIS Amazon Web Services Foundations Benchmark v7.1.0",
    "benchmark-published": "2025-10-01T00:00:00Z",
    "benchmark-targets": "Amazon Web Services (multi-account / AWS Organizations architecture)",
    "status": "unofficial",
    "maintainer": "analyst-maintained",
    "verified-at": "2026-12-11",
    "prowler": "prowler-cloud/prowler v5.54.0 / prowler/compliance/aws/cis_7.0_aws.json",
    "hashes": "data/cloud-hardening/prowler-cis-7.0/SOURCES.sha256",
}

SRC_FILES = ["cis_7.0_aws.json"]


def _part(part_id: str, name: str, prose: str) -> dict:
    return {"id": part_id, "name": name, "prose": prose.strip()}


def _num(s: str):
    """Numeric sort key for dotted ids, non-digit segments sort high."""
    return [int(x) if x.isdigit() else 10**9 for x in s.split(".")]


def build() -> str:
    facts = dict(FACTS)
    data = json.load(io.open(os.path.join(SRC_DIR, "cis_7.0_aws.json"), encoding="utf-8"))
    reqs = data["Requirements"]

    # ---- extract controls, group metadata & numeric prefix hierarchy ----
    controls = {}      # cuid -> control node data
    section_title = {} # '2' -> 'Identity and Access Management'
    subsection_title = {}  # '3.1' -> 'Simple Storage Service (S3)'
    for r in reqs:
        cuid = r["Id"]
        a = r["Attributes"][0] if r.get("Attributes") else {}
        major = cuid.split(".")[0]
        sec_label = a.get("Section") or major
        # '2 Identity and Access Management' -> title; keep number separately
        major_num = sec_label.split(" ", 1)[0] if sec_label.split(" ", 1)[0].isdigit() else major
        major_tit = sec_label.split(" ", 1)[1] if " " in sec_label else sec_label
        section_title[major_num] = major_tit
        sub = a.get("SubSection")
        if sub:
            # '3.1 Simple Storage Service (S3)' -> title 'Simple Storage Service (S3)'
            if sub.split(" ", 1)[0].isdigit():
                sub_tit = sub.split(" ", 1)[1]
            else:
                sub_tit = sub
            subsection_title[cuid.rpartition(".")[0]] = sub_tit
        level = a.get("Profile") or "Level 1"
        level_num = "1" if level == "Level 1" else "2"
        controls[cuid] = {
            "title": (r.get("Description") or "").strip(),
            "statement": (a.get("Description") or (r.get("Description") or "")).strip(),
            "rationale": (a.get("RationaleStatement") or "").strip(),
            "remediation": (a.get("RemediationProcedure") or "").strip(),
            "audit": (a.get("AuditProcedure") or "").strip(),
            "impact": (a.get("ImpactStatement") or "").strip(),
            "level": level_num,
            "assessment": (a.get("AssessmentStatus") or "Manual").strip(),
            "checks": list(sorted(r.get("Checks") or [])),
        }

    ids = sorted(controls.keys(), key=_num)

    # ---- synthesise the numeric-prefix tree ----
    # CIS id '2.1.1' nests 2 -> 2.1 -> 2.1.1, but Prowler carries no control
    # (and often no intermediate) for '2' or '2.1' — those levels exist only as
    # structure. Build every dotted prefix that any control id shares; a prefix
    # that is not itself a control becomes a synthetic OSCAL group.
    def all_prefixes(cuid: str):
        parts = cuid.split(".")
        return [".".join(parts[:i]) for i in range(1, len(parts))]

    prefix_children = {}   # prefix -> set of its non-prefix descendants (leaf controls)
    parent_of = {}         # control id -> its immediate parent prefix
    for cuid in ids:
        pfx = all_prefixes(cuid)
        if pfx:
            parent_of[cuid] = pfx[-1]
            for i, p in enumerate(pfx):
                prefix_children.setdefault(p, set()).add(cuid)
    # build the tree root->... for synthetic groups
    group_children = {}    # prefix -> set of child prefixes (structural)
    all_prefs = set()
    for cuid in ids:
        all_prefs.update(all_prefixes(cuid))
    for p in all_prefs:
        # a child prefix is a shorter prefix of p (immediately shorter)
        pp = all_prefixes(p)
        if pp:
            group_children.setdefault(pp[-1], set()).add(p)
    # top-level sections = the distinct single-segment prefixes (2,3,4,5,6,7)
    top_prefs = sorted({cuid.split(".")[0] for cuid in ids}, key=_num)
    # final group map: prefix -> sorted child prefixes + sorted leaf controls
    def children_of(p: str):
        kids = sorted(group_children.get(p, set()), key=_num)
        leaves = sorted([c for c in prefix_children.get(p, set())
                         if parent_of.get(c) == p], key=_num)
        return kids, leaves

    def to_oscal_control(cuid: str) -> dict:
        e = controls[cuid]
        cid = f"cis-{cuid}"
        parts = [_part(f"{cid}-statement", "statement", e["statement"])]
        if e["rationale"]:
            parts.append(_part(f"{cid}-rationale", "guidance", e["rationale"]))
        if e["remediation"]:
            parts.append(_part(f"{cid}-remediation", "guidance", e["remediation"]))
        if e["audit"]:
            parts.append(_part(f"{cid}-assessment", "assessment", e["audit"]))
        ctrl = {
            "id": cid,
            "title": e["title"] or cuid,
            "parts": parts,
            "props": [
                {"name": "level", "value": e["level"]},
                {"name": "assessment-type", "value": e["assessment"].lower()},
            ],
        }
        if e["checks"]:
            ctrl["props"].append({"name": "prowler-checks",
                                  "value": ",".join(e["checks"])})
        return ctrl

    def major_title(major: str) -> str:
        return section_title.get(major, f"Section {major}")

    def subsection_title_for(cuid: str) -> str:
        # Harvested subsection titles are stored against their full prefix
        # (e.g. '3.1' -> 'Simple Storage Service (S3)'). Return the title for the
        # longest prefix of cuid that has one — including cuid itself.
        parts = cuid.split(".")
        best = ""
        for i in range(1, len(parts) + 1):
            cand = ".".join(parts[:i])
            if cand in subsection_title:
                best = subsection_title[cand]
        return best

    def to_oscal_group(nid: str, depth: int = 0) -> dict:
        kids, leaves = children_of(nid)
        # title: a top-level section (no parent prefix, 1 segment) uses Section
        # title; deeper groups use harvested SubSection title when available.
        if depth == 0 and "." not in nid:
            title = major_title(nid)
        else:
            sub = subsection_title_for(nid)
            title = sub if sub else (controls.get(nid, {}).get("title") or f"Section {nid}")
        out = {"id": f"cis-{nid}", "title": title}
        if kids and leaves:
            # OSCAL forbids a group from holding both controls and subgroups;
            # hoist the leaf controls into one sibling subgroup so their group
            # ids do not collide with the controls they contain.
            out["groups"] = [to_oscal_group(k, depth + 1) for k in kids] + [{
                "id": f"{out['id']}-controls",
                "title": f"{title} — controls",
                "controls": [to_oscal_control(k) for k in leaves],
            }]
        elif kids:
            out["groups"] = [to_oscal_group(k, depth + 1) for k in kids]
        elif leaves:
            out["controls"] = [to_oscal_control(k) for k in leaves]
        return out

    groups = [to_oscal_group(p) for p in top_prefs]

    # ---- source hash & deterministic uuids ----
    src_sha = hashlib.sha256()
    for fn in SRC_FILES:
        src_sha.update(io.open(os.path.join(SRC_DIR, fn), "rb").read())
    src_sha = src_sha.hexdigest()[:16]

    mhash = hashlib.sha256()
    mhash.update(src_sha.encode())
    digest = mhash.hexdigest()
    b3 = f"4{digest[12:15]}"
    b4 = f"8{digest[15:18]}"
    catalog_uuid = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:32]}"
    rsrc1 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}1"
    rsrc2 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}2"

    prov = (
        f"{facts['benchmark']}: machine-readable control inventory from "
        f"{facts['prowler']}, Apache-2.0 (framework file license; the benchmark "
        f"prose remains CIS-copyright). OSCAL rendering is {facts['status']} and "
        f"{facts['maintainer']}; for hardening PLANNING and assessment scoping only "
        f"— does not certify compliance, not reviewed by CIS. Verify each "
        f"remediation against the current benchmark edition before acting."
    )
    metadata = {
        "title": facts["title"],
        "published": facts["benchmark-published"],
        "last-modified": f"{facts['verified-at']}T00:00:00Z",
        "version": facts["catalog-version"],
        "oscal-version": "1.2.3",
        "props": [
            {"name": "status", "value": facts["status"]},
            {"name": "maintainer", "value": facts["maintainer"]},
            {
                "name": "licence",
                "value": (
                    "Control text is CIS benchmark content (CIS retains copyright); encoded "
                    f"via {facts['prowler']}, Apache-2.0 (framework-file licence). OSCAL "
                    "rendering is unofficial and analyst-maintained; CIS has not reviewed it."
                ),
            },
            {"name": "benchmark", "value": facts["benchmark"]},
            {"name": "benchmark-sources-hash", "value": src_sha},
            {"name": "benchmark-targets", "value": facts["benchmark-targets"]},
            {"name": "verified-at", "value": facts["verified-at"]},
            {"name": "provenance", "value": prov},
        ],
        "links": [
            {"href": "https://www.cisecurity.org/benchmark/amazon_web_services",
             "rel": "source"},
            {"href": "https://access.cis.org/manageuser/", "rel": "canonical"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }
    resources = [
        {
            "uuid": rsrc1,
            "title": "CIS Amazon Web Services Foundations Benchmark v7.1.0 (official)",
            "rlinks": [
                {"href": "https://www.cisecurity.org/benchmark/amazon_web_services",
                 "media-type": "text/html"},
            ],
        },
        {
            "uuid": rsrc2,
            "title": "Prowler cis_7.0_aws.json (vendored source data)",
            "rlinks": [
                {"href": "https://github.com/prowler-cloud/prowler/tree/main/prowler/compliance/aws",
                 "media-type": "text/html"},
            ],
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
    want = build()
    if "--check" in sys.argv:
        try:
            have = io.open(OUT_PATH, encoding="utf-8").read()
        except FileNotFoundError:
            have = ""
        ok = have == want
        print(
            ("OK: aws-hardening catalog matches vendored CIS AWS Foundations v7.1.0 data."
             if ok
             else "ERROR: aws-hardening catalog is stale. Run: python scripts/generate-cloud-hardening-catalog.py")
        )
        return 0 if ok else 1
    with io.open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(want)
    print("Wrote oscal/aws-hardening.catalog.oscal.json (CIS AWS Foundations v7.1.0).")
    return 0


if __name__ == "__main__":
    sys.exit(main())