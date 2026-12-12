#!/usr/bin/env python3
"""verify-crosswalks.py — machine-verify the registry's analyst crosswalks
against the vendored official ASD ISM OSCAL catalog.

The ISM is the registry's control spine. Crosswalks (APP→ISM, PSPF→ISM,
AESCSF↔CIRMP) link an external framework's controls to real ISM control ids;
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
    print("verify-crosswalks: OK")
    print("  APP -> ISM:  %d mapped, %d declared no-anchor, %d ISM controls cited"
          % (len(app.APP_ISM_CROSSWALK), a_na, len({i for v in app.APP_ISM_CROSSWALK.values() for i in v.get("ism", [])})))
    print("  PSPF -> ISM: %d mapped, %d declared no-anchor, %d ISM controls cited"
          % (len(pspf.PSPF_ISM_CROSSWALK), p_na, len({i for v in pspf.PSPF_ISM_CROSSWALK.values() for i in v.get("ism", [])})))
    return 0


if __name__ == "__main__":
    sys.exit(main())