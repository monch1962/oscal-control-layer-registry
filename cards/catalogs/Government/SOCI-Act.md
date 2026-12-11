# SOCI Act 2018

**[shipped]** — reference card. This describes the framework and links official sources; the linked OSCAL catalogue is an analyst-maintained, unofficial derivation.

**Version:** Compilation No. 9 (Security of Critical Infrastructure Act 2018 (No. 29, 2018))
**Published:** compilation date 4 June 2026
**Authority:** Australian Government (Federal Register of Legislation / Department of Home Affairs)
**OSCAL Status:** Analyst-maintained OSCAL (unofficial — no regulator-published OSCAL; the linked catalogue is curated from the compiled instrument)
**AU/NZ Relevance:** 🟢 HIGH (Australia), 🟢 LOW (New Zealand)

## Overview

The Security of Critical Infrastructure Act 2018 (SOCI Act) is the Australian legislation governing the security of critical infrastructure assets. It establishes the asset classes, the positive security obligations, the risk-management program regime (exercised through the CIRMP Rules), and the enhanced obligations for systems of national significance. The OSCAL catalogue models its cyber-security and risk-management obligations as controls so they can be planned and cross-walked in a compliance toolchain; it is scoped to those obligations and marks other parts as out-of-scope.

## Source

- **Official URL:** https://www.legislation.gov.au/Details/C2026C00213
- **OSCAL (vendored in this repository):** https://github.com/monch1962/oscal-control-layer-registry/blob/main/oscal/soci-act.catalog.oscal.json
- **Last Verified:** 2026-12-10

## Coverage

The catalogue covers the SOCI Act's cyber-security and risk-management obligations (Parts 2A, 2AA, 2B, 2C) — including the systems-of-national-significance (SoNS) enhanced obligations — and references other parts as clearly-marked out-of-scope placeholders so the scoped set is not mistaken for the whole Act.

## AU/NZ Applicability

### Australia
- **Regulatory:** critical-infrastructure security obligations under the SOCI Act and its subordinate instruments
- **Industry Relevance:** operators of critical infrastructure assets (energy, communications, water, transport, data storage, financial market infrastructure, and the other asset classes)
- **Compliance Context:** responsible entities must comply with the positive security obligations and maintain a CIRMP where required; the registry describes the framework, it does not decide who must comply

### New Zealand
- **Regulatory:** not a NZ framework; NZ reference only
- **Industry Relevance:** NZ organisations operating or supplying AU critical infrastructure
- **Compliance Context:** limited direct applicability in NZ

## Cross-References

- CIRMP Rules 2023, AESCSF (Australian energy sector), Australian ISM

## Notes

No regulator publishes an OSCAL form of the SOCI Act. The OSCAL catalogue is **vendored in this repository** at `oscal/soci-act.catalog.oscal.json` — an analyst-maintained, unofficial derivation converted from the compiled Act (pinned compilation id C2026C00213, verified against the Federal Register on 2026-12-10; see `oscal/VERSION-VERIFICATION.md`) and paraphrasing obligations in plain language. It is suitable for planning and cross-walk use, not as the legal basis for an assurance sign-off without counsel review. Verify every obligation against the compiled instrument before relying on it.

---

**Last Verified:** 2026-12-10
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated. Version and control-count figures here are best-effort from the linked official source — verify them against the publication before relying on them.