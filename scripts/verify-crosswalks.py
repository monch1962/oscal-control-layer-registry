#!/usr/bin/env python3
"""verify-crosswalks.py — machine-verify the registry's analyst crosswalks
against the vendored official ASD ISM OSCAL catalog.

The ISM is the registry's control spine. Crosswalks (APP→ISM, PSPF→ISM,
WSTG→ISM, MASVS→ISM, AWS-CIS→ISM, AESCSF↔CIRMP) and the SHIELD-AI framework's ism props
link external frameworks' controls to real ISM control ids;
this gate re-checks every referenced id literally exists in the vendored
official ISM catalog (data/ism-oscal/ISM_catalog.json vendored as
oscal/ism.catalog.oscal.json), so a stale/renamed ISM control fails the build
instead of shipping a dangling link.

It also enforces the analyst data contract on each crosswalk module:
  - every source control id referenced exists in the corresponding catalog;
  - anchored entries carry >=1 ism id and are not also flagged no-anchor;
  - no-anchor entries carry no ism ids.

Analyst-maintained and unofficial (contributes-to, never satisfies). Runs
offline (data vendored). Exit 0 on success, 1 on any problem.

Usage:
    python scripts/verify-crosswalks.py
"""
from __future__ import annotations

import importlib.util
import io
import json
import os
import re
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def catalog_control_ids(rel_path):
    doc = json.load(io.open(os.path.join(REPO_ROOT, rel_path), encoding="utf-8"))
    c = doc.get("catalog", doc)
    ids = set()

    def walk(groups):
        for g in groups:
            for co in g.get("controls", []):
                ids.add(co["id"])
            walk(g.get("groups", []))

    walk(c.get("groups", []))
    return ids


def ism_ids(cat_ids):
    return {i for i in cat_ids if re.match(r"^ism-[0-9]{4}$", i)}


def all_ism_ids(cat_ids):
    return {i for i in cat_ids if re.match(r"^ism-(?:[0-9]{4}|principle-[a-z]{3}-[0-9]{2})$", i)}


