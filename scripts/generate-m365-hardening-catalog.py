#!/usr/bin/env python3
"""generate-m365-hardening-catalog.py — build the CIS Microsoft 365 Foundations
Benchmark reference catalog.

Source of truth: the CIS Microsoft 365 Foundations Benchmark, vendored as
Prowler's Apache-2.0 framework file:
  data/cloud-hardening/prowler-cis-m365-7.0/cis_7.0_m365.json
  (CIS Microsoft 365 Foundations Benchmark v7.0.0, 160 controls)
Prowler (prowler-cloud/prowler@5.54.0, Apache-2.0) encodes each benchmark
control's id, section/subsection, profile (E3/E5 Level 1/2), automated/manual
assessment status, and full remediation/audit/rationale prose; this generator
renders those into a NIST-valid OSCAL catalog.

The control TEXT is CIS benchmark content (CIS retains copyright — see metadata
licence props / back-matter). Prowler's Apache-2.0 license covers the framework
file (the machine-readable structure), not the benchmark prose itself. These
catalogs are unofficial, analyst-maintained renderings for hardening planning;
they do not certify compliance and CIS has not reviewed them. Same provenance
basis as the existing AWS/GCP/Azure cloud-hardening catalogs.

Usage:
    python scripts/generate-m365-hardening-catalog.py [--check]
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import re
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"
SRC_DIR = os.path.join(REPO_ROOT, "data", "cloud-hardening", "prowler-cis-m365-7.0")
SRC = "cis_7.0_m365.json"
OUT = os.path.join(REPO_ROOT, "oscal", "m365-hardening.catalog.oscal.json")

FACTS = {
    "title": "CIS Microsoft 365 Foundations Benchmark v7.0.0 — M365 Cloud Hardening Controls",
    "catalog-version": "1.0.0",
    "benchmark": "CIS Microsoft 365 Foundations Benchmark v7.0.0",
    "benchmark-published": "2025-10-01T00:00:00Z",
    "benchmark-targets": "Microsoft 365 (Exchange Online, SharePoint Online, OneDrive for Business, Teams, Power BI/Fabric, Microsoft Entra ID, Intune, Purview)",
    "prowler": "prowler-cloud/prowler v5.54.0 / prowler/compliance/m365/cis_7.0_m365.json",
    "cis-url": "https://www.cisecurity.org/benchmark/microsoft_365",
    "json-url-tree": "https://github.com/prowler-cloud/prowler/tree/main/prowler/compliance/m365",
    "verify-msg": "OK: m365-hardening catalog matches vendored CIS M365 Foundations v7.0.0 data.",
    "stale-msg": "ERROR: m365-hardening catalog is stale. Run: python scripts/generate-m365-hardening-catalog.py",
    "written-msg": "Wrote oscal/m365-hardening.catalog.oscal.json (CIS M365 Foundations v7.0.0).",
}
VERIFIED_AT = "2026-12-11"


def _part(part_id: str, name: str, prose: str) -> dict:
    return {"id": part_id, "name": name, "prose": prose.strip()}


def _num(s: str):
    return [int(x) if x.isdigit() else 10**9 for x in s.split(".")]


def build() -> str:
    data = json.load(io.open(os.path.join(SRC_DIR, SRC), encoding="utf-8"))
    reqs = data["Requirements"]

    controls = {}
    section_title = {}
    subsection_title = {}
    for r in reqs:
        cuid = r["Id"]
        a = r["Attributes"][0] if r.get("Attributes") else {}
        major = cuid.split(".")[0]
        sec = a.get("Section") or major
        mtok = sec.split(" ", 1)[0] if sec.split(" ", 1)[0].isdigit() else major
        section_title[mtok] = sec.split(" ", 1)[1] if " " in sec else sec
        sub = a.get("SubSection")
        if sub:
            subsection_title[cuid.rpartition(".")[0]] = sub
        profile = a.get("Profile") or "E3 Level 1"
        edition = "E3" if profile.startswith("E3") else ("E5" if profile.startswith("E5") else "E3")
        level_number = "1" if profile.endswith("Level 1") else "2"
        controls[cuid] = {
            "title": (r.get("Description") or "").strip(),
            "statement": (a.get("Description") or (r.get("Description") or "")).strip(),
            "rationale": (a.get("RationaleStatement") or "").strip(),
            "remediation": (a.get("RemediationProcedure") or "").strip(),
            "audit": (a.get("AuditProcedure") or "").strip(),
            "impact": (a.get("ImpactStatement") or "").strip(),
            "profile": profile,
            "edition": edition,
            "level": level_number,
            "assessment": (a.get("AssessmentStatus") or "Manual").strip(),
            "checks": list(sorted(r.get("Checks") or [])),
        }

    ids = sorted(controls.keys(), key=_num)

    def all_prefixes(cuid: str):
        parts = cuid.split(".")
        return [".".join(parts[:i]) for i in range(1, len(parts))]

    prefix_children = {}
    parent_of = {}
    for cuid in ids:
        pfx = all_prefixes(cuid)
        if pfx:
            parent_of[cuid] = pfx[-1]
            for pnum in pfx:
                prefix_children.setdefault(pnum, set()).add(cuid)
    group_children = {}
    all_prefs = set()
    for cuid in ids:
        all_prefs.update(all_prefixes(cuid))
    for pnum in all_prefs:
        pp = all_prefixes(pnum)
        if pp:
            group_children.setdefault(pp[-1], set()).add(pnum)
    top_prefs = sorted({cuid.split(".")[0] for cuid in ids}, key=_num)

    def children_of(pnum: str):
        kids = sorted(group_children.get(pnum, set()), key=_num)
        leaves = sorted([c for c in prefix_children.get(pnum, set())
                         if parent_of.get(c) == pnum], key=_num)
        return kids, leaves

    def to_oscal_control(cuid: str) -> dict:
        e = controls[cuid]
        cid = f"cis-m365-{cuid}"
        parts = [_part(f"{cid}-statement", "statement", e["statement"])]
        if e["rationale"]:
            parts.append(_part(f"{cid}-rationale", "guidance", e["rationale"]))
        if e["impact"]:
            parts.append(_part(f"{cid}-impact", "guidance", e["impact"]))
        if e["remediation"]:
            parts.append(_part(f"{cid}-remediation", "guidance", e["remediation"]))
        if e["audit"]:
            parts.append(_part(f"{cid}-assessment", "assessment", e["audit"]))
        ctrl = {
            "id": cid,
            "title": e["title"] or cuid,
            "parts": parts,
            "props": [
                {"name": "profile", "value": e["profile"]},
                {"name": "edition", "value": e["edition"]},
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
        parts = cuid.split(".")
        best = ""
        for i in range(1, len(parts) + 1):
            cand = ".".join(parts[:i])
            if cand in subsection_title:
                best = subsection_title[cand]
        return best

    def to_oscal_group(nid: str, depth: int = 0) -> dict:
        kids, leaves = children_of(nid)
        if depth == 0 and "." not in nid:
            title = major_title(nid)
        else:
            sub = subsection_title_for(nid)
            title = sub if sub else (controls.get(nid, {}).get("title") or nid)
        out = {"id": f"cis-m365-{nid}", "title": title}
        if kids and leaves:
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
    src_sha = hashlib.sha256(io.open(os.path.join(SRC_DIR, SRC), "rb").read()).hexdigest()[:16]
    digest = hashlib.sha256(src_sha.encode()).hexdigest()
    b3 = f"4{digest[12:15]}"
    b4 = f"8{digest[15:18]}"
    catalog_uuid = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:32]}"
    rsrc1 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}1"
    rsrc2 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}2"

    prov = (
        f"{FACTS['benchmark']}: machine-readable control inventory from "
        f"{FACTS['prowler']}, Apache-2.0 (framework file license; the benchmark "
        f"prose remains CIS-copyright). OSCAL rendering is unofficial and "
        f"analyst-maintained; for hardening PLANNING and assessment scoping only "
        f"— does not certify compliance, not reviewed by CIS. Verify each "
        f"remediation against the current benchmark edition before acting."
    )
    metadata = {
        "title": FACTS["title"],
        "published": FACTS["benchmark-published"],
        "last-modified": f"{VERIFIED_AT}T00:00:00Z",
        "version": FACTS["catalog-version"],
        "oscal-version": "1.2.3",
        "props": [
            {"name": "status", "value": "unofficial"},
            {"name": "maintainer", "value": "analyst-maintained"},
            {
                "name": "licence",
                "value": (
                    "Control text is CIS benchmark content (CIS retains copyright); encoded "
                    f"via {FACTS['prowler']}, Apache-2.0 (framework-file licence). OSCAL "
                    "rendering is unofficial and analyst-maintained; CIS has not reviewed it."
                ),
            },
            {"name": "benchmark", "value": FACTS["benchmark"]},
            {"name": "benchmark-sources-hash", "value": src_sha},
            {"name": "benchmark-targets", "value": FACTS["benchmark-targets"]},
            {"name": "verified-at", "value": VERIFIED_AT},
            {"name": "provenance", "value": prov},
        ],
        "links": [
            {"href": FACTS["cis-url"], "rel": "source"},
            {"href": "https://access.cis.org/manageuser/", "rel": "canonical"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }
    resources = [
        {
            "uuid": rsrc1,
            "title": f"{FACTS['benchmark']} (official)",
            "rlinks": [{"href": FACTS["cis-url"], "media-type": "text/html"}],
        },
        {
            "uuid": rsrc2,
            "title": f"Prowler {SRC} (vendored source data)",
            "rlinks": [{"href": FACTS["json-url-tree"], "media-type": "text/html"}],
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
            have = io.open(OUT, encoding="utf-8").read()
        except FileNotFoundError:
            have = ""
        ok = have == want
        print(FACTS["verify-msg"] if ok else FACTS["stale-msg"])
        return 0 if ok else 1
    with io.open(OUT, "w", encoding="utf-8") as f:
        f.write(want)
    print(FACTS["written-msg"])
    return 0


if __name__ == "__main__":
    sys.exit(main())