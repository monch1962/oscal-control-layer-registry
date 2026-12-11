# CIRMP Rules 2023

**[shipped]** — reference card. This describes the framework and links official sources; the linked OSCAL catalogue is an analyst-maintained, unofficial derivation.

**Version:** Compilation No. 2 (Security of Critical Infrastructure (Critical Infrastructure risk management program) Rules (LIN 23/006) 2023)
**Published:** compilation date 10 June 2026
**Authority:** Australian Government (Federal Register of Legislation / Department of Home Affairs)
**OSCAL Status:** Analyst-maintained OSCAL (unofficial — no regulator-published OSCAL; the linked catalogue is curated from the compiled instrument)
**AU/NZ Relevance:** 🟢 HIGH (Australia), 🟢 LOW (New Zealand)

## Overview

The Critical Infrastructure Risk Management Program (CIRMP) Rules are the principal subordinate instrument under the Security of Critical Infrastructure Act 2018 (SOCI Act). They define the risk-management program obligations that a required critical infrastructure asset's responsible entity must establish, maintain and review — all-hazards material-risk obligations (the baseline) and, for enhanced-risk assets, the additional cyber-security obligations added by the 2026 amendments. The OSCAL catalogue models these as controls so the program obligations can be planned and cross-walked in a compliance toolchain.

## Source

- **Official URL:** https://www.legislation.gov.au/Details/F2026C00562
- **OSCAL (vendored in this repository):** https://github.com/monch1962/oscal-control-layer-registry/blob/main/oscal/cirmp-rules.catalog.oscal.json
- **Last Verified:** 2026-12-10

## Coverage

The catalogue covers the Part 2 risk-management-program obligation sections of the Rules (the baseline obligations and the enhanced sections: material-risk definition, business-critical data, operational technology, enhanced requirements, personnel, supply chain, and physical/natural). It is an analyst-paraphrased summary of what the instrument imposes, not a verbatim transcription.

## AU/NZ Applicability

### Australia
- **Regulatory:** SOCI Act CIRMP obligations for critical infrastructure assets and their material suppliers
- **Industry Relevance:** operators of critical infrastructure (energy, communications, water, transport, data storage, and the other SOCI asset classes)
- **Compliance Context:** the responsible entity for a required asset must maintain a CIRMP; the registry describes the framework, it does not decide who must comply

### New Zealand
- **Regulatory:** not a NZ framework; NZ reference only
- **Industry Relevance:** NZ organisations operating or supplying AU critical infrastructure
- **Compliance Context:** limited direct applicability in NZ

## Cross-References

- SOCI Act 2018, AESCSF (Australian energy sector), Australian ISM

## Notes

No regulator publishes an OSCAL form of the CIRMP Rules. The OSCAL catalogue is **vendored in this repository** at `oscal/cirmp-rules.catalog.oscal.json` — an analyst-maintained, unofficial derivation converted from the compiled Rules (pinned compilation id F2026C00562, verified against the Federal Register on 2026-12-10; see `oscal/VERSION-VERIFICATION.md`) and paraphrasing obligations in plain language. It is suitable for planning and cross-walk use, not as the legal basis for an assurance sign-off without counsel review. Verify every obligation against the compiled instrument before relying on it.

---

**Last Verified:** 2026-12-10
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated. Version and control-count figures here are best-effort from the linked official source — verify them against the publication before relying on them.