# Energy-Supplier Profiles

**[shipped]** — reference card for the energy-supplier composite OSCAL **profiles**. This describes and links the profile set; it is not itself a catalogue.

**Type:** profile
**Version:** 2026-12
**Published:** 2026-12-10
**Authority:** Analyst-maintained composite (no regulator publishes these profiles)
**OSCAL Status:** Analyst-maintained OSCAL profiles (unofficial) — composite of the vendored CIRMP catalogue and the community AESCSF v2 catalogue, with an analyst crosswalk
**AU/NZ Relevance:** 🔴 HIGH (Australia), 🟢 LOW (New Zealand)

## Overview

These are the registry's first OSCAL **profiles** — the "tailoring" layer of the control-layer registry. An Australian electricity supplier is bound by three instruments at once — the SOCI Act, the CIRMP Rules, and the AESCSF (AEMO's energy-sector framework). The two `energy-*` profiles show how that composes on the OSCAL model: they import the CIRMP all-hazards obligations alongside the AESCSF v2 cyber overlay, and their `alter` directives attach an analyst CIRMP→AESCSF crosswalk.

- `energy-sp-1.profile.oscal.json` — CIRMP baseline (6) + AESCSF v2 SP1 (123) — a baseline s.4(1) asset.
- `energy-sp-2.profile.oscal.json` — CIRMP enhanced (13) + AESCSF v2 SP2 (275) — an enhanced s.4A(1) / SoNS asset.
- `resolved/energy-sp-1.resolved-catalog.oscal.json` / `resolved/energy-sp-2.resolved-catalog.oscal.json` — the flat control sets re-exported as **valid OSCAL Catalogs** (the resolved-profile form, schema-gated).

## Source

- **Official Source:** https://github.com/monch1962/oscal-cirmp-soci
- **OSCAL (vendored in this repository):** https://github.com/monch1962/oscal-control-layer-registry/blob/main/profiles/energy-sp-1.profile.oscal.json
- **Last Verified:** 2026-12-10

## What the profiles import

Each profile imports exactly the catalogues it needs, and every referenced control id is verified to exist by the CI gate:

- `oscal/cirmp-rules.catalog.oscal.json` — CIRMP all-hazards / cyber / personnel / supply-chain / physical obligations.
- `oscal/aescsf-v2.catalog.oscal.json` — the community AESCSF v2 catalogue (vendored from badenh/aescsf-oscal).
- `oscal/aescsf-cirmp-crosswalk.py` — the analyst crosswalk, attached via `alter` (e.g. CIRMP-S8B credential-compromise / phishing-resistant MFA → `access-1h`, `access-1i`, `access-ap4`).

## AU/NZ Applicability

### Australia
- **Regulatory:** SOCI Act + CIRMP for critical infrastructure; AESCSF for energy-sector operators (AEMO)
- **Industry Relevance:** electricity suppliers and other critical-infrastructure operators
- **Compliance Context:** the profiles model what a supplier must *bring into scope*; they never assert a system satisfies the controls

### New Zealand
- **Regulatory:** not a NZ framework; NZ reference only
- **Industry Relevance:** NZ organisations operating or supplying AU critical infrastructure
- **Compliance Context:** limited direct applicability in NZ

## Cross-References

- CIRMP Rules 2023, SOCI Act 2018, AESCSF v2

## Notes

These profiles are **analyst-maintained and unofficial** — no Australian government body (ASD, ACSC, Home Affairs, AEMO) has reviewed or endorsed them, and the crosswalk is analyst judgement, not a regulator claim. The **Official Source** above is the upstream maintenance repo (`oscal-cirmp-soci`), not a regulator: that is where these profile artifacts are authored and regenerated. They select and tailor catalogue controls; they never assert any system satisfies them. Treat them as planning / cross-walk material, not the legal basis for an assurance sign-off without counsel review. Full provenance in `profiles/README.md`.

---

**Last Verified:** 2026-12-10
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated. Version and control-count figures here are best-effort from the linked sources — verify them against the published profiles before relying on them.