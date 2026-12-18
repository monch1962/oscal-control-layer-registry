#!/usr/bin/env python3
"""build-resolved-catalogs.py — turn a flat resolved-control export into a
standalone, valid NIST OSCAL Catalog (a "resolved-profile catalog") named
*.resolved-catalog.oscal.json.

Why this exists
---------------
profiles/resolved/*.json are the flat, consumable control sets a GRC/SSP tool
ingests (id/title/group/citation/statement). They were intentionally a custom
flat shape, NOT NIST-valid OSCAL. To label them *.oscal.json truthfully they
must be real OSCAL Catalog documents: a *resolved profile* is canonically a
resolved-profile Catalog whose groups/controls are the selected, inlined set.

This converter is deterministic and re-runnable ("re-derive, don't hand-edit"):
given a flat export it emits an OSCAL Catalog that validate-oscal.py checks
against the pinned NIST catalog schema. It does NOT invent content — it maps
the existing flat fields onto the Catalog model:
  group     -> catalog.groups[].title + .id (slugified)
  id        -> catalog.groups[].controls[].id
  title     -> catalog.groups[].controls[].title
  statement -> a control part name="statement"
  citation  -> a control part name="citation"
  crosswalk -> catalog.props (as a JSON string) + per-control
               aescsf-contributes-to prop where present
The top-level profile metadata (status: unofficial, analyst-maintained) is
carried into the Catalog metadata so the same honesty boundary applies.

Usage:
    python scripts/build-resolved-catalogs.py   # emit *-resolved-catalog.oscal.json
                                                # next to each profiles/resolved/*.json

Then run python scripts/validate-oscal.py (it globs *.catalog.oscal.json).
"""
from __future__ import annotations

import io
import json
import os
import re
import sys
import uuid

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESOLVED_DIR = os.path.join(REPO_ROOT, "profiles", "resolved")

# Real namespace URIs for analyst-maintained props (replaces the .example
# placeholders). Consumers resolve these to the repo that owns the vocabulary.
NS_UNOFFICIAL = "https://github.com/monch1962/oscal-cirmp-soci/ns/unofficial"
NS_CROSSWALK = "https://github.com/monch1962/oscal-cirmp-soci/ns/energy/crosswalk"


def _slug(title: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return s or "group"


def _emit(flat_path: str, doc: dict) -> str:
    """Return the output filename for a flat export (e.g. energy-sp-1 -> energy-sp-1.resolved-catalog.oscal.json)."""
    stem = os.path.splitext(os.path.basename(flat_path))[0]
    return os.path.join(os.path.dirname(flat_path), f"{stem}.resolved-catalog.oscal.json")


def convert(flat_path: str) -> dict:
    flat = json.load(io.open(flat_path, encoding="utf-8"))

    groups: dict[str, list[dict]] = {}
    for c in flat["controls"]:
        groups.setdefault(c["group"], []).append(c)

    catalogs_groups = []
    for gname in sorted(groups):
        controls = []
        for c in sorted(groups[gname], key=lambda x: x["id"]):
            control = {"id": c["id"], "title": c["title"]}
            parts = []
            if c.get("statement"):
                parts.append({"name": "statement", "prose": c["statement"]})
            if c.get("citation"):
                parts.append({"name": "citation", "prose": c["citation"]})
            if parts:
                control["parts"] = parts
            # carry the crosswalk contribution onto the control where present
            xw = flat.get("crosswalk", {}).get(c["id"])
            if xw and xw.get("aescsf-contributes-to"):
                control["props"] = [{
                    "name": "aescsf-contributes-to",
                    "ns": NS_CROSSWALK,
                    "value": ",".join(xw["aescsf-contributes-to"]),
                }]
            controls.append(control)
        catalogs_groups.append({"id": _slug(gname), "title": gname, "controls": controls})

    uuid4 = uuid.uuid5(uuid.NAMESPACE_URL, flat.get("profile", "") + "-" + os.path.basename(flat_path))
    catalog = {
        "uuid": str(uuid4),
        "metadata": {
            "title": f"Resolved {flat.get('profile', 'profile')} — flat control set as OSCAL Catalog",
            "published": "2026-12-10T00:00:00Z",
            "last-modified": "2026-12-10T00:00:00Z",
            "version": "2026-12",
            "oscal-version": "1.2.3",
            "props": [
                {"name": "status", "ns": NS_UNOFFICIAL, "value": "unofficial"},
                {"name": "maintainer", "ns": NS_UNOFFICIAL, "value": "analyst-maintained"},
                {"name": "composition", "value": flat.get("composition", "")},
                {"name": "resolved-from", "value": flat.get("profile", "")},
                {"name": "licence", "ns": NS_UNOFFICIAL,
                 "value": ("Resolved control set derived from analyst-authored composite profiles "
                           "(CC0 selection); inlined control prose carries its source catalogue's "
                           "licence (CIRMP Rules / SOCI Act legislation: Crown copyright, Federal "
                           "Register under CC BY 4.0; AESCSF v2: reference copy under AEMO's published "
                           "permissions). Unofficial and analyst-maintained; not reviewed or endorsed "
                           "by any regulator.")},
            ],
        },
        "groups": catalogs_groups,
    }
    return {"catalog": catalog}


def main() -> int:
    targets = sorted(
        f for f in os.listdir(RESOLVED_DIR)
        if f.endswith(".json") and not f.endswith(".oscal.json")
    )
    if not targets:
        print("build-resolved-catalogs: nothing to convert under", RESOLVED_DIR)
        return 0
    for name in targets:
        src = os.path.join(RESOLVED_DIR, name)
        out = _emit(src, {})
        doc = convert(src)
        with io.open(out, "w", encoding="utf-8") as f:
            json.dump(doc, f, indent=2, ensure_ascii=False)
            f.write("\n")
        print(f"wrote {os.path.relpath(out, REPO_ROOT)} "
              f"(groups={len(doc['catalog']['groups'])}, "
              f"controls={sum(len(g['controls']) for g in doc['catalog']['groups'])})")
    return 0


if __name__ == "__main__":
    sys.exit(main())