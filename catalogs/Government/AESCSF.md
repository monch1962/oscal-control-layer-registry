# Australian Energy Sector Cyber Security Framework (AESCSF)

**[shipped]** — reference card. This describes the framework and links official sources; it is not itself an OSCAL catalog.

**Version:** v2 (AESCSF Core workbook, AEMO)
**Published:** ongoing (AEMO maintains the framework)
**Authority:** Australian Energy Market Operator (AEMO), with ACSC and CISC
**OSCAL Status:** Community-generated OSCAL (unofficial — AEMO publishes no OSCAL; the linked catalog is community-authored)
**AU/NZ Relevance:** 🟢 LOW (Australia), 🟢 LOW (New Zealand)

## Overview

AESCSF is the cyber security maturity and assessment framework for the Australian energy sector — electricity, gas and liquid fuels — developed by the Australian Energy Market Operator (AEMO) in partnership with industry, the Australian Cyber Security Centre (ACSC) and the Cyber and Infrastructure Security Centre (CISC). It addresses critical infrastructure protection and operational resilience for energy-sector operators.

## Source

- **Official URL:** https://aemo.com.au/initiatives/major-programs/cyber-security/aescsf-framework-and-resources
- **OSCAL (community, unofficial):** https://github.com/badenh/aescsf-oscal
- **Last Verified:** 2026-12-10

## Coverage

AEMO publishes AESCSF as documentation (PDF) and the criteria as an Excel workbook; it does not publish an OSCAL form. The community repository converts the AEMO AESCSF v2 Core workbook into OSCAL, exposing:

- AESCSF v2 OSCAL catalog (JSON, XML, YAML)
- OSCAL profiles for each Maturity Indicator Level (MIL), each Security Profile, and each SP × MIL intersection
- Resolved OSCAL profile catalogs for all of the above

## AU/NZ Applicability

### Australia
- **Regulatory:** applies to operators of critical energy infrastructure (generation, transmission, distribution, market operators) and their material suppliers, per the energy regulatory framework
- **Industry Relevance:** energy operators, control-system (SCADA/OT) operators, and suppliers to the energy sector
- **Compliance Context:** scope is set by the energy regulatory framework; the registry does not decide who must comply

### New Zealand
- **Regulatory:** not a NZ framework; NZ reference only
- **Industry Relevance:** NZ organisations serving AU energy infrastructure
- **Compliance Context:** limited direct applicability in NZ

## Cross-References

- CIRMP (SOCI Act), Australian ISM, NIST SP 800-53

## Notes

AEMO does not publish an official OSCAL version of AESCSF. The OSCAL catalog and profiles linked here are **community-generated and unofficial** (badenh/aescsf-oscal), built from AEMO's published v2 Core workbook — treat them as community-maintained, not regulator-endorsed. Verify outputs against the authoritative AEMO workbook before relying on them.

---

**Last Verified:** 2026-12-10
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated. Version and control-count figures here are best-effort from the linked official source — verify them against the publication before relying on them.