# Azure Well-Architected Framework

**[indexed, planned]** — reference card; **not compiled to OSCAL — licence-blocked** (see Notes).
**Version:** Azure Well-Architected Framework (pillars as published on Microsoft Learn; continuously updated, no release tags)
**Authority:** Microsoft (Azure)
**Type:** catalog (reference only)
**OSCAL Status:** No official OSCAL; **not compiled** — the Microsoft Learn Terms of Use forbid derivative works.
**AU/NZ Relevance:** 🟡 MEDIUM (Australia — Azure in AU central agencies), 🟡 MEDIUM (New Zealand)

## Overview

The Azure Well-Architected Framework is Microsoft's design framework for workload quality on Azure. It is founded on **five pillars**: Reliability, Security, Cost Optimization, Operational Excellence, and Performance Efficiency — each providing design principles, checklists, key design strategies, tradeoffs, and a five-level maturity model (Level 1 foundation → Level 5 future-proof). It is Azure's analogue of the AWS Well-Architected Framework (already shipped as `oscal/aws-well-architected.catalog.oscal.json`).

## Source

- **Official URL:** https://learn.microsoft.com/en-us/azure/well-architected/
- **Licence:** **Microsoft Learn Terms of Use** (no-derivative clause; see Notes)
- **Machine-readable source:** none published (the `Azure/WellArchitected-Tools` repos are MIT-licensed *tooling*, not the framework content; the framework text lives only on Learn)
- **Last Verified:** 2026-12-14

## Notes — licence-blocked from OSCAL (honest)

The Azure Well-Architected Framework content is hosted **only** on Microsoft Learn, and the [Learn Terms of Use](https://learn.microsoft.com/en-us/legal/termsofuse) state: *"You may not modify, copy, distribute, transmit, publicly display, perform, reproduce, publish, license, **create derivative works from**, transfer or sell any information, software, products or services obtained from the Services (except for your own, personal, non-commercial use)."*

Compiling the framework into an OSCAL catalogue (a derivative work) and redistributing it in this registry is **not permitted** under that clause — the same licence-blocked class as OSSTMM (CC BY-NC-ND) and ISO 27018 (no redistributable encoding). Nothing is shipped, and the card says so plainly rather than inventing a workaround (e.g. the MIT-licensed tool repos contain no framework text; the Learn PDF export carries the same terms).

**Unlock condition:** the catalog becomes buildable if Microsoft publishes the framework under a permissive licence (e.g. the CC BY 4.0 that `MicrosoftDocs/azure-docs` already carries for many guides) or ships a structured machine-readable export — the same custom-lens-JSON pattern AWS provides. Watch item: Microsoft's docs repos are CC BY 4.0 for substantial content; if the well-architected content moves into a public CC BY repo or a structured artifact appears, re-evaluate against the AWS catalogue as the template.

---

**Last Verified:** 2026-12-14
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official.
<!-- Azure WAF: Microsoft Learn ToU forbids derivative works — do not compile to OSCAL or reproduce Learn text in the registry. -->
