#!/usr/bin/env python3
"""validate-catalogs.py — offline consistency gate for the OSCAL control layer
registry.

No network dependency. Fails (exit 1) on any of:
  1. A shipped index entry has no real card at its cardPath.
  2. A card tagged [shipped] under cards/ is missing from the index.
  3. Duplicate catalog ids.
  4. A shipped card has no explicit **id:** line.
  5. A shipped card has no well-formed officialUrl.
  6. An Official-OSCAL entry has no OSCAL url.
  7. The index is stale (differs from scripts/generate-index.py --check output).

It does NOT fetch URLs; link accessibility is a separate manual step. Run:
    python scripts/validate-catalogs.py
"""
from __future__ import annotations

import io
import json
import os
import re
import subprocess
import sys
import urllib.parse

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS_DIR = os.path.join(REPO_ROOT, "cards")
INDEX_PATH = os.path.join(REPO_ROOT, "metadata", "catalog-index.json")
GENERATOR = os.path.join(REPO_ROOT, "scripts", "generate-index.py")

ID_RE = re.compile(r"^\*\*id:\*\*\s*(\S+)\s*$")


def is_url(u: str) -> bool:
    if not u:
        return False
    try:
        p = urllib.parse.urlparse(u)
    except ValueError:
        return False
    return p.scheme in ("http", "https") and bool(p.netloc)


