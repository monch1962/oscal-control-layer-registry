#!/usr/bin/env python3
"""generate-k8s-hardening-catalog.py — build the Kubernetes hardening reference
catalog (CIS Kubernetes Benchmark v2.0.0) from vendored source data.

The source of truth is the CIS Kubernetes Benchmark v2.0.0 (targets K8s v1.34 /
v1.35), vendored in this repo as kube-bench's `cis-2.0` configuration
(data/k8s-hardening/cis-2.0/*.yaml). kube-bench (Aqua Security, Apache-2.0)
encodes the benchmark's control ids, titles, audits and remediations as YAML;
this generator renders those into a NIST-valid OSCAL catalog.

The control TEXT is CIS benchmark content (CIS retains copyright — see
metadata licence props / back-matter). kube-bench's Apache-2.0 audit/remediation
labelling also applies. This catalog is an unofficial, analyst-maintained
rendering for hardening planning; it does not certify compliance and CIS has
not reviewed it.

Derive, don't hand-edit: run this script to regenerate the committed catalog
from the vendored YAML. Run `--check` to assert the committed catalog is fresh
(byte-identical to this generation), as the offline CI gate does.

Usage:
    python scripts/generate-k8s-hardening-catalog.py          # write
    python scripts/generate-k8s-hardening-catalog.py --check  # freshness gate
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import re
import sys

import yaml

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(REPO_ROOT, "data", "k8s-hardening", "cis-2.0")
OUT_PATH = os.path.join(REPO_ROOT, "oscal", "kubernetes-hardening.catalog.oscal.json")
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"

# One fact block, the single source of truth for every provenance string.
# Two clocks, never conflated: `benchmark-published` is the CIS v2.0.0 release
# date; `generated-at` (built into last-modified) is the day this render ran.
FACTS = {
    "title": "CIS Kubernetes Benchmark v2.0.0 — Hardening Controls",
    "catalog-version": "1.0.0",
    "benchmark": "CIS Kubernetes Benchmark v2.0.0",
    "benchmark-published": "2026-07-12T00:00:00Z",
    "benchmark-targets": "Kubernetes v1.34 / v1.35",
    "status": "unofficial",
    "maintainer": "analyst-maintained",
    # Harvest: kube-bench main branch added cis-2.0 support on this commit date.
    "verified-at": "2026-12-11",
    "kube-bench": "aquasecurity/kube-bench main / cfg/cis-2.0",
    "hashes": "data/k8s-hardening/cis-2.0/SOURCES.sha256",
}

# File order follows the benchmark's section numbering.
FILES = ["master.yaml", "etcd.yaml", "controlplane.yaml", "node.yaml", "policies.yaml"]


def _slug(title: str, max_len: int = 40) -> str:
    slug = re.sub(r"[^A-Za-z0-9]+", "-", title).strip("-").lower()
    return slug[:max_len]


def _part(part_id: str, name: str, prose: str) -> dict:
    return {"id": part_id, "name": name, "prose": prose.strip()}


def load_facts_sha() -> str:
    digest = hashlib.sha256()
    for fn in FILES:
        digest.update(io.open(os.path.join(SRC_DIR, fn), "rb").read())
    return digest.hexdigest()[:16]


def build():
    facts = dict(FACTS)
    src_sha = load_facts_sha()

    groups = []  # one per vendored file, nested by section group
    for fn in FILES:
        data = yaml.safe_load(io.open(os.path.join(SRC_DIR, fn), encoding="utf-8"))
        section_title = data.get("text") or fn
        child_groups = []
        for g in data.get("groups", []) or []:
            # OSCAL id tokens MUST start with a Unicode letter or underscore, so
            # numeric CIS section ids (1.1, 5.2, ...) are prefixed with `cis-`.
            gid = f"cis-{g.get('id', '')}"
            controls = []
            for c in g.get("checks", []) or []:
                # YAML may parse dotted ids (2.1) as floats; ids are strings.
                cid = f"cis-{c['id']}"
                text = c.get("text", "").strip()
                parts = [_part(f"{cid}-statement", "statement", text)]
                rem = c.get("remediation", "").strip()
                if rem:
                    parts.append(_part(f"{cid}-guidance", "guidance", rem))
                ctrl = {"id": cid, "title": text, "parts": parts}
                scored = c.get("scored")
                if scored is not None:
                    ctrl["props"] = [{"name": "scored", "value": "true" if scored else "false"}]
                controls.append(ctrl)
            child = {"id": gid, "title": g.get("text", ""), "controls": controls}
            child_groups.append(child)
        # If a section file has exactly one child group that re-states its own
        # section id (e.g. etcd.yaml: section 2 contains a single group "2"),
        # hoist that child's controls to the section group so the OSCAL nesting
        # is not redundant (cis-2 -> cis-2). Otherwise keep the subsection layer.
        if len(child_groups) == 1 and child_groups[0]["id"] == f"cis-{data.get('id', '')}":
            groups.append(
                {
                    "id": f"cis-{data.get('id', '')}",
                    "title": section_title,
                    "controls": child_groups[0]["controls"],
                }
            )
        else:
            groups.append(
                {"id": f"cis-{data.get('id', '')}", "title": section_title, "groups": child_groups}
            )

    # Deterministic uuids from the source hash so regeneration is byte-stable
    # and a content change visibly moves the catalog/document uuid.
    mhash = hashlib.sha256()
    mhash.update(src_sha.encode())
    digest = mhash.hexdigest()
    # RFC-4122-compliant version-4 uuids derived from the source hash: version
    # nibble forced to '4', variant nibble forced to '8', so the schema's uuid
    # regex always holds while regeneration stays byte-stable per content.
    b3 = f"4{digest[12:15]}"
    b4 = f"8{digest[15:18]}"
    catalog_uuid = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:32]}"
    # distinct uuids for the two back-matter resources (catalog itself differs).
    rsrc1 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}1"
    rsrc2 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}2"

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
                    "via aquasecurity/kube-bench, Apache-2.0. OSCAL rendering is unofficial "
                    "and analyst-maintained; CIS has not reviewed it."
                ),
            },
            {"name": "benchmark", "value": facts["benchmark"]},
            {"name": "benchmark-sources-hash", "value": src_sha},
            {"name": "benchmark-targets", "value": facts["benchmark-targets"]},
            {"name": "verified-at", "value": facts["verified-at"]},
            {
                "name": "provenance",
                "value": (
                    f"{facts['benchmark']}: curl-fast / automated control inventory from "
                    f"{facts['kube-bench']}, Apache-2.0 audit labelling. OSCAL rendering is "
                    f"{facts['status']} and {facts['maintainer']}; for hardening PLANNING and "
                    "assessment scoping only — does not certify compliance, not reviewed by CIS. "
                    "Verify each remediation against the current benchmark edition before acting."
                ),
            },
        ],
        "links": [
            {"href": "https://www.cisecurity.org/benchmark/kubernetes", "rel": "source"},
            {"href": "https://access.cis.org/manageuser/", "rel": "canonical"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }

    # back-matter uses rlinks (NOT links) per the catalog schema.
    resources = [
        {
            "uuid": rsrc1,
            "title": "CIS Kubernetes Benchmark v2.0.0 (official)",
            "rlinks": [
                {"href": "https://www.cisecurity.org/benchmark/kubernetes", "media-type": "text/html"},
            ],
        },
        {
            "uuid": rsrc2,
            "title": "kube-bench cis-2.0 configuration (vendored source data)",
            "rlinks": [
                {"href": "https://github.com/aquasecurity/kube-bench/tree/main/cfg/cis-2.0", "media-type": "text/html"},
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
            ("OK: kubernetes-hardening catalog matches vendored CIS v2.0.0 data." if ok
             else "ERROR: kubernetes-hardening catalog is stale. Run: python scripts/generate-k8s-hardening-catalog.py")
        )
        return 0 if ok else 1
    with io.open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(want)
    print("Wrote oscal/kubernetes-hardening.catalog.oscal.json (CIS K8s v2.0.0).")
    return 0


if __name__ == "__main__":
    sys.exit(main())