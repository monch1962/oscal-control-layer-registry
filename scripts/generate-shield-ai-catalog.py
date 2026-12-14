#!/usr/bin/env python3
"""generate-shield-ai-catalog.py — build the SHIELD-AI agentic-AI security
framework as a deterministic OSCAL catalog.

PROVENANCE — SHIELD-AI ("Sovereign Australian Framework for Secure Agentic AI
Deployment") is authored and owned by David Mitchell (monch1962/shield-ai).
The author has explicitly consented to the full catalogue being rendered into
OSCAL and released under CC0 into this registry (option 1 — full prose
catalogue, not an index-only rendering). This catalogue is therefore an
**author-shipped, official-text rendering**: the same person owns the source
schema and this OSCAL form; it is NOT an analyst paraphrase of a third
party's protected text, and the provenance rules' licence-blocking concerns
do not apply.

Source: assets/shield-ai-control-schema.json @ monch1962/shield-ai@main
(pinned commit 3e00bd2f..., vendored at data/shield-ai/, SHA
abc2b554...). Framework version 1.27 (2026-12): 7 pillars, 71 controls.

Shape per control:
  - id: shield-ai-<pillar>-NN (lowercased source id, registry prefix)
  - parts: statement (description), objective, assessment (questions),
    maturity-L1..L4 (the author's maturity rubrics)
  - props: source-id, pillar, pillar-name, ism (each oscal_ids ism_id —
    every id machine-verified against the vendored official ISM catalog by
    scripts/verify-crosswalks.py), ism-note, regulatory-mapping, tag, artifact

Deterministic: pure function of the vendored schema file. Usage:
    python scripts/generate-shield-ai-catalog.py [--check]
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO_ROOT, "data", "shield-ai", "shield-ai-control-schema.json")
OUT = os.path.join(REPO_ROOT, "oscal", "shield-ai.catalog.oscal.json")
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"


def read_pin() -> str:
    """Read the shield-ai commit pin from data/shield-ai/SOURCES.sha256 so a
    weekly re-vendor (which rewrites that file) is picked up automatically."""
    p = os.path.join(REPO_ROOT, "data", "shield-ai", "SOURCES.sha256")
    try:
        line = io.open(p, encoding="utf-8").readline()
    except OSError:
        return "unknown"
    # "<sha>  monch1962/shield-ai@<commit> assets/..."
    parts = line.split("monch1962/shield-ai@")
    return parts[1].split()[0] if len(parts) > 1 else "unknown"


def build() -> str:
    src = json.load(io.open(SRC, encoding="utf-8"))
    meta = src["meta"]
    framework_ver = meta["version"]
    shield_ai_commit = read_pin()

    src_sha = hashlib.sha256(io.open(SRC, "rb").read()).hexdigest()
    digest = hashlib.sha256(src_sha.encode()).hexdigest()
    catalog_uuid = "%s-%s-4%s-8%s-%s" % (
        digest[0:8], digest[8:12], digest[12:15], digest[15:18], digest[20:32])
    rsrc1 = "%s-%s-4%s-8%s-%s1" % (
        digest[0:8], digest[8:12], digest[12:15], digest[15:18], digest[20:31])

    groups = []
    total = 0
    for pid, p in sorted(src["pillars"].items(), key=lambda kv: kv[1]["order"]):
        ctrls = []
        for cid in p["control_ids"]:
            c = src["controls"][cid]
            ocid = "shield-ai-" + cid.lower()
            parts = [
                {"id": ocid + "-statement", "name": "statement", "prose": c["description"].strip()},
                {"id": ocid + "-objective", "name": "objective", "prose": c["objective"].strip()},
                {"id": ocid + "-assessment", "name": "assessment",
                 "prose": "\n".join("- " + q for q in c["assessment_questions"])},
            ]
            for lvl in ("L1", "L2", "L3", "L4"):
                if lvl in c.get("maturity", {}):
                    parts.append({"id": ocid + "-maturity-" + lvl.lower(),
                                  "name": "maturity-" + lvl,
                                  "prose": c["maturity"][lvl].strip()})
            props = [
                {"name": "source-id", "value": cid},
                {"name": "pillar", "value": c["pillar"]},
                {"name": "pillar-name", "value": c["pillar_name"]},
                {"name": "framework-version", "value": meta["version"]},
                {"name": "status", "value": "official-text (author-shipped; CC0 by author's choice)"},
                {"name": "maintainer", "value": "SHIELD-AI (David Mitchell)"},
                {"name": "licence", "value": "CC0 1.0 (author-released)"},
            ]
            for m in c.get("regulatory_mappings", {}).items():
                props.append({"name": "regulatory-mapping",
                              "value": "%s: %s" % (m[0], m[1])})
            for t in c.get("tags", []):
                props.append({"name": "tag", "value": t})
            for a in c.get("artifacts", []):
                props.append({"name": "artifact", "value": a})
            for o in c.get("oscal_ids", []):
                props.append({"name": "ism", "value": o["ism_id"]})
                if o.get("note"):
                    props.append({"name": "ism-note", "value": o["note"]})
            ctrls.append({"id": ocid, "title": c["title"], "parts": parts, "props": props})
            total += 1
        groups.append({
            "id": "shield-ai-" + pid.lower(),
            "title": "%s (%s) — %s" % (pid, p["name"], p["control_count"]),
            "props": [{"name": "pillar-id", "value": pid},
                      {"name": "pillar-name", "value": p["name"]}],
            "controls": ctrls,
        })

    provenance = (
        "SHIELD-AI v%(ver)s (%(date)s): %(cc)d controls across %(pc)d pillars. Author-shipped "
        "official-text OSCAL rendering by the framework owner (monch1962/shield-ai@%(commit)s), "
        "released CC0 1.0 by the author's explicit choice. Every 'ism' prop is a real ism-#### / "
        "ism-principle-* id from the official ASD ISM OSCAL (vendored at oscal/ism.catalog.oscal.json); "
        "scripts/verify-crosswalks.py machine-verifies all of them (currently 101 distinct ids resolve). "
        "Contributes-to, never satisfies."
    ) % {"ver": framework_ver, "date": meta.get("date", "?"),
         "cc": meta["control_count"], "pc": meta["pillar_count"],
         "commit": shield_ai_commit[:7]}

    metadata = {
        "title": "SHIELD-AI v%s — Sovereign Australian Framework for Secure Agentic AI Deployment (OSCAL)"
                  % framework_ver,
        "published": "2026-12-01T00:00:00Z",
        "last-modified": "2026-12-14T00:00:00Z",
        "version": "1.0.0",
        "oscal-version": "1.2.3",
        "props": [
            {"name": "status", "value": "official-text (author-shipped; CC0 by author's choice)"},
            {"name": "maintainer", "value": "SHIELD-AI (David Mitchell)"},
            {"name": "category", "value": "agentic AI security framework (Sovereign Australian)"},
            {"name": "licence", "value": "CC0 1.0 (author-released)"},
            {"name": "framework-version", "value": meta["version"]},
            {"name": "benchmark-sources-hash", "value": src_sha},
            {"name": "verified-at", "value": "2026-12-14"},
            {"name": "control-count", "value": str(total)},
            {"name": "provenance", "value": provenance},
        ],
        "links": [
            {"href": "https://github.com/monch1962/shield-ai", "rel": "canonical"},
            {"href": "https://raw.githubusercontent.com/monch1962/shield-ai/refs/heads/main/assets/shield-ai-control-schema.json",
             "rel": "source"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }
    resources = [{
        "uuid": rsrc1,
        "title": "SHIELD-AI control schema v%s (checksum-pinned, vendored)" % framework_ver,
        "rlinks": [{"href": "https://raw.githubusercontent.com/monch1962/shield-ai/refs/heads/main/assets/shield-ai-control-schema.json",
                    "media-type": "application/json"}],
    }]
    return json.dumps({"catalog": {"uuid": catalog_uuid, "metadata": metadata,
                                   "groups": groups, "back-matter": {"resources": resources}}},
                      indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    check = "--check" in sys.argv
    want = build()
    if check:
        try:
            have = io.open(OUT, encoding="utf-8").read()
        except FileNotFoundError:
            have = ""
        ok = have == want
        print("OK: oscal/%s matches vendored SHIELD-AI schema."
              % os.path.basename(OUT) if ok
              else "ERROR: oscal/%s stale. Run generate-shield-ai-catalog.py" % os.path.basename(OUT))
        return 0 if ok else 1
    with io.open(OUT, "w", encoding="utf-8") as f:
        f.write(want)
    doc = json.loads(want)
    n = sum(len(g["controls"]) for g in doc["catalog"]["groups"])
    doc_meta = doc["catalog"]["metadata"]["props"]
    fv = next((p["value"] for p in doc_meta if p["name"] == "framework-version"), "?")
    print("Wrote oscal/%s (SHIELD-AI v%s, %d controls across %d groups)."
          % (os.path.basename(OUT), fv, n, len(doc["catalog"]["groups"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
