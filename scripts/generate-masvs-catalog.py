#!/usr/bin/env python3
"""generate-masvs-catalog.py — build the OWASP MASVS / MASTG / MASWE mobile
application security *verification* catalogue as a deterministic OSCAL catalog.

PROVENANCE — this is a VERIFICATION-STANDARD catalogue, not a compliance-
control set: it encodes the 24 OWASP Mobile Application Security Verification
Standard (MASVS) v2.1.0 controls across its 8 control groups, with each
control carrying its MASVS id, stated requirement text, and machine links to
the MASWE weaknesses (v1.0.0) and MASTG v2 test procedures that verify it.
It is the machine-readable, cross-walkable "what a mobile-app security test
must verify" layer — the mobile sibling of oscal/wstg.catalog.oscal.json —
sitting alongside (not inside) the registry's compliance spine.

SOURCE + LICENCE: OWASP MASVS v2.1.0 (OWASP_MASVS.cdx.json), OWASP MASWE
v1.0.0 (OWASP_MASWE.yaml) and OWASP MASTG v2 (tests-beta front-matter), all
**Creative Commons Attribution-ShareAlike 4.0 International** (CC BY-SA 4.0).
This catalogue is a **derivative rendering** and therefore SHIPS UNDER CC BY
SA 4.0 (share-alike — it is NOT relicensable CC0, like oscal/wstg.catalog
.oscal.json). MASVS control requirement text is reproduced from the official
OWASP releases with attribution; downstream recipients inherit share-alike.

STATUS: unofficial, analyst-maintained rendering — NOT a compliance-obligation
set, NOT a substitute for the MASVS/MASTG/MASWE publications (mas.owasp.org).
Edition-pinned: MASVS v2.1.0 / MASWE v1.0.0 / MASTG v2 (master).

Link chain encoded per control (props):
  - masvs-control: MASVS-<GROUP>-N
  - maswe: MASWE-#### ids whose masvs-v2 mapping includes this control
  - mastg-test: MASTG-TEST-#### ids reachable via those weaknesses
  - cwe: CWE numbers attached to those weaknesses (dedup, sorted)
  - platform/profiles from the weakness entries

Deterministic: pure function of the vendored files under data/masvs/.
Usage:
    python scripts/generate-masvs-catalog.py [--check]
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import sys

try:
    import yaml  # vendored MASWE yaml needs PyYAML (venv)
except ImportError:  # pragma: no cover
    yaml = None

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(REPO_ROOT, "data", "masvs")
OUT = os.path.join(REPO_ROOT, "oscal", "masvs.catalog.oscal.json")
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"


def _load_masvs_cdx():
    d = json.load(io.open(os.path.join(SRC_DIR, "OWASP_MASVS.cdx.json"), encoding="utf-8"))
    std = d["definitions"]["standards"][0]
    reqs = std["requirements"]
    # leaf controls are MASVS-<GROUP>-N (2 dashes); group headers MASVS-<GROUP>
    groups = {}
    order = []
    for r in reqs:
        ident = r["identifier"]
        if ident.count("-") == 1:
            order.append((ident, r["title"], r.get("text", "")))
        elif ident.count("-") == 2:
            groups.setdefault(ident.rsplit("-", 1)[0], []).append(r)
    return order, groups


def build() -> str:
    if yaml is None:  # pragma: no cover
        raise RuntimeError("PyYAML required for the vendored MASWE yaml source")

    order, groups = _load_masvs_cdx()
    maswe = yaml.safe_load(io.open(os.path.join(SRC_DIR, "OWASP_MASWE.yaml"), encoding="utf-8"))["weaknesses"]
    tests = json.load(io.open(os.path.join(SRC_DIR, "mastg-tests-frontmatter.json"), encoding="utf-8"))

    # source hash (masvs/ tree, deterministic; manifest + fetch helper are not
    # catalog source data and must not perturb the uuid)
    EXCLUDE = {"SOURCES.sha256", "fetch_mastg_frontmatter.py"}
    src_sha = hashlib.sha256()
    for fn in sorted(os.listdir(SRC_DIR)):
        p = os.path.join(SRC_DIR, fn)
        if os.path.isfile(p) and fn not in EXCLUDE:
            src_sha.update(fn.encode())
            src_sha.update(io.open(p, "rb").read())
    src_sha = src_sha.hexdigest()
    digest = hashlib.sha256(src_sha.encode()).hexdigest()
    b3 = f"4{digest[12:15]}"
    b4 = f"8{digest[15:18]}"
    catalog_uuid = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:32]}"
    rsrc1 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}1"

    # pre-index: weakness -> control set; weakness -> {cwe, platform, profiles}
    weak_meta = {}
    for wid, w in maswe.items():
        weak_meta[wid] = {
            "controls": set(w.get("mappings", {}).get("masvs-v2", [])),
            "cwe": set(w.get("mappings", {}).get("cwe", [])),
            "platform": w.get("platform", []),
            "profiles": w.get("profiles", []),
        }
    # test -> weaknesses
    test_we = {tid: set(t.get("maswe", [])) for tid, t in tests.items()}

    groups_out = []
    total = 0
    for gid, gtitle, gtext in order:
        ctrls = groups.get(gid, [])
        controls_out = []
        for c in sorted(ctrls, key=lambda c: c["identifier"]):
            ident = c["identifier"]  # MASVS-STORAGE-1
            cid = ident.lower()  # masvs-storage-1
            text = c.get("text", "").strip()
            # weaknesses mapping to this control
            ws = [wid for wid, meta in weak_meta.items() if ident in meta["controls"]]
            # reachable tests: tests whose maswe intersects ws
            ts = sorted({tid for tid, wes in test_we.items() if wes & set(ws)})
            cwes = sorted({cw for wid in ws for cw in weak_meta[wid]["cwe"]})
            platforms = sorted({p for wid in ws for p in weak_meta[wid]["platform"]})
            profiles = sorted({p for wid in ws for p in weak_meta[wid]["profiles"]})
            parts = [{
                "id": f"{cid}-req",
                "name": "statement",
                "prose": text,
            }]
            props = [
                {"name": "status", "value": "unofficial"},
                {"name": "maintainer", "value": "analyst-maintained"},
                {"name": "category", "value": "OWASP MASVS — mobile application security verification"},
                {"name": "masvs-control", "value": ident},
                {"name": "edition", "value": "MASVS v2.1.0 / MASWE v1.0.0 / MASTG v2"},
                {"name": "licence", "value": "CC BY-SA 4.0 (OWASP); derivative rendering ships share-alike, not CC0"},
                {"name": "maswe-count", "value": str(len(ws))},
                {"name": "mastg-test-count", "value": str(len(ts))},
            ]
            for wid in sorted(ws):
                props.append({"name": "maswe", "value": wid})
            for tid in ts:
                props.append({"name": "mastg-test", "value": tid})
            for cw in cwes:
                props.append({"name": "cwe", "value": str(cw)})
            for p in platforms:
                props.append({"name": "platform", "value": p})
            for p in profiles:
                props.append({"name": "profile", "value": p})
            controls_out.append({"id": cid, "title": c["title"], "parts": parts, "props": props})
            total += 1
        groups_out.append({
            "id": gid.lower(),  # masvs-storage
            "title": gid + " — " + gtitle,
            "props": [{"name": "masvs-group", "value": gid},
                      {"name": "category", "value": "OWASP MASVS — " + gtitle}],
            "controls": controls_out,
        })

    provenance = (
        "OWASP Mobile Application Security Verification Standard (MASVS) v2.1.0 — mobile application "
        "security VERIFICATION catalogue of %d controls across %d groups, each linked to its MASWE "
        "v1.0.0 weaknesses and MASTG v2 test procedures (%d tests reachable). Reproduced under CC BY-SA "
        "4.0 (OWASP) as a machine-readable verification catalogue; MASVS control requirement text is "
        "from the official OWASP releases (mas.owasp.org). This is a VERIFICATION catalogue, NOT a "
        "compliance-obligation set and NOT a substitute for the MASVS/MASTG/MASWE publications. "
        "Analyst-maintained, unofficial; ships CC BY-SA 4.0 (share-alike), sources checksum-pinned."
    ) % (total, len(groups_out), len({p["value"] for g in groups_out for c in g["controls"] for p in c["props"] if p["name"] == "mastg-test"}))

    metadata = {
        "title": "OWASP MASVS v2.1.0 — mobile application security verification controls (linked to MASTG v2 tests and MASWE v1.0.0 weaknesses)",
        "published": "2025-01-01T00:00:00Z",
        "last-modified": "2026-12-12T00:00:00Z",
        "version": "1.0.0",
        "oscal-version": "1.2.3",
        "props": [
            {"name": "status", "value": "unofficial"},
            {"name": "maintainer", "value": "analyst-maintained"},
            {"name": "category", "value": "OWASP MASVS — mobile application security verification"},
            {"name": "licence", "value": "CC BY-SA 4.0 (OWASP) — derivative rendering, share-alike, not CC0"},
            {"name": "edition", "value": "MASVS v2.1.0 / MASWE v1.0.0 / MASTG v2"},
            {"name": "benchmark-sources-hash", "value": src_sha},
            {"name": "verified-at", "value": "2026-12-12"},
            {"name": "control-count", "value": str(total)},
            {"name": "provenance", "value": provenance},
        ],
        "links": [
            {"href": "https://mas.owasp.org/MASVS", "rel": "canonical"},
            {"href": "https://github.com/OWASP/masvs", "rel": "source"},
            {"href": "https://github.com/OWASP/mastg", "rel": "source"},
            {"href": "https://github.com/OWASP/maswe", "rel": "source"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }
    resources = [
        {"uuid": rsrc1, "title": "OWASP MASVS v2.1.0 cdx.json + OWASP_MASWE v1.0.0 yaml + MASTG v2 test front-matter (checksum-pinned)",
         "rlinks": [
             {"href": "https://github.com/OWASP/masvs/releases/download/v2.1.0/OWASP_MASVS.cdx.json", "media-type": "application/json"},
             {"href": "https://github.com/OWASP/maswe/releases/download/v1.0.0/OWASP_MASWE.yaml", "media-type": "application/yaml"},
         ]},
    ]
    doc = {"catalog": {"uuid": catalog_uuid, "metadata": metadata,
                       "groups": groups_out, "back-matter": {"resources": resources}}}
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    check = "--check" in sys.argv
    want = build()
    if check:
        try:
            have = io.open(OUT, encoding="utf-8").read()
        except FileNotFoundError:
            have = ""
        ok = have == want
        print("OK: oscal/%s matches vendored MASVS/MASWE/MASTG sources."
              % os.path.basename(OUT)
              if ok else "ERROR: oscal/%s stale. Run generate-masvs-catalog.py" % os.path.basename(OUT))
        return 0 if ok else 1
    with io.open(OUT, "w", encoding="utf-8") as f:
        f.write(want)
    doc = json.loads(want)
    n = sum(len(g["controls"]) for g in doc["catalog"]["groups"])
    print("Wrote oscal/%s (MASVS v2.1.0, %d controls across %d groups)."
          % (os.path.basename(OUT), n, len(doc["catalog"]["groups"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())