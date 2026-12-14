#!/usr/bin/env python3
"""generate-wstg-catalog.py — build the OWASP Web Security Testing Guide (WSTG)
web-application security *testing* catalogue as a deterministic OSCAL catalog.

PROVENANCE — this is a TESTING catalogue, not a compliance-control catalogue:
it encodes the WSTG's ~134 web-application security TEST PROCEDURES (each a
repeatable check a tester performs, `WSTG-*` id, name and stated objective).
It is the machine-readable, cross-walkable "what a web-app security test must
verify" layer that sits alongside (not inside) the registry's compliance
spine (ISM / PCI DSS 11 / Essential Eight).

SOURCE + LICENCE: OWASP Web Security Testing Guide v5.0 (github.com/OWASP/wstg,
checksum-pinned checklist.json -> THIS catalogue). The WSTG is **Creative
Commons Attribution-ShareAlike 4.0 International** (CC BY-SA 4.0). This
catalogue is a **derivative rendering** and therefore SHIPS UNDER CC BY-SA 4.0
(share-alike — it is NOT relicensable CC0). Per the WSTG licence you may
reproduce/share it with attribution; downstream recipients inherit the same
share-alike terms. Test names and stated objectives are reproduced from the
WSTG; attribution is to OWASP WSTG v5.0.

STATUS: unofficial, analyst-maintained, index/objective rendering — NOT a
compliance obligation set, NOT a substitute for the WSTG guide itself (see
wstg.owasp.org for the authoritative procedures). Edition-pinned to v5.0.

Each control carries:
  - the WSTG test id (`WSTG-<CAT>-NN`)
  - the test name
  - its stated objective(s) (parts[].prose)
  - props: category, reference URL, and (where present) the WSTG's CRE
    (Common Requirements Enumeration) cross-reference ids as `cre-id` props.

Usage:
    python scripts/generate-wstg-catalog.py [--check]

Deterministic: output is a pure function of data/wstg/checklist.json.
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import re
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO_ROOT, "data", "wstg", "checklist.json")
OUT = os.path.join(REPO_ROOT, "oscal", "wstg.catalog.oscal.json")
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"

CATEGORY = "OWASP Web Security Testing Guide (web-application security testing procedures)"

CAT_NAMES = {
    "INFO": "Information Gathering",
    "CONF": "Configuration and Deployment Management",
    "IDNT": "Identity Management",
    "ATHN": "Authentication",
    "ATHZ": "Authorization",
    "SESS": "Session Management",
    "INPV": "Injection",
    "ERRH": "Error Handling",
    "CRYP": "Weak Cryptography",
    "BUSL": "Business Logic",
    "CLNT": "Client-side",
    "APIT": "API Testing",
    "WASM": "WebAssembly Testing",
}


def _cat_for_wstg_id(wstg_id: str) -> str:
    # WSTG-INFO-01 -> INFO
    m = re.match(r"WSTG-([A-Z]+)-\d{2}", wstg_id)
    return m.group(1) if m else "INFO"


def _cat_name(cat_code: str) -> str:
    if cat_code in CAT_NAMES:
        return CAT_NAMES[cat_code]
    # fall back to the checklist.json category title that ends with this code
    data = json.load(io.open(SRC, encoding="utf-8"))
    for title, cat in data["categories"].items():
        if cat.get("id", "").endswith(cat_code):
            return title
    return cat_code


def build() -> str:
    data = json.load(io.open(SRC, encoding="utf-8"))
    src_sha = hashlib.sha256(io.open(SRC, "rb").read()).hexdigest()

    digest = hashlib.sha256(src_sha.encode()).hexdigest()
    b3 = f"4{digest[12:15]}"
    b4 = f"8{digest[15:18]}"
    catalog_uuid = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:32]}"
    rsrc1 = f"{digest[0:8]}-{digest[8:12]}-{b3}-{b4}-{digest[20:31]}1"

    # group tests by category id (WSTG-INFO etc), preserving WSTG order
    by_cat = {}
    order = []
    for title, cat in data["categories"].items():
        cid = cat["id"]  # e.g. WSTG-INFO
        if cid not in by_cat:
            by_cat[cid] = []
            order.append((cid, title))
        for t in cat["tests"]:
            by_cat[cid].append(t)

    groups = []
    total = 0
    for cat_code, title in order:
        ctrl_id = "wstg-" + cat_code.lower()
        controls = []
        for t in by_cat[cat_code]:
            wstg_id = t["id"]
            cid = wstg_id.lower()  # wstg-info-01
            parts = []
            obj_idx = 0
            for obj in t.get("objectives", []) or []:
                obj_idx += 1
                parts.append({
                    "id": f"{cid}-obj-{obj_idx}",
                    "name": "objective",
                    "prose": obj.strip(),
                })
            if not parts:
                parts.append({"id": f"{cid}-obj-1", "name": "objective",
                              "prose": "Reference: %s" % t.get("reference", "")})
            props = [
                {"name": "status", "value": "unofficial"},
                {"name": "maintainer", "value": "analyst-maintained"},
                {"name": "category", "value": title},
                {"name": "wstg-test-id", "value": wstg_id},
                {"name": "licence", "value": "CC BY-SA 4.0 (OWASP WSTG v5.0); derivative rendering ships share-alike, not CC0"},
                {"name": "reference", "value": t.get("reference", "")},
            ]
            for cre in t.get("cre_ids", []) or []:
                props.append({"name": "cre-id", "value": cre})
            controls.append({"id": cid, "title": t["name"], "parts": parts, "props": props})
            total += 1
        groups.append({
            "id": ctrl_id,
            "title": title,
            "props": [{"name": "wstg-category-id", "value": cat_code},
                      {"name": "category", "value": title}],
            "controls": sorted(controls, key=lambda c: c["id"]),
        })

    provenance = (
        "OWASP Web Security Testing Guide (WSTG) v5.0 — web-application security TESTING "
        "catalogue of %d procedures across %d categories (Information Gathering, Configuration "
        "and Deployment Management, Identity Management, Authentication, Authorization, Session "
        "Management, Injection, Error Handling, Weak Cryptography, Business Logic, Client-side, "
        "API Testing, WebAssembly Testing). Reproduced under CC BY-SA 4.0 (OWASP) as a "
        "machine-readable test-procedure catalogue; test names and stated objectives are from the "
        "WSTG (wstg.owasp.org). This is a TESTING catalogue, NOT a compliance-obligation set and "
        "NOT a substitute for the WSTG guide. Test procedure objectives are reproduced "
        "verbatim; this is an analyst-maintained, unofficial rendering that ships "
        "CC BY-SA 4.0 (share-alike), source checksum-pinned."

    ) % (total, len(groups))

    metadata = {
        "title": "OWASP Web Security Testing Guide v5.0 — web-application security testing procedures",
        "published": "2025-01-01T00:00:00Z",
        "last-modified": "2026-12-12T00:00:00Z",
        "version": "1.0.0",
        "oscal-version": "1.2.3",
        "props": [
            {"name": "status", "value": "unofficial"},
            {"name": "maintainer", "value": "analyst-maintained"},
            {"name": "category", "value": CATEGORY},
            {"name": "licence", "value": "CC BY-SA 4.0 (OWASP WSTG v5.0) — derivative rendering, share-alike"},
            {"name": "edition", "value": "v5.0"},
            {"name": "benchmark-sources-hash", "value": hashlib.sha256(io.open(SRC, "rb").read()).hexdigest()},
            {"name": "verified-at", "value": "2026-12-12"},
            {"name": "test-procedure-count", "value": str(total)},
            {"name": "provenance", "value": provenance},
        ],
        "links": [
            {"href": "https://wstg.owasp.org/", "rel": "canonical"},
            {"href": "https://github.com/OWASP/wstg", "rel": "source"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }
    resources = [
        {"uuid": rsrc1,
         "title": "OWASP WSTG v5.0 checklist.json (checksum-pinned)",
         "rlinks": [{"href": "https://github.com/OWASP/wstg/blob/master/checklists/checklist.json",
                     "media-type": "application/json"}]},
    ]
    doc = {"catalog": {"uuid": catalog_uuid, "metadata": metadata,
                       "groups": groups, "back-matter": {"resources": resources}}}
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def count_controls(groups):
    n = 0
    for g in groups:
        n += len(g.get("controls", []))
        n += count_controls(g.get("groups", []))
    return n


def main() -> int:
    check = "--check" in sys.argv
    want = build()
    if check:
        try:
            have = io.open(OUT, encoding="utf-8").read()
        except FileNotFoundError:
            have = ""
        ok = have == want
        print("OK: oscal/%s matches vendored WSTG checklist source." % os.path.basename(OUT)
              if ok else "ERROR: oscal/%s stale. Run generate-wstg-catalog.py" % os.path.basename(OUT))
        return 0 if ok else 1
    with io.open(OUT, "w", encoding="utf-8") as f:
        f.write(want)
    n = count_controls(json.loads(want)["catalog"]["groups"])
    print("Wrote oscal/%s (WSTG v5.0, %d test procedures across %d categories)."
          % (os.path.basename(OUT), n, len(json.loads(want)["catalog"]["groups"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())