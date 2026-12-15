#!/usr/bin/env python3
"""generate-waf-catalog.py — build the AWS Well-Architected Framework as a
deterministic OSCAL catalog.

PROVENANCE — AWS publishes the complete Well-Architected Framework as a
machine-readable custom-lens JSON (the same schema the Well-Architected Tool
consumes) in aws-samples/sample-well-architected-custom-lens, licensed
**MIT-0** (MIT No Attribution, Copyright Amazon.com, Inc.) — use, copy,
modify, merge, publish, distribute, sublicense: the most permissive AWS
licence. This catalogue is a **vendor mapping** rendering of that JSON:
AWS-authoritative content re-encoded to OSCAL by this registry under the
MIT-0 terms (no attribution required), NOT an analyst paraphrase and NOT an
AWS-published OSCAL document.

Source: well-architected-framework/well-architected-framework.json @
aws-samples/sample-well-architected-custom-lens@main (pinned commit
4278cb3b..., vendored at data/well-architected/waf-lens.json, SHA
e79b1226..., lens schema version 2021-11-01, committed 2026-11-11).

Shape per control (one control per framework question):
  - id: waf-<question-id lower> (e.g. waf-sec01); source id kept as a prop
  - parts: statement (question description), then one "best-practice" part
    per choice (title + helpful-resource display text + improvement plan)
  - props: source-id, pillar, pillar-name, helpful-resource (each choice's
    URL), risk-rules (the lens's Boolean risk conditions, NO_RISK etc.)

Deterministic: pure function of the vendored lens JSON. Usage:
    python scripts/generate-waf-catalog.py [--check]
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO_ROOT, "data", "well-architected", "waf-lens.json")
OUT = os.path.join(REPO_ROOT, "oscal", "aws-well-architected.catalog.oscal.json")
SCHEMA_PIN = "https://pages.nist.gov/OSCAL/resources/schemas/#oscal-catalog"

SOURCE_COMMIT = "4278cb3b9993d250eee479e141d3b13988f92a6c"
# Fixed pillar-code map: a NEW pillar in the upstream lens fails the lookup
# loudly (generator error) rather than silently inventing a group id.
PILLAR_CODES = {
    "operationalExcellence": "oex",
    "security": "sec",
    "reliability": "rel",
    "performance": "perf",
    "costOptimization": "cost",
    "sustainability": "sus",
}


def build() -> str:
    src = json.load(io.open(SRC, encoding="utf-8"))
    assert src.get("schemaVersion") == "2021-11-01", "lens schema drift"

    src_sha = hashlib.sha256(io.open(SRC, "rb").read()).hexdigest()
    digest = hashlib.sha256(src_sha.encode()).hexdigest()
    catalog_uuid = "%s-%s-4%s-8%s-%s" % (
        digest[0:8], digest[8:12], digest[12:15], digest[15:18], digest[20:32])
    rsrc1 = "%s-%s-4%s-8%s-%s1" % (
        digest[0:8], digest[8:12], digest[12:15], digest[15:18], digest[20:31])

    groups = []
    total = 0
    for p in src["pillars"]:
        code = PILLAR_CODES[p["id"]]
        ctrls = []
        for q in p["questions"]:
            ctrl_id = "waf-" + q["id"].lower()
            parts = [{"id": ctrl_id + "-statement", "name": "statement",
                      "prose": q.get("description", "").strip()}]
            for i, ch in enumerate(q.get("choices", []), start=1):
                bp = ch.get("title", "").strip()
                if ch.get("helpfulResource", {}).get("displayText"):
                    bp = bp + ". " + ch["helpfulResource"]["displayText"].strip()
                if ch.get("improvementPlan", {}).get("displayText"):
                    bp = bp + "\n\nImprovement plan: " + ch["improvementPlan"]["displayText"].strip()
                parts.append({"id": "%s-bp%02d" % (ctrl_id, i),
                              "name": "best-practice", "prose": bp.strip()})
            props = [
                {"name": "source-id", "value": q["id"]},
                {"name": "pillar", "value": code},
                {"name": "pillar-name", "value": p["name"]},
                {"name": "framework-version", "value": "latest (lens schema 2021-11-01, commit %s)" % SOURCE_COMMIT[:12]},
                {"name": "status", "value": "vendor mapping"},
                {"name": "maintainer", "value": "AWS Well-Architected (rendered by oscal-control-layer-registry)"},
                {"name": "licence", "value": "MIT-0 (Amazon.com, Inc.; no attribution required)"},
            ]
            for ch in q.get("choices", []):
                url = (ch.get("helpfulResource") or {}).get("url")
                if url:
                    props.append({"name": "helpful-resource", "value": url})
            for r in q.get("riskRules", []):
                props.append({"name": "risk-rule",
                              "value": "%s: %s" % (r.get("risk", "?"), r.get("condition", ""))})
            ctrls.append({"id": ctrl_id, "title": q.get("title", "").strip(),
                          "parts": parts, "props": props})
            total += 1
        groups.append({
            "id": "waf-" + code,
            "title": "%s pillar (AWS Well-Architected)" % p["name"],
            "props": [{"name": "pillar-id", "value": p["id"]},
                      {"name": "pillar-name", "value": p["name"]},
                      {"name": "pillar-code", "value": code}],
            "controls": ctrls,
        })

    provenance = (
        "AWS Well-Architected Framework, rendered as an OSCAL vendor mapping from AWS's own "
        "custom-lens JSON (schema 2021-11-01, commit %(commit)s). Source licensed MIT-0 "
        "(Amazon.com, Inc. — use, copy, modify, sublicense, no attribution); this catalogue "
        "carries the same licence and does NOT imply AWS endorsement. Pillar ids/names and "
        "question/choice ids are reproduced verbatim from the lens; statements and best-practice "
        "prose are the lens's own text. Contributes-to the ISM spine at most; never satisfies, "
        "and it is a review-and-improvement framework, not a compliance obligation."
    ) % {"commit": SOURCE_COMMIT[:12]}

    metadata = {
        "title": "AWS Well-Architected Framework (OSCAL vendor mapping)",
        "published": "2026-11-11T00:00:00Z",
        "last-modified": "2026-12-14T00:00:00Z",
        "version": "1.0.0",
        "oscal-version": "1.2.3",
        "props": [
            {"name": "status", "value": "vendor mapping"},
            {"name": "maintainer", "value": "AWS Well-Architected (rendered by oscal-control-layer-registry)"},
            {"name": "category", "value": "cloud architecture review and improvement framework"},
            {"name": "licence", "value": "MIT-0 (Amazon.com, Inc.; no attribution required)"},
            {"name": "framework-version", "value": "latest (lens schema 2021-11-01, commit %s)" % SOURCE_COMMIT[:12]},
            {"name": "benchmark-sources-hash", "value": src_sha},
            {"name": "verified-at", "value": "2026-12-14"},
            {"name": "control-count", "value": str(total)},
            {"name": "provenance", "value": provenance},
        ],
        "links": [
            {"href": "https://aws.amazon.com/architecture/well-architected/", "rel": "canonical"},
            {"href": "https://raw.githubusercontent.com/aws-samples/sample-well-architected-custom-lens/main/well-architected-framework/well-architected-framework.json", "rel": "source"},
            {"href": SCHEMA_PIN, "rel": "schema"},
        ],
    }
    resources = [{
        "uuid": rsrc1,
        "title": "AWS Well-Architected Framework custom-lens JSON (checksum-pinned, vendored)",
        "rlinks": [{"href": "https://raw.githubusercontent.com/aws-samples/sample-well-architected-custom-lens/main/well-architected-framework/well-architected-framework.json",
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
        print("OK: oscal/%s matches vendored AWS WAF lens."
              % os.path.basename(OUT) if ok
              else "ERROR: oscal/%s stale. Run generate-waf-catalog.py" % os.path.basename(OUT))
        return 0 if ok else 1
    with io.open(OUT, "w", encoding="utf-8") as f:
        f.write(want)
    doc = json.loads(want)
    n = sum(len(g["controls"]) for g in doc["catalog"]["groups"])
    nbp = sum(1 for g in doc["catalog"]["groups"] for c in g["controls"]
              for p in c["parts"] if p["name"] == "best-practice")
    print("Wrote oscal/%s (AWS WAF, %d controls across %d groups, %d best-practice parts)."
          % (os.path.basename(OUT), n, len(doc["catalog"]["groups"]), nbp))
    return 0


if __name__ == "__main__":
    sys.exit(main())