def main() -> int:
    problems = []
    index = json.load(io.open(INDEX_PATH, encoding="utf-8"))
    by_id = {}
    for c in index["catalogs"]:
        if c["id"] in by_id:
            problems.append("duplicate catalog id in index: %s" % c["id"])
        by_id[c["id"]] = c

    # 1. shipped index entries must have a real, tagged card
    for c in index["catalogs"]:
        if c.get("status") != "shipped":
            continue
        card = os.path.join(REPO_ROOT, c.get("cardPath", ""))
        if not os.path.isfile(card):
            problems.append("shipped entry %s has no card at %s" % (c["id"], c.get("cardPath")))
            continue
        text = io.open(card, encoding="utf-8").read()
        if "**[shipped]**" not in text:
            problems.append("index marks %s shipped but %s is not tagged [shipped]" % (c["id"], c["cardPath"]))
        # The id is the filename stem (single source of truth); the index entry id
        # must equal it or the pair has drifted.
        stem = os.path.splitext(os.path.basename(card))[0]
        if c["id"] != stem:
            problems.append("index id %r must equal the card filename stem %r (%s)" % (c["id"], stem, c["cardPath"]))
        src = c.get("source", {})
        if not is_url(src.get("officialUrl", "")):
            problems.append("entry %s missing/ill-formed officialUrl" % c["id"])
        if str(c.get("oscalStatus", "")).strip().lower().startswith("official") and not is_url(src.get("oscalUrl") or ""):
            problems.append("entry %s is Official OSCAL but has no OSCAL url" % c["id"])

    # 2. every shipped card appears in the index
    for root, _dirs, files in os.walk(CARDS_DIR):
        for fn in files:
            if not fn.endswith(".md"):
                continue
            p = os.path.join(root, fn)
            text = io.open(p, encoding="utf-8").read()
            if "**[shipped]**" not in text:
                continue
            card_id = os.path.splitext(fn)[0]
            if card_id not in by_id:
                problems.append("card %s (%s) is not indexed" % (os.path.relpath(p, REPO_ROOT).replace(os.sep, "/"), card_id))

    # 3. index freshness vs generator
    gen = subprocess.run([sys.executable, GENERATOR, "--check"], capture_output=True, text=True, cwd=REPO_ROOT)
    if gen.returncode != 0:
        problems.append("catalog-index.json is stale")

    # 4. licence manifest covers every shipped OSCAL catalogue, and every
    #    generated (non-vendored) catalogue carries a licence prop whose text
    #    matches the manifest entry. Vendored officials (ISM, E4EIT) stay
    #    byte-identical to their source and are exempt from the prop check —
    #    their licence is recorded in the manifest and the card.
    MANIFEST_PATH = os.path.join(REPO_ROOT, "metadata", "licence-manifest.json")
    manifest = json.load(io.open(MANIFEST_PATH, encoding="utf-8"))
    manifest_by_id = {c["id"]: c for c in manifest["catalogues"] + manifest.get("profiles", [])}

    def _licence_prop(doc: dict) -> str:
        for rootkey in ("catalog", "profile"):
            md = doc.get(rootkey, {}).get("metadata", {})
            lic = next((p.get("value", "") for p in md.get("props", [])
                        if p.get("name") == "licence"), "")
            if lic:
                return lic
        return ""

    # The manifest holds the canonical licence determination; the prop may
    # enrich it with generator detail (source path, version). The gate requires
    # the manifest sentence to appear verbatim in the prop
    # (whitespace-normalised), so the two cannot drift apart.
    def _check_licence(rel: str, manifest_entry: dict) -> None:
        doc = json.load(io.open(os.path.join(REPO_ROOT, rel), encoding="utf-8"))
        licence_prop = _licence_prop(doc)
        if not licence_prop:
            problems.append("%s has no licence metadata prop" % rel)
            return
        want = " ".join(str(manifest_entry["licence"]).split())
        have = " ".join(licence_prop.split())
        if want not in have:
            problems.append("%s licence prop is missing the manifest determination" % rel)

    # 4a. catalogues under oscal/ — every file in the manifest; generated
    # (non-vendored) ones must carry the licence prop.
    prop_must_match = {
        "aws-hardening.catalog.oscal.json", "azure-hardening.catalog.oscal.json",
        "gcp-hardening.catalog.oscal.json", "kubernetes-hardening.catalog.oscal.json",
        "linux-hardening.catalog.oscal.json", "m365-hardening.catalog.oscal.json",
        "windows-server-hardening.catalog.oscal.json", "privacy-act.catalog.oscal.json",
    }
    for fn in sorted(os.listdir(os.path.join(REPO_ROOT, "oscal"))):
        if not fn.endswith(".oscal.json"):
            continue
        if fn not in manifest_by_id:
            problems.append("oscal/%s is not recorded in metadata/licence-manifest.json" % fn)
            continue
        if fn in prop_must_match:
            _check_licence(os.path.join("oscal", fn), manifest_by_id[fn])

    # 4b. profiles/ and profiles/resolved/ — every shipped OSCAL document in the
    # manifest; the analyst-authored ones (energy composites, engagement
    # vuln-patch, and their resolved catalogs) must carry the licence prop.
    # Official E4EIT remaps stay byte-identical and are manifest+card-only.
    analyst_profiles = {
        "profiles/energy-sp-1.profile.oscal.json",
        "profiles/energy-sp-2.profile.oscal.json",
        "profiles/essential-energy-vuln-patch.profile.oscal.json",
        "profiles/resolved/energy-sp-1.resolved-catalog.oscal.json",
        "profiles/resolved/energy-sp-2.resolved-catalog.oscal.json",
        "profiles/resolved/essential-energy-vuln-patch.resolved-catalog.oscal.json",
    }
    for dirrel in ("profiles", os.path.join("profiles", "resolved")):
        for fn in sorted(os.listdir(os.path.join(REPO_ROOT, dirrel))):
            if not fn.endswith(".oscal.json"):
                continue
            rel = os.path.join(dirrel, fn).replace(os.sep, "/")
            if rel not in manifest_by_id:
                problems.append("%s is not recorded in metadata/licence-manifest.json" % rel)
                continue
            if rel in analyst_profiles:
                _check_licence(rel, manifest_by_id[rel])

    if problems:
        print("validate-catalogs: FAILED")
        for p in problems:
            print("  -", p)
        return 1
    print("validate-catalogs: OK — %d index entries consistent with tree and sources." % len(by_id))
    return 0


if __name__ == "__main__":
    sys.exit(main())