def main() -> int:
    problems = []

    # ISM spine: only the numeric ism-#### controls are eligible crosswalk targets.
    ism = ism_ids(catalog_control_ids("oscal/ism.catalog.oscal.json"))

    # --- APP → ISM ---
    import os as _os
    app = load_module("app_ism", os.path.join(REPO_ROOT, "data", "app_ism_crosswalk.py"))
    app_ids = catalog_control_ids("oscal/privacy-act.catalog.oscal.json")
    for appid, entry in app.APP_ISM_CROSSWALK.items():
        if appid not in app_ids:
            problems.append("APP: %s not in privacy-act catalog" % appid)
    problems += app.verify_crosswalk_against_catalog(ism)
    for appid, entry in app.APP_ISM_CROSSWALK.items():
        if entry.get("no_direct_ism_anchor") and entry.get("ism"):
            problems.append("APP: %s both flagged no-anchor and carries ism ids" % appid)

    # --- PSPF → ISM ---
    pspf = load_module("pspf_ism", os.path.join(REPO_ROOT, "data", "pspf_ism_crosswalk.py"))
    pspf_ids = catalog_control_ids("oscal/pspf.catalog.oscal.json")
    for pid, entry in pspf.PSPF_ISM_CROSSWALK.items():
        if pid not in pspf_ids:
            problems.append("PSPF: %s not in pspf catalog" % pid)
    problems += pspf.verify_crosswalk_against_catalog(ism)
    for pid, entry in pspf.PSPF_ISM_CROSSWALK.items():
        if entry.get("no_direct_ism_anchor") and entry.get("ism"):
            problems.append("PSPF: %s both flagged no-anchor and carries ism ids" % pid)

    # --- WSTG → ISM (web-app security testing layer) ---
    wstg = load_module("wstg_ism", os.path.join(REPO_ROOT, "data", "wstg_ism_crosswalk.py"))
    wstg_ids = catalog_control_ids("oscal/wstg.catalog.oscal.json")
    for wid, entry in wstg.WSTG_ISM_CROSSWALK.items():
        if wid not in wstg_ids:
            problems.append("WSTG: %s not in wstg catalog" % wid)
    problems += wstg.verify_crosswalk_against_catalog(ism)
    for wid, entry in wstg.WSTG_ISM_CROSSWALK.items():
        if entry.get("no_direct_ism_anchor") and entry.get("ism"):
            problems.append("WSTG: %s both flagged no-anchor and carries ism ids" % wid)

    # --- MASVS → ISM (mobile-app security testing layer) ---
    masvs = load_module("masvs_ism", os.path.join(REPO_ROOT, "data", "masvs_ism_crosswalk.py"))
    masvs_ids = catalog_control_ids("oscal/masvs.catalog.oscal.json")
    for mid, entry in masvs.MASVS_ISM_CROSSWALK.items():
        if mid not in masvs_ids:
            problems.append("MASVS: %s not in masvs catalog" % mid)
    problems += masvs.verify_crosswalk_against_catalog(ism)
    for mid, entry in masvs.MASVS_ISM_CROSSWALK.items():
        if entry.get("no_direct_ism_anchor") and entry.get("ism"):
            problems.append("MASVS: %s both flagged no-anchor and carries ism ids" % mid)

    # --- AWS CIS hardening → ISM (cloud hardening layer) ---
    aws = load_module("aws_ism", os.path.join(REPO_ROOT, "data", "aws_ism_crosswalk.py"))
    aws_ids = catalog_control_ids("oscal/aws-hardening.catalog.oscal.json")
    for aid, entry in aws.AWS_ISM_CROSSWALK.items():
        if aid not in aws_ids:
            problems.append("AWS-CIS: %s not in aws-hardening catalog" % aid)
    problems += aws.verify_crosswalk_against_catalog(ism)
    for aid, entry in aws.AWS_ISM_CROSSWALK.items():
        if entry.get("no_direct_ism_anchor") and entry.get("ism"):
            problems.append("AWS-CIS: %s both flagged no-anchor and carries ism ids" % aid)

    # --- AESCSF ↔ CIRMP (energy-supplier layer; CIRMP obligations → AESCSF v2 controls) ---
    # Unlike the ISM crosswalks this maps CIRMP obligations to AESCSF controls
    # (the s.8(4)/s.8A(3) framework-table relationship made transparent). Both
    # sides are checked: each crosswalk key must be a real CIRMP obligation, and
    # each AESCSF id must resolve in the vendored AESCSF v2 catalogue.
    cirmp = load_module("aescsf_cirmp", os.path.join(REPO_ROOT, "oscal", "aescsf-cirmp-crosswalk.py"))
    cirmp_ids = catalog_control_ids("oscal/cirmp-rules.catalog.oscal.json")
    aescsf_ids = catalog_control_ids("oscal/aescsf-v2.catalog.oscal.json")
    for coid, entry in cirmp.AESCSF_CIRMP_CROSSWALK.items():
        if coid not in cirmp_ids:
            problems.append("AESCSF↔CIRMP: %s not in cirmp-rules catalog" % coid)
    problems += cirmp.verify_crosswalk_against_catalog(aescsf_ids)

    # --- SHIELD-AI → ISM (agentic-AI framework; ism props in the OSCAL catalog) ---
    # SHIELD-AI cites both numeric ism-#### and ism-principle-* ids, so the
    # full eligible ISM set (not the numeric-only crosswalk set) is used.
    ism_full = all_ism_ids(catalog_control_ids("oscal/ism.catalog.oscal.json"))
    schema_path = os.path.join(REPO_ROOT, "data", "shield-ai", "shield-ai-control-schema.json")
    schema_doc = json.load(io.open(schema_path, encoding="utf-8"))
    schema_ism_ids = set()
    for cid, c in schema_doc["controls"].items():
        if not re.match(r"^[A-Z]{2,3}-\d{2}$", cid):
            problems.append("SHIELD-AI: malformed control id %s" % cid)
        for o in c.get("oscal_ids", []):
            schema_ism_ids.add(o["ism_id"])
    missing_sa = sorted(schema_ism_ids - ism_full)
    if missing_sa:
        problems.append("SHIELD-AI: ism ids not in catalogue: %s" % missing_sa)
    if problems:
        pass  # fall through to the common failure printer

    if problems:
        print("verify-crosswalks: FAILED")
        for p in problems[:50]:
            print("  -", p)
        if len(problems) > 50:
            print("  ... (%d more)" % (len(problems) - 50))
        return 1
    import collections
    def split(xw):
        return sum(1 for v in xw.values() if v.get("ism")), \
               sum(1 for v in xw.values() if v.get("no_direct_ism_anchor"))
    a_an, a_na = split(app.APP_ISM_CROSSWALK)
    p_an, p_na = split(pspf.PSPF_ISM_CROSSWALK)
    w_an, w_na = split(wstg.WSTG_ISM_CROSSWALK)
    m_an, m_na = split(masvs.MASVS_ISM_CROSSWALK)
    x_an, x_na = split(aws.AWS_ISM_CROSSWALK)
    print("verify-crosswalks: OK")
    print("  APP      -> ISM: %d mapped, %d declared no-anchor, %d ISM controls cited"
          % (len(app.APP_ISM_CROSSWALK), a_na, len({i for v in app.APP_ISM_CROSSWALK.values() for i in v.get("ism", [])})))
    print("  PSPF     -> ISM: %d mapped, %d declared no-anchor, %d ISM controls cited"
          % (len(pspf.PSPF_ISM_CROSSWALK), p_na, len({i for v in pspf.PSPF_ISM_CROSSWALK.values() for i in v.get("ism", [])})))
    print("  WSTG     -> ISM: %d mapped, %d declared no-anchor, %d ISM controls cited"
          % (len(wstg.WSTG_ISM_CROSSWALK), w_na, len({i for v in wstg.WSTG_ISM_CROSSWALK.values() for i in v.get("ism", [])})))
    print("  MASVS    -> ISM: %d mapped, %d declared no-anchor, %d ISM controls cited"
          % (len(masvs.MASVS_ISM_CROSSWALK), m_na, len({i for v in masvs.MASVS_ISM_CROSSWALK.values() for i in v.get("ism", [])})))
    print("  AWS-CIS  -> ISM: %d mapped, %d declared no-anchor, %d ISM controls cited"
          % (len(aws.AWS_ISM_CROSSWALK), x_na, len({i for v in aws.AWS_ISM_CROSSWALK.values() for i in v.get("ism", [])})))
    print("  AESCSF↔CIRMP -> AESCSF: %d CIRMP obligations mapped to %d AESCSF v2 controls"
          % (len(cirmp.AESCSF_CIRMP_CROSSWALK),
             len({i for v in cirmp.AESCSF_CIRMP_CROSSWALK.values() for i in v.get("aescsf", [])})))
    print("  SHIELD-AI -> ISM: %d ism props resolve against the official ISM catalog"
          % len(schema_ism_ids))
    return 0


if __name__ == "__main__":
    sys.exit(main())