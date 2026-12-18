#!/usr/bin/env python3
"""generate-cloud-hardening-gcp-azure-catalogs.py — build the CIS Google Cloud
Platform and CIS Microsoft Azure Foundations hardening reference catalogs from
vendored source data.

The source of truth for each is the CIS Foundations Benchmark, vendored in this
repo as Prowler's Apache-2.0 framework file:
  GCP:  data/cloud-hardening/prowler-cis-gcp-5.0/cis_5.0_gcp.json
        (CIS Google Cloud Platform Foundations Benchmark v5.0.1, 93 controls)
  Azure:data/cloud-hardening/prowler-cis-azure-6.0/cis_6.0_azure.json
        (CIS Microsoft Azure Foundations Benchmark v6.0.0, 127 controls)
Prowler (prowler-cloud/prowler@5.54.0, Apache-2.0) encodes each benchmark's
control ids, sections, level/profile, automated/manual assessment status, and
the full remediation, audit and rationale prose per requirement; this
generator renders those into NIST-valid OSCAL catalogs.

The control TEXT is CIS benchmark content (CIS retains copyright — see metadata
licence props / back-matter). Prowler's Apache-2.0 license covers the framework
file (the machine-readable structure), not the benchmark prose itself. These
catalogs are unofficial, analyst-maintained renderings for hardening planning;
they do not certify compliance and CIS has not reviewed them. Same provenance
basis as the existing AWS catalog (oscal/aws-hardening.catalog.oscal.json).

Usage:
    python scripts/generate-cloud-hardening-gcp-azure-catalogs.py gcp     # GCP
    python scripts/generate-cloud-hardening-gcp-azure-catalogs.py azure   # Azure
    python scripts/generate-cloud-hardening-gcp-azure-catalogs.py gcp --check
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"

PROVIDERS = {
    "gcp": {
        "dir": "data/cloud-hardening/prowler-cis-gcp-5.0",
        "src": "cis_5.0_gcp.json",
        "out": "oscal/gcp-hardening.catalog.oscal.json",
        "facts": {
            "title": "CIS Google Cloud Platform Foundations Benchmark v5.0.1 — GCP Cloud Hardening Controls",
            "catalog-version": "1.0.0",
            "benchmark": "CIS Google Cloud Platform Foundations Benchmark v5.0.1",
            "benchmark-published": "2025-07-01T00:00:00Z",
            "benchmark-targets": "Google Cloud Platform (multi-account / organization hierarchy)",
            "prowler": "prowler-cloud/prowler v5.54.0 / prowler/compliance/gcp/cis_5.0_gcp.json",
            "cis-url": "https://www.cisecurity.org/benchmark/google_cloud_computing_platform",
            "json-url-tree": "https://github.com/prowler-cloud/prowler/tree/main/prowler/compliance/gcp",
            "verify-msg": "OK: gcp-hardening catalog matches vendored CIS GCP Foundations v5.0.1 data.",
            "stale-msg": "ERROR: gcp-hardening catalog is stale. Run: python scripts/generate-cloud-hardening-gcp-azure-catalogs.py gcp",
            "written-msg": "Wrote oscal/gcp-hardening.catalog.oscal.json (CIS GCP Foundations v5.0.1).",
        },
        "verified-at": "2026-12-11",
    },
    "azure": {
        "dir": "data/cloud-hardening/prowler-cis-azure-6.0",
        "src": "cis_6.0_azure.json",
        "out": "oscal/azure-hardening.catalog.oscal.json",
        "facts": {
            "title": "CIS Microsoft Azure Foundations Benchmark v6.0.0 — Azure Cloud Hardening Controls",
            "catalog-version": "1.0.0",
            "benchmark": "CIS Microsoft Azure Foundations Benchmark v6.0.0",
            "benchmark-published": "2025-11-15T00:00:00Z",
            "benchmark-targets": "Microsoft Azure (tenant / subscription architecture)",
            "prowler": "prowler-cloud/prowler v5.54.0 / prowler/compliance/azure/cis_6.0_azure.json",
            "cis-url": "https://www.cisecurity.org/benchmark/azure",
            "json-url-tree": "https://github.com/prowler-cloud/prowler/tree/main/prowler/compliance/azure",
            "verify-msg": "OK: azure-hardening catalog matches vendored CIS Azure Foundations v6.0.0 data.",
            "stale-msg": "ERROR: azure-hardening catalog is stale. Run: python scripts/generate-cloud-hardening-gcp-azure-catalogs.py azure",
            "written-msg": "Wrote oscal/azure-hardening.catalog.oscal.json (CIS Azure Foundations v6.0.0).",
        },
        "verified-at": "2026-12-11",
    },
}


def _part(part_id: str, name: str, prose: str) -> dict:
    return {"id": part_id, "name": name, "prose": prose.strip()}


def _num(s: str):
    """Numeric sort key for dotted ids, non-digit segments sort high."""
    return [int(x) if x.isdigit() else 10**9 for x in s.split(".")]


def build(provider: str) -> str:
    p = PROVIDERS[provider]
    facts = dict(p["facts"])
    verified = p["verified-at"]
    src_dir = os.path.join(REPO_ROOT, p["dir"])
    data = json.load(io.open(os.path.join(src_dir, p["src"]), encoding="utf-8"))
    reqs = data["Requirements"]

    # ---- extract controls, group metadata & numeric prefix hierarchy ----
    controls = {}
    section_title = {}
    subsection_title = {}
    for r in reqs:
        cuid = r["Id"]
        a = r["Attributes"][0] if r.get("Attributes") else {}
        major = cuid.split(".")[0]
        sec_label = a.get("Section") or major
        major_num = sec_label.split(" ", 1)[0] if sec_label.split(" ", 1)[0].isdigit() else major
        major_tit = sec_label.split(" ", 1)[1] if " " in sec_label else sec_label
        section_title[major_num] = major_tit
        sub = a.get("SubSection")
        if sub:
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
            title = sub if sub else (controls.get(nid, {}).get("title") or f"Section {nid}")
        out = {"id": f"cis-{nid}", "title": title}
        if kids and leaves:
            # OSCAL forbids a single group from holding both controls and
            # subgroups; hoist the leaf controls into one sibling subgroup so
            # their group ids do not collide with the controls they contain.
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
    src_sha = hashlib.sha256(io.open(os.path.join(src_dir, p["src"]), "rb").read()).hexdigest()[:16]
    digest = hashlib.sha256(src_sha.encode()).hexdigest()
    b3 = f"4{digest[12:15]}"
    b4 = f"8{digest[15:18]}"
    catalog_uuid = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:32]}"
    rsrc1 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}1"
    rsrc2 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}2"

    prov = (
        f"{facts['benchmark']}: machine-readable control inventory from "
        f"{facts['prowler']}, Apache-2.0 (framework file license; the benchmark "
        f"prose remains CIS-copyright). OSCAL rendering is unofficial and "
        f"analyst-maintained; for hardening PLANNING and assessment scoping only "
        f"— does not certify compliance, not reviewed by CIS. Verify each "
        f"remediation against the current benchmark edition before acting."
    )
    metadata = {
        "title": facts["title"],
        "published": facts["benchmark-published"],
        "last-modified": f"{verified}T00:00:00Z",
        "version": facts["catalog-version"],
        "oscal-version": "1.2.3",
        "props": [
            {"name": "status", "value": "unofficial"},
            {"name": "maintainer", "value": "analyst-maintained"},
            {
                "name": "licence",
                "value": (
                    "Control text is CIS benchmark content (CIS retains copyright); "
                    f"encoded via {facts['prowler']}, Apache-2.0 (framework-file licence). "
                    "OSCAL rendering is unofficial and analyst-maintained; CIS has not reviewed it."
                ),
            },
            {"name": "benchmark", "value": facts["benchmark"]},
            {"name": "benchmark-sources-hash", "value": src_sha},
            {"name": "benchmark-targets", "value": facts["benchmark-targets"]},
            {"name": "verified-at", "value": verified},
            {"name": "provenance", "value": prov},
        ],
        "links": [
            {"href": facts["cis-url"], "rel": "source"},
            {"href": "https://access.cis.org/manageuser/", "rel": "canonical"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }
    resources = [
        {
            "uuid": rsrc1,
            "title": f"{facts['benchmark']} (official)",
            "rlinks": [{"href": facts["cis-url"], "media-type": "text/html"}],
        },
        {
            "uuid": rsrc2,
            "title": f"Prowler {p['src']} (vendored source data)",
            "rlinks": [{"href": facts["json-url-tree"], "media-type": "text/html"}],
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
    args = [a for a in sys.argv[1:] if a != "--check"]
    check = "--check" in sys.argv
    if len(args) != 1 or args[0] not in PROVIDERS:
        print("usage: generate-cloud-hardening-gcp-azure-catalogs.py {gcp|azure} [--check]")
        return 2
    provider = args[0]
    p = PROVIDERS[provider]
    want = build(provider)
    if check:
        try:
            have = io.open(os.path.join(REPO_ROOT, p["out"]), encoding="utf-8").read()
        except FileNotFoundError:
            have = ""
        ok = have == want
        print(p["facts"]["verify-msg"] if ok else p["facts"]["stale-msg"])
        return 0 if ok else 1
    with io.open(os.path.join(REPO_ROOT, p["out"]), "w", encoding="utf-8") as f:
        f.write(want)
    print(p["facts"]["written-msg"])
    return 0


if __name__ == "__main__":
    sys.exit(main())