#!/usr/bin/env python3
"""generate-energy-profiles.py — re-derive the registry's energy-supplier
composite profiles and their resolved catalogs from the vendored source pin
(data/energy-supplier/, vendored verbatim from monch1962/oscal-cirmp-soci).

Why this exists
---------------
The registry's energy profiles (profiles/energy-sp-*.profile.oscal.json) and
their resolved control sets (profiles/resolved/energy-sp-*.resolved-catalog.oscal.json)
are analyst-maintained composites authored upstream in oscal-cirmp-soci. This
generator is the single-source-of-truth bridge: it reads the committed pin,
re-points the import hrefs to the registry's own layout, and emits both OSCAL
documents — so "the registry tracks upstream" is a byte-checkable fact, not a
README promise.

It does NOT invent content. The pin holds the profiles and flat resolved
exports exactly as cirmp-soci emitted them; this script only (a) rewrites the
import hrefs (catalog/cirmp-rules... -> oscal/cirmp-rules... and
source/aescsf/... -> oscal/aescsf-v2..., plus the crosswalk data-href -> the
registry's oscal/aescsf-cirmp-crosswalk.py), and (b) converts the flat JSON
export to a valid OSCAL Catalog via the same shape the build-resolved-catalogs
converter uses.

Usage:
    python scripts/generate-energy-profiles.py [--check]
"""

from __future__ import annotations

import importlib.util
import io
import json
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIN = os.path.join(REPO, "data", "energy-supplier")
PROFILE_OUT = os.path.join(REPO, "profiles")
RESOLVED_OUT = os.path.join(REPO, "profiles", "resolved")

NS_UNOFFICIAL = "https://github.com/monch1962/oscal-cirmp-soci/ns/unofficial"

# Licence determination must match the licence manifest and the upstream
# generators. The gate (validate-catalogs.py) asserts this sentence appears
# verbatim (whitespace-normalised) in each emitted document's licence prop.
LICENCE_PROFILE = (
    "Profile selection, tailoring and crosswalk content are analyst-authored (CC0); "
    "imported control prose carries its source catalogue's licence (CIRMP Rules / SOCI Act "
    "legislation: Crown copyright, reproduced from the Federal Register under CC BY 4.0; "
    "AESCSF v2: reference copy under AEMO's published permissions). Unofficial and "
    "analyst-maintained; not reviewed or endorsed by any regulator."
)
LICENCE_RESOLVED = (
    "Resolved control set derived from analyst-authored composite profiles "
    "(CC0 selection); inlined control prose carries its source catalogue's "
    "licence (CIRMP Rules / SOCI Act legislation: Crown copyright, Federal "
    "Register under CC BY 4.0; AESCSF v2: reference copy under AEMO's published "
    "permissions). Unofficial and analyst-maintained; not reviewed or endorsed "
    "by any regulator."
)

HREF_MAP = [
    ("../catalog/cirmp-rules.catalog.json", "../oscal/cirmp-rules.catalog.oscal.json"),
    ("../source/aescsf/aescsf-v2-catalog.json", "../oscal/aescsf-v2.catalog.oscal.json"),
    (os.path.join("..", "data", "aescsf_cirmp_crosswalk.py"), "../oscal/aescsf-cirmp-crosswalk.py"),
]


def _repoint_profile(raw: dict) -> dict:
    """Rewrite import hrefs to the registry layout, leaving all content intact."""
    for imp in raw.get("profile", {}).get("imports", []):
        href = imp.get("href", "")
        for old, new in HREF_MAP:
            if old in href:
                imp["href"] = href.replace(old, new)
    blob = json.dumps(raw, ensure_ascii=False)
    for old, new in HREF_MAP:
        blob = blob.replace(old, new)
    return json.loads(blob)


def _resolved_catalog_from_pin(sp: str) -> dict:
    """Convert the vendored flat export to a valid OSCAL Catalog by delegating
    to build-resolved-catalogs.convert — ONE canonical derivation, so the
    uuid seed, group slugs and mapping can never drift between the two
    paths. convert() reads a flat path and returns the OSCAL catalog; the
    licence prop is added after conversion (convert does not emit one)."""
    # build-resolved-catalogs.py has a hyphen in its filename, so it cannot be
    # `import`ed by name — load it via importlib.spec_from_file_location.
    brc_path = os.path.join(REPO, "scripts", "build-resolved-catalogs.py")
    spec = importlib.util.spec_from_file_location("build_resolved_catalogs", brc_path)
    build_resolved_catalogs = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(build_resolved_catalogs)

    flat_path = os.path.join(PIN, f"energy-sp-{sp}.json")
    doc = build_resolved_catalogs.convert(flat_path)
    md = doc["catalog"]["metadata"]
    md.setdefault("props", [])
    if not any(p.get("name") == "licence" for p in md["props"]):
        md["props"].append({"name": "licence", "ns": NS_UNOFFICIAL, "value": LICENCE_RESOLVED})
    return doc


def build() -> dict[str, str]:
    """Return {relative_output_path: emitted_text} for every file this script owns."""
    out: dict[str, str] = {}
    for sp in ("1", "2"):
        raw = json.load(io.open(os.path.join(PIN, f"energy-sp-{sp}.profile.json"), encoding="utf-8"))
        prof = _repoint_profile(raw)
        md = prof["profile"]["metadata"]
        md.setdefault("props", [])
        if not any(p.get("name") == "licence" for p in md["props"]):
            md["props"].append({"name": "licence", "ns": NS_UNOFFICIAL, "value": LICENCE_PROFILE})
        out[f"profiles/energy-sp-{sp}.profile.oscal.json"] = (
            json.dumps(prof, indent=2, ensure_ascii=False) + "\n")

        out[f"profiles/resolved/energy-sp-{sp}.resolved-catalog.oscal.json"] = (
            json.dumps(_resolved_catalog_from_pin(sp), indent=2, ensure_ascii=False) + "\n")
    return out


def main() -> int:
    want = build()
    if "--check" in sys_argv():
        stale = []
        for rel, emitted in sorted(want.items()):
            path = os.path.join(REPO, rel)
            try:
                have = io.open(path, encoding="utf-8").read()
            except FileNotFoundError:
                have = ""
            if have != emitted:
                stale.append(rel)
        if stale:
            print("ERROR: energy profiles are stale vs data/energy-supplier pin: " + ", ".join(stale))
            print("Run: python scripts/generate-energy-profiles.py")
            return 1
        print("OK: energy profiles match the vendored cirmp-soci source pin.")
        return 0
    for rel, emitted in want.items():
        path = os.path.join(REPO, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        io.open(path, "w", encoding="utf-8").write(emitted)
        print(f"wrote {rel}")
    return 0


def sys_argv() -> list[str]:
    import sys
    return sys.argv


if __name__ == "__main__":
    raise SystemExit(main())