#!/usr/bin/env python3
"""generate-windows-server-hardening-catalog.py — build the Windows Server
hardening reference catalog (CIS Microsoft Windows Server 2022) from vendored
source data.

The source of truth is ansible-lockdown's `Windows-2022-CIS` Ansible collection
(MIT licence) vendored in this repo (data/windows-server-hardening/cis-2022/).
It encodes the CIS benchmark's control ids, titles, auditable setting and
remediation as Ansible tasks, with `rule_<cuid>` tags and level (L1/L2),
automated/manual, NIST cross-reference tags. This generator renders those into a
NIST-valid OSCAL catalog.

The control TEXT is CIS benchmark content (CIS retains copyright — see metadata
licence props / back-matter). The Ansible encoding is MIT-licensed; the task
remediation is also derived from the CIS benchmark. This catalog is an
unofficial, analyst-maintained rendering for hardening planning; it does not
certify compliance, CIS has not reviewed it, and the vendored Ansible roles may
trail a newer CIS edition.

Derive, don't hand-edit: run this script to regenerate the committed catalog
from the vendored source. Run `--check` to assert freshness (byte-identical),
as the offline CI gate does.

Usage:
    python scripts/generate-windows-server-hardening-catalog.py          # write
    python scripts/generate-windows-server-hardening-catalog.py --check  # freshness gate
"""
from __future__ import annotations

import glob
import hashlib
import io
import json
import os
import re
import sys

import yaml

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(REPO_ROOT, "data", "windows-server-hardening", "cis-2022")
OUT_PATH = os.path.join(REPO_ROOT, "oscal", "windows-server-hardening.catalog.oscal.json")
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"

FACTS = {
    "title": "CIS Microsoft Windows Server 2022 Benchmark — Hardening Controls",
    "catalog-version": "1.0.0",
    "benchmark": "CIS Microsoft Windows Server 2022 Benchmark",
    "benchmark-published": "2025-05-01T00:00:00Z",
    "benchmark-targets": "Microsoft Windows Server 2022 (domain-controller / member-server profiles)",
    "status": "unofficial",
    "maintainer": "analyst-maintained",
    "verified-at": "2026-12-11",
    "ansible-lockdown": "ansible-lockdown/Windows-2022-CIS devel @ 6b437509699c8f68b85448ebf569d69f3c4ce116 (MIT)",
    "hashes": "data/windows-server-hardening/cis-2022/SOURCES.sha256",
}

# Major-section titles (CIS Microsoft Windows Server 2022 benchmark). These are
# the top-level benchmark section names; the Ansible source only labels the
# subsections, so the majors are pinned here.
_MAJOR_TITLES = {
    "1": "Account Policies",
    "2": "Local Policies",
    "5": "System Services",
    "9": "Windows Defender Firewall with Advanced Security",
    "17": "Advanced Audit Policy Configuration",
    "18": "Administrative Templates (Machine)",
    "19": "Administrative Templates (User)",
}

# Parent-group titles the source only labels via children (the source has no
# 'SECTION | 2.3 |' statement, only 2.3.1, 2.3.2, …). These come from the CIS
# Microsoft Windows Server 2022 benchmark's own section names.
_SECTION_FALLBACK_TITLES = {
    "2.3": "Security Options",
    "18.10": "System",
}

# Sub-section titles harvested from the source's 'SECTION | x | title' import
# statements. Keys are the CIS numeric prefix (e.g. '18.10.43'), value is title.
_SECTION_TITLES = _SECTION_FALLBACK_TITLES.copy()
_SECTION_FILES = sorted(
    glob.glob(os.path.join(SRC_DIR, "tasks", "section_*", "*.yml"))
)

for _f in _SECTION_FILES:
    try:
        _data = yaml.safe_load(io.open(_f, encoding="utf-8")) or []
    except Exception:
        continue
    if not isinstance(_data, list):
        _data = [_data]
    for _item in _data:
        if not isinstance(_item, dict):
            continue
        _nm = _item.get("name", "")
        _m = re.match(r"SECTION\s*\|\s*([0-9][0-9.a-z]*)\s*\|\s*(.+)", _nm)
        if _m:
            _SECTION_TITLES[_m.group(1)] = _m.group(2).strip()


def _num(s: str):
    return [int(x) if x and x.isdigit() else 10 ** 9 for x in s.split(".")]


def _section_title(prefix: str) -> str:
    return _SECTION_TITLES.get(prefix) or _SECTION_TITLES.get(f"{prefix}.x") or prefix


def _longest_title_prefix(cuid: str) -> str:
    """Return the deepest SECTION-title prefix that is a proper prefix of cuid.
    The ansible source labels subsections at differing depths (2.3, 2.3.1, …);
    using the longest available prefix recovers the real CIS hierarchy."""
    parts = cuid.split(".")
    best = ""
    for i in range(1, len(parts)):
        cand = ".".join(parts[:i])
        if cand in _SECTION_TITLES or f"{cand}.x" in _SECTION_TITLES:
            best = cand
        # keep stepping even past best, to reach the deepest title prefix
    return best or ".".join(parts[:2])


def _audience_tags(tags) -> set:
    s = set(str(t) for t in (tags or []))
    return s


def load_controls() -> dict:
    """Parse every section task file; return {cuid: {...}}."""
    out = {}
    for f in _SECTION_FILES:
        try:
            data = yaml.safe_load(io.open(f, encoding="utf-8")) or []
        except Exception:
            continue
        if not isinstance(data, list):
            data = [data]
        for item in data:
            if not isinstance(item, dict):
                continue
            nm = item.get("name", "")
            m = re.match(r"^\s*([0-9][0-9a-z.]*)\s*(?:\|\s*([A-Z]+)\s*\|\s*)?(.*)$", nm)
            if not m:
                continue
            cuid = m.group(1).strip()
            typ = m.group(2) or ""
            title = m.group(3).strip()
            if not cuid or cuid.lower().startswith("section"):
                continue
            tags = _audience_tags(item.get("tags"))
            entry = out.setdefault(
                cuid,
                {"title": "", "level": set(), "automated": False, "sections": set(),
                 "nist": set(), "type": ""},
            )
            if typ in ("PATCH", "AUDIT"):
                if not entry["title"]:
                    entry["title"] = title
                entry["type"] = typ
            else:
                if not entry["title"]:
                    entry["title"] = title
            if "level1-memberserver" in tags or "level1-domaincontroller" in tags:
                entry["level"].add("L1")
            if "level2-memberserver" in tags or "level2-domaincontroller" in tags:
                entry["level"].add("L2")
            if "automated" in tags:
                entry["automated"] = True
            entry["nist"].update(t for t in tags if t.startswith("NIST"))
            # derive section subsection-prefix from the cuid
            seg = cuid.split(".")
            pref2 = ".".join(seg[:2])
            entry["sections"].add(pref2)
    return out


def build():
    facts = dict(FACTS)
    controls = load_controls()

    def clean_title(cuid: str, title: str) -> str:
        # Drop the trailing audience/scope note the Ansible source appends after
        # ' | ' (e.g. '... DC Only | Domain Controller'). The CIS title is the
        # text before the first ' | '.
        head = title.split(" | ")[0].strip()
        return head or title.strip()

    # ---- build tree by recursive numeric-prefix nesting ----
    # Each control sits under the deepest SECTION-title prefix that is a proper
    # prefix of its id (recovering the real CIS hierarchy, e.g. 18.10.43.x under
    # 18.10.43, which itself nests under 18.10). Controls whose id has no titled
    # proper prefix sit directly under their major section's root group.
    groups = []
    major_order = sorted({cuid.split(".")[0] for cuid in controls}, key=lambda s: _num(s))

    def control_to_oscal(cuid: str):
        e = controls[cuid]
        cid = f"cis-{cuid}"
        title = clean_title(cuid, e["title"]) or cuid
        parts = [_part(f"{cid}-statement", "statement", title)]
        ctrl = {"id": cid, "title": title, "parts": parts}
        props = []
        if e["level"]:
            props.append({"name": "level", "value": ",".join(sorted(e["level"]))})
        if e["automated"]:
            props.append({"name": "assessment-type", "value": "automated"})
        else:
            props.append({"name": "assessment-type", "value": "manual"})
        if e["nist"]:
            props.append({"name": "nist-references", "value": ",".join(sorted(e["nist"]))})
        if props:
            ctrl["props"] = props
        return ctrl

    # Assign each control a nest-prefix chain = every titled-prefix along its id.
    control_prefix = {}  # cuid -> deepest titled prefix ('' means under major root)
    for cuid in controls:
        control_prefix[cuid] = _longest_title_prefix(cuid)

    # Build prefix -> {prefix-child} forest per major section.
    major_groups = {}  # major -> {'prefix': group-dict}

    def ensure_group(major: str, prefix: str):
        root = major_groups.setdefault(
            major, {"id": f"cis-{major}", "title": _MAJOR_TITLES.get(major) or _section_title(major) or f"Section {major}", "groups": {}}
        )
        if not prefix:
            return root
        node = root
        parts = prefix.split(".")
        # The major section is the root itself — only build nodes for the
        # second segment onward, chaining (e.g. 18.10.43 nests under 18.10).
        acc = parts[0]
        for part in parts[1:]:
            acc = f"{acc}.{part}"
            tit = _section_title(acc)
            nxt = node["groups"].setdefault(
                acc, {"id": f"cis-{acc}", "title": tit, "groups": {}}
            )
            node = nxt
        return node

    for major in major_order:
        for cuid, pref in control_prefix.items():
            if cuid.split(".")[0] != major:
                continue
            grp = ensure_group(major, pref)
            grp.setdefault("controls", []).append(control_to_oscal(cuid))

    def finalize_group(g) -> dict:
        # Recurse subs -> list, sort, drop empty 'groups'; leaf-only groups keep
        # 'controls'. If a group has both subs and controls (shouldn't after the
        # deepest-prefix nesting), hoist subs' controls up to avoid invalid OSCAL.
        subs = g.get("groups") or {}
        ctrls = sorted(g.get("controls") or [], key=lambda cx: _num(cx["id"][4:]))
        sub_nodes = [finalize_group(v) for k, v in sorted(subs.items(), key=lambda kv: _num(kv[0]))]
        out = {"id": g["id"], "title": g["title"]}
        if sub_nodes and ctrls:
            out["groups"] = sub_nodes
            out["groups"].append({"id": f"{g['id']}-controls", "title": g["title"], "controls": ctrls})
        elif sub_nodes:
            out["groups"] = sub_nodes
        elif ctrls:
            out["controls"] = ctrls
        return out

    for major in major_order:
        groups.append(finalize_group(major_groups[major]))

    # ---- source hash & deterministic uuids ----
    # Hash only the vendored task tree (source of the controls), so regeneration
    # is stable regardless of ancillary files (SOURCES.sha256, LICENSE, ...).
    src_sha = hashlib.sha256()
    for p in sorted(glob.glob(os.path.join(SRC_DIR, "tasks", "**", "*.yml"), recursive=True)):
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
                    "via the vendored ansible-lockdown task data, MIT licence. OSCAL rendering "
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
                    f"{facts['benchmark']}: derived from the vendored "
                    f"{facts['ansible-lockdown']} encoding, which carries MIT licence; "
                    f"the underlying control text is CIS benchmark content (CIS retains "
                    f"copyright). OSCAL rendering is {facts['status']} and "
                    f"{facts['maintainer']}; for hardening PLANNING and assessment "
                    "scoping only — does not certify compliance, not reviewed by CIS. "
                    "The vendored Ansible roles may trail a newer CIS edition; verify "
                    "against the current benchmark before acting."
                ),
            },
        ],
        "links": [
            {"href": "https://www.cisecurity.org/benchmark/microsoft_windows_server", "rel": "source"},
            {"href": "https://access.cis.org/manageuser/", "rel": "canonical"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }

    resources = [
        {
            "uuid": rsrc1,
            "title": "CIS Microsoft Windows Server 2022 Benchmark (official)",
            "rlinks": [
                {"href": "https://www.cisecurity.org/benchmark/microsoft_windows_server", "media-type": "text/html"},
            ],
        },
        {
            "uuid": rsrc2,
            "title": "ansible-lockdown Windows-2022-CIS (vendored source data)",
            "rlinks": [
                {"href": "https://github.com/ansible-lockdown/Windows-2022-CIS", "media-type": "text/html"},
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


def _part(part_id: str, name: str, prose: str) -> dict:
    return {"id": part_id, "name": name, "prose": prose.strip()}


def main() -> int:
    want = build()
    if "--check" in sys.argv:
        try:
            have = io.open(OUT_PATH, encoding="utf-8").read()
        except FileNotFoundError:
            have = ""
        ok = have == want
        print(
            ("OK: windows-server-hardening catalog matches vendored Windows-2022-CIS data."
             if ok
             else "ERROR: windows-server-hardening catalog is stale. Run: python scripts/generate-windows-server-hardening-catalog.py")
        )
        return 0 if ok else 1
    with io.open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(want)
    print("Wrote oscal/windows-server-hardening.catalog.oscal.json (CIS Windows Server 2022).")
    return 0


if __name__ == "__main__":
    sys.exit(main())