#!/usr/bin/env python3
"""generate-essential-energy-resolved.py — regenerate the Essential Energy
vulnerability-and-patch resolved OSCAL catalog from its profile + source
catalogues, deterministically (the repo's "re-derive, don't hand-edit" rule and
the ``--check`` gate used by the other generate-*.py scripts).

The resolved catalog must be derivable from committed inputs alone, so a future
assessor can regenerate it byte-for-byte after touching the profile or a source
catalogue. Sources of truth:

  * Selection — WHICH controls the profile pulls in, and the alter (added props)
    on CIRMP-S8A. Determined by running ``oscal-cli resolve --profile ...``
    (the proven resolution engine): its emitted id-set is the oracle for what
    to include, and its CIRMP-S8A props already carry the alter. We do NOT take
    full control bodies from ``resolve`` output because it drops ``class``,
    ``parts[].props`` and ``links`` that the committed catalog preserves.
  * Bodies — each control's full content (props/parts/links) comes VERBATIM
    from the vendored source catalogues (oscal/cirmp-rules..., oscal/aescsf-...),
    so nothing is re-typed by hand and drift cannot creep into the prose.

Determinism: the metadata stamps a fixed baseline date (DATE below), and
``resolvedCatalog`` in oscal-cli derives a stable uuid from the profile path +
version, so regeneration is byte-identical.

Usage (mirrors the other generate-*.py gates):
    python scripts/generate-essential-energy-resolved.py             # (re)write
    python scripts/generate-essential-energy-resolved.py --check    # fail if drift

Requirements: the oscal-cli binary at OSCAL_CLI (default
~/Projects/oscal-cli/bin/oscal-cli) must be built. jsonschema+regex are only
needed by the sibling validate-*.py gates, not this one.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import subprocess
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROFILE_ABS = os.path.join(REPO_ROOT, "profiles", "essential-energy-vuln-patch.profile.oscal.json")
OUT_ABS = os.path.join(REPO_ROOT, "profiles", "resolved", "essential-energy-vuln-patch.resolved-catalog.oscal.json")

# Control id -> which vendored catalogue supplies its body (path relative to
# REPO_ROOT).
CONTROL_SOURCE = {
    "CIRMP-S8A": "oscal/cirmp-rules.catalog.oscal.json",
    "threat-1l": "oscal/aescsf-v2.catalog.oscal.json",
    "asset-1g": "oscal/aescsf-v2.catalog.oscal.json",
    "asset-3d": "oscal/aescsf-v2.catalog.oscal.json",
    "asset-4e": "oscal/aescsf-v2.catalog.oscal.json",
}

# Emitted group order and the EXACT control order within each group. This is
# the deterministic document structure (independent of oscal-cli's resolve
# emit order, which is not a stable contract we want to depend on).
GROUPS = [
    {
        "id": "cyber-and-information-security-enhanced",
        "title": "Cyber and information security (enhanced)",
        "controls": ["CIRMP-S8A"],
    },
    {
        "id": "vulnerability-and-patch-capability",
        "title": "Vulnerability & patch management capability (AESCSF v2)",
        "controls": ["threat-1l", "asset-1g", "asset-3d", "asset-4e"],
    },
]

RESOLVED_PROPS = [
    {"name": "status", "ns": "https://cirmp-soci.example/unofficial", "value": "unofficial"},
    {"name": "maintainer", "ns": "https://cirmp-soci.example/unofficial", "value": "analyst-maintained"},
    {"name": "composition", "value": "CIRMP-S8A (s.8A(2)(a)-(b) in scope) + AESCSF v2 vulnerability/patch controls; resolved from profile"},
    {"name": "resolved-from", "value": "essential-energy-vuln-patch"},
]

TITLE = "Essential Energy — CIRMP s.8A(2)(a)-(b) vulnerability & patch management (resolved control set)"
DATE = "2026-12-15T00:00:00Z"


def default_oscal_cli() -> str:
    return os.environ.get("OSCAL_CLI", os.path.expanduser("~/Projects/oscal-cli/bin/oscal-cli"))


def catalog_control_body(path_abs: str, cid: str):
    """Return the full control object (props/parts/links) verbatim from a
    vendored catalogue, so no prose is ever re-typed."""
    doc = json.load(io.open(path_abs, encoding="utf-8"))
    cat = doc.get("catalog", doc)

    def walk(groups):
        for g in groups:
            for c in g.get("controls", []):
                if c["id"] == cid:
                    return c
            hit = walk(g.get("groups", []))
            if hit is not None:
                return hit
        return None

    return walk(cat.get("groups", []))


def profile_doc() -> dict:
    doc = json.load(io.open(PROFILE_ABS, encoding="utf-8"))
    return doc.get("profile", {})


def profile_with_ids() -> list[str]:
    """The control set the profile itself declares (imports[].include-controls
    [].with-ids). Used as the selection oracle when oscal-cli resolve is not
    available (e.g. the offline CI gate) — validate-profiles.py already checks
    every id resolves in the imported catalogues, so this is a faithful fallback."""
    ids = []
    for imp in profile_doc().get("imports", []):
        for sel in imp.get("include-controls", []):
            ids += sel.get("with-ids", [])
    return ids


def profile_alters() -> dict[str, list[dict]]:
    """The alter props the profile attaches per control-id (modify.alters
    [].adds[].props), keyed by control-id. This is the single source for the
    injected props, so a profile edit flows straight through to the resolved
    catalog."""
    out = {}
    for a in profile_doc().get("modify", {}).get("alters", []):
        for add in a.get("adds", []):
            out.setdefault(a.get("control-id", ""), []).extend(add.get("props", []))
    return out


def selected_ids(cli: str) -> list[str]:
    """Selection oracle: prefer a live oscal-cli resolve (which exercises the
    real resolution engine and errors if the profile no longer resolves), and
    fall back to the profile's own with-ids when the binary is absent."""
    if os.path.isfile(cli):
        env = dict(os.environ)
        env.setdefault("SOURCE_DATE_EPOCH", "0")  # stable regardless of wall clock
        proc = subprocess.run([cli, "resolve", "--profile", PROFILE_ABS, "--format", "json"],
                              cwd=REPO_ROOT, env=env, capture_output=True, text=True)
        if proc.returncode != 0:
            raise RuntimeError("oscal-cli resolve failed:\n%s\n%s" % (proc.stderr, proc.stdout))
        doc = json.loads(proc.stdout)
        return [c["id"] for c in doc["catalog"].get("controls", [])]
    return profile_with_ids()


