# Penetration Testing Execution Standard (PTES)

**[indexed, planned]** — reference card; PTES is a **process standard**, not a control catalogue, so no PTES OSCAL catalogue is shipped (see Notes).
**Version:** PTES 1.1 (2014); v2.0 work in progress
**Authority:** PTES project (community / "The PTES Team")
**Type:** catalog (reference only)
**OSCAL Status:** No official OSCAL; **not compiled to OSCAL** — by design (see Notes).
**AU/NZ Relevance:** 🟡 MEDIUM (Australia), 🟡 MEDIUM (New Zealand)
**Related shipped catalogs:** OWASP WSTG security-testing catalogue (`wstg.catalog.oscal.json`) is the shipped testing-layer analogue; ISM/PCI DSS carry the pentest *requirements* PTES sequences.

## Overview

The Penetration Testing Execution Standard (PTES) defines **how a penetration test is planned, executed and reported** — a seven-phase **process**: Pre-engagement Interactions → Intelligence Gathering → Threat Modeling → Vulnerability Analysis → Exploitation → Post Exploitation → Reporting.

## Source

- **Official URL:** https://www.pentest-standard.org/
- **Redistributable docs:** https://github.com/pentest-standard/docs (GNU Free Documentation License 1.2)
- **Last Verified:** 2026-12-12

## Notes — why no OSCAL catalogue (honest)

PTES is a **process/methodology**, not a collection of assessable controls. Encoding its phases as an OSCAL **catalog** (a set of assessed controls) would misframe a delivery process as a compliance obligation. The registry's shipped **OWASP WSTG testing catalogue** is the correct OSCAL-shaped artefact for the testing layer, because each WSTG test is a single repeatable check. For running an engagement, use PTES to sequence the work; for the machine-checkable "what to verify", use the WSTG catalogue.

If a future client engagement needs the PTES phases as OSCAL, it maps more naturally onto OSCAL's **assessment-plan / assessment-results** model than a catalog — flagged as a possible future profile, not a catalog.

---

**Last Verified:** 2026-12-12
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official.