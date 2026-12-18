#!/usr/bin/env python3
"""generate-linux-hardening-catalog.py — build the Linux hardening reference
catalog (CIS Distribution-Independent Linux 2.0.0) from vendored source data.

The source of truth is the CIS Distribution-Independent Linux Benchmark 2.0.0,
vendored in this repo as linux-bench's `cfg/2.0.0/definitions.yaml`
(data/linux-hardening/cis-2.0/). linux-bench (Aqua Security, Apache-2.0)
encodes the benchmark's control ids, titles, audits and remediations as YAML;
this generator renders those into a NIST-valid OSCAL catalog.

The control TEXT is CIS benchmark content (CIS retains copyright — see
metadata licence props / back-matter). linux-bench's Apache-2.0 audit/remediation
labelling also applies. This catalog is an unofficial, analyst-maintained
rendering for hardening planning; it does not certify compliance and CIS has
not reviewed it.

The vendored definitions.yaml nests some groups under their parent and flattens
others (major sections 2-6 are siblings of section-1 sub-groups). So instead of
trusting the container shape, this generator FLATTENS every node and rebuilds
the tree purely from the numeric id prefix: a node's parent is the node with
the longest id that is a proper prefix of its own. Nodes that have descendants
become OSCAL groups; nodes with no descendants become controls.

Derive, don't hand-edit: run this script to regenerate the committed catalog
from the vendored YAML. Run `--check` to assert the committed catalog is fresh
(byte-identical to this generation), as the offline CI gate does.

Usage:
    python scripts/generate-linux-hardening-catalog.py          # write
    python scripts/generate-linux-hardening-catalog.py --check  # freshness gate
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
SRC_DIR = os.path.join(REPO_ROOT, "data", "linux-hardening", "cis-2.0")
OUT_PATH = os.path.join(REPO_ROOT, "oscal", "linux-hardening.catalog.oscal.json")
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"

FACTS = {
    "title": "CIS Distribution-Independent Linux Benchmark 2.0.0 — Hardening Controls",
    "catalog-version": "1.0.0",
    "benchmark": "CIS Distribution-Independent Linux Benchmark 2.0.0",
    "benchmark-published": "2025-09-01T00:00:00Z",
    "benchmark-targets": "Linux (distribution-independent baseline: Debian, RHEL, Ubuntu, SUSE, and derived)",
    "status": "unofficial",
    "maintainer": "analyst-maintained",
    "verified-at": "2026-12-11",
    "linux-bench": "aquasecurity/linux-bench main / cfg/2.0.0 @ dd376accf0c1516f4365506b5d680c8f26c04e9b",
    "hashes": "data/linux-hardening/cis-2.0/SOURCES.sha256",
}

SRC_FILES = ["definitions.yaml"]


def _part(part_id: str, name: str, prose: str) -> dict:
    return {"id": part_id, "name": name, "prose": prose.strip()}


def flatten(root) -> dict:
    """Flatten every node reachable through 'checks'/'sub_checks'/'groups' keys
    into a dict keyed by its string id. Returns {id: {'description','audit',
    'remediation','scored','is_parent'}}."""
    nodes = {}

    def walk(node):
        nid = str(node.get("id"))
        effective_audit = (node.get("audit") or "").strip()
        effective_rem = (node.get("remediation") or "").strip()
        # sub_checks carry platform-specific audit/remediation VARIANTs of this
        # SAME control (wrapped as {'check': {...}}), not child controls.
        sub = node.get("sub_checks") or []
        for sc in sub:
            inner = sc.get("check") or {} if isinstance(sc, dict) else {}
            if not effective_audit:
                effective_audit = (inner.get("audit") or "").strip()
            if not effective_rem:
                effective_rem = (inner.get("remediation") or "").strip()
        entry = {
            "description": (node.get("description") or "").strip(),
            "audit": effective_audit,
            "remediation": effective_rem,
            "scored": node.get("scored"),
            "is_parent": False,
        }
        # real child controls live under 'checks' (and legacy 'groups')
        children = []
        for key in ("checks", "groups"):
            for c in node.get(key) or []:
                children.append(c)
        if children:
            entry["is_parent"] = True
        nodes[nid] = entry
        for c in children:
            walk(c)

    # top-level groups include the major sections (2-6) plus section-1 sub-groups
    for g in root.get("groups") or []:
        walk(g)
    return nodes


def is_divisor_prefix(small: str, big: str) -> bool:
    """True if small is a proper dot-prefix of big (e.g. '1.6.2' of '1.6.2.3')."""
    return big != small and big.startswith(small + ".")


def build():
    facts = dict(FACTS)
    data = yaml.safe_load(io.open(os.path.join(SRC_DIR, "definitions.yaml"), encoding="utf-8"))
    nodes = flatten(data)

    # implicit major section 1 from the doc header (id 1 / 'Initial Setup')
    doc_id = str(data.get("id"))          # '1'
    doc_desc = data.get("description") or ""  # 'Initial Setup'
    if doc_id not in nodes:
        nodes[doc_id] = {
            "description": doc_desc.strip(),
            "audit": "",
            "remediation": "",
            "scored": None,
            "is_parent": True,
        }

    # ---- rebuild tree from numeric id prefixes ----
    ids = sorted(nodes.keys(), key=lambda s: [int(x) if x.isdigit() else 99999 for x in s.split(".")])
    # parents_by_id: the longest proper id-prefix among all nodes
    parent_of = {}
    for nid in ids:
        best, best_len = None, -1
        for other in ids:
            if is_divisor_prefix(other, nid) and len(other) > best_len:
                best, best_len = other, len(other)
        parent_of[nid] = best

    # Build a tree: children_map[nid] -> [child nids]; controls = nodes w/o children
    children_map = {}
    for nid, par in parent_of.items():
        if par is not None:
            children_map.setdefault(par, []).append(nid)
            nodes[par]["is_parent"] = True

    # section ordering is implicit: 1,2,3,4,5,6 at the top
    def to_oscal_group(nid: str, depth: int = 0):
        entry = nodes[nid]
        kids = sorted(children_map.get(nid, []), key=lambda s: numeric_key(s))
        group_kids = [k for k in kids if nodes[k]["is_parent"]]
        leaf_kids = [k for k in kids if not nodes[k]["is_parent"]]
        out = {"id": f"cis-{nid}", "title": entry["description"] or nid}
        if group_kids and leaf_kids:
            # OSCAL forbids a group holding BOTH controls and subgroups. When the
            # real CIS tree mixes them (a section with both leaf controls and
            # sub-sections), wrap every leaf control into its own single-control
            # subgroup so the parent has only subgroups (same pattern as the k8s
            # etcd hoist).
            out["groups"] = [to_oscal_group(k) for k in group_kids] + [
                {"id": f"cis-{k}", "title": nodes[k]["description"] or k,
                 "controls": [to_oscal_control(k)]}
                for k in leaf_kids
            ]
        elif group_kids:
            out["groups"] = [to_oscal_group(k) for k in group_kids]
        elif leaf_kids:
            out["controls"] = [to_oscal_control(k) for k in leaf_kids]
        return out

    def to_oscal_control(nid: str):
        e = nodes[nid]
        cid = f"cis-{nid}"
        parts = [_part(f"{cid}-statement", "statement", e["description"])]
        rem = e["remediation"]
        if rem:
            parts.append(_part(f"{cid}-guidance", "guidance", rem))
        ctrl = {"id": cid, "title": e["description"] or nid, "parts": parts}
        if e["scored"] is not None:
            ctrl["props"] = [{"name": "scored", "value": "true" if e["scored"] else "false"}]
        return ctrl

    def numeric_key(s: str):
        return [int(x) if x.isdigit() else 10 ** 9 for x in s.split(".")]

    # Top-level sections = the doc node (1) plus major sections with no parent.
    top_ids = [doc_id] + sorted(
        [nid for nid, p in parent_of.items() if p is None and nid != doc_id],
        key=numeric_key,
    )
    groups = [to_oscal_group(nid) for nid in top_ids]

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
                    "via aquasecurity/linux-bench, Apache-2.0 audit labelling. OSCAL rendering "
                    "is unofficial and analyst-maintained; CIS has not reviewed it."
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
                    f"{facts['linux-bench']}, Apache-2.0 audit labelling. OSCAL rendering is "
                    f"{facts['status']} and {facts['maintainer']}; for hardening PLANNING and "
                    "assessment scoping only — does not certify compliance, not reviewed by CIS. "
                    "Verify each remediation against the current benchmark edition before acting."
                ),
            },
        ],
        "links": [
            {"href": "https://www.cisecurity.org/benchmark/linux", "rel": "source"},
            {"href": "https://access.cis.org/manageuser/", "rel": "canonical"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }

    resources = [
        {
            "uuid": rsrc1,
            "title": "CIS Distribution-Independent Linux Benchmark 2.0.0 (official)",
            "rlinks": [
                {"href": "https://www.cisecurity.org/benchmark/linux", "media-type": "text/html"},
            ],
        },
        {
            "uuid": rsrc2,
            "title": "linux-bench 2.0.0 configuration (vendored source data)",
            "rlinks": [
                {"href": "https://github.com/aquasecurity/linux-bench/tree/main/cfg/2.0.0", "media-type": "text/html"},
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
            ("OK: linux-hardening catalog matches vendored CIS Distribution-Independent Linux 2.0.0 data."
             if ok
             else "ERROR: linux-hardening catalog is stale. Run: python scripts/generate-linux-hardening-catalog.py")
        )
        return 0 if ok else 1
    with io.open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(want)
    print("Wrote oscal/linux-hardening.catalog.oscal.json (CIS Distribution-Independent Linux 2.0.0).")
    return 0


if __name__ == "__main__":
    sys.exit(main())