def build(cli: str):
    ids = selected_ids(cli)

    # Bodies verbatim from the source catalogues.
    bodies = {}
    for cid in ids:
        src = CONTROL_SOURCE.get(cid)
        if not src:
            raise RuntimeError("no source catalogue mapped for resolved control %s" % cid)
        body = catalog_control_body(os.path.join(REPO_ROOT, src), cid)
        if body is None:
            raise RuntimeError("control %s not found in %s" % (cid, src))
        bodies[cid] = body

    # The alter props injected from the profile's modify.alters (single source:
    # a profile edit flows through; nothing is hardcoded here).
    alters = profile_alters()
    for cid, props in alters.items():
        body = bodies.get(cid)
        if body is None:
            continue
        existing = {(p.get("name"), p.get("value")) for p in body.get("props", [])}
        for p in props:
            if (p.get("name"), p.get("value")) not in existing:
                body.setdefault("props", []).append(p)
        body.pop("groups", None)

    # Assemble the groups in the declared order with the declared control order;
    # every selected control must be accounted for exactly once.
    placed = set()
    groups = []
    for group in GROUPS:
        members = [bodies[cid] for cid in group["controls"]]
        for cid in group["controls"]:
            if cid not in bodies:
                raise RuntimeError("group %s references %s but it was not selected by resolve" % (group["id"], cid))
            placed.add(cid)
        groups.append({"id": group["id"], "title": group["title"], "controls": members})
    unplaced = sorted(set(bodies) - placed)
    if unplaced:
        raise RuntimeError("resolved controls not placed in any group: %s" % unplaced)

    catalog = {
        "uuid": "307fb80f-89a4-48b1-9994-9ce1755d7ca6",
        "metadata": {
            "title": TITLE,
            "published": DATE,
            "last-modified": DATE,
            "version": "2026-12",
            "oscal-version": "1.2.3",
            "props": RESOLVED_PROPS,
        },
        "groups": groups,
    }
    return {"catalog": catalog}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true",
                    help="re-derive and fail (exit 1) if the committed file has drifted")
    args = ap.parse_args()

    cli = default_oscal_cli()

    doc = build(cli)
    payload = json.dumps(doc, indent=2, ensure_ascii=False) + "\n"

    if args.check:
        if not os.path.isfile(OUT_ABS):
            print("generate-essential-energy-resolved: FAILED — missing %s" % OUT_ABS)
            return 1
        with io.open(OUT_ABS, encoding="utf-8") as f:
            existing = f.read()
        if existing == payload:
            print("generate-essential-energy-resolved: OK")
            return 0
        print("generate-essential-energy-resolved: FAILED — committed resolved catalog has drifted")
        print("  re-run without --check to regenerate", OUT_ABS)
        return 1

    with io.open(OUT_ABS, "w", encoding="utf-8") as f:
        f.write(payload)
    n = sum(len(g["controls"]) for g in doc["catalog"]["groups"])
    print("wrote %s (%d controls, %d groups)"
          % (os.path.relpath(OUT_ABS, REPO_ROOT), n, len(doc["catalog"]["groups"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())