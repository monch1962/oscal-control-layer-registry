"""Shared licence determinations for registry-emitted OSCAL documents.

Both generators (build-resolved-catalogs.py and generate-energy-profiles.py)
attach licence props to the resolved catalogs they emit; before this module
the sentence was copy-pasted twice and could drift (the licence gate in
validate-catalogs.py only catches drift against the MANIFEST, not between
the two generators' versions). Import from here:

    sys.path.insert(0, .../scripts)
    from _licence import NS_UNOFFICIAL, LICENCE_PROFILE, LICENCE_RESOLVED

The sentences are the canonical wording the licence gate asserts (substring
match against metadata/licence-manifest.json), so changing them here requires
regenerating the emitted documents AND updating the manifest in the same
commit.
"""

from __future__ import annotations

# Real namespace URI for analyst-maintained props (same vocabulary the
# upstream cirmp-soci authoring repo owns).
NS_UNOFFICIAL = "https://github.com/monch1962/oscal-cirmp-soci/ns/unofficial"

# Profile-level licence: the selection/tailoring/crosswalk content is CC0;
# imported control prose keeps its source catalogue's licence.
LICENCE_PROFILE = (
    "Profile selection, tailoring and crosswalk content are analyst-authored (CC0); "
    "imported control prose carries its source catalogue's licence (CIRMP Rules / SOCI Act "
    "legislation: Crown copyright, reproduced from the Federal Register under CC BY 4.0; "
    "AESCSF v2: reference copy under AEMO's published permissions). Unofficial and "
    "analyst-maintained; not reviewed or endorsed by any regulator."
)

# Resolved-catalog licence: the flat set is derived from analyst-authored
# composites; inlined prose keeps the source catalogue's licence.
LICENCE_RESOLVED = (
    "Resolved control set derived from analyst-authored composite profiles "
    "(CC0 selection); inlined control prose carries its source catalogue's "
    "licence (CIRMP Rules / SOCI Act legislation: Crown copyright, Federal "
    "Register under CC BY 4.0; AESCSF v2: reference copy under AEMO's published "
    "permissions). Unofficial and analyst-maintained; not reviewed or endorsed "
    "by any regulator."
)