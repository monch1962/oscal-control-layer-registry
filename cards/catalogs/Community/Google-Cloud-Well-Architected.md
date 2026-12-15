# Google Cloud Architecture Framework (GCAF)

**[indexed, planned]** — reference card; **not compiled to OSCAL yet** — buildable under CC BY 4.0 but currently prose-only with no stable machine-readable ids (see Notes).
**Version:** Google Cloud Architecture Framework (pillars as published on docs.cloud.google.com; continuously updated, no release tags)
**Authority:** Google Cloud
**Type:** catalog (reference only)
**OSCAL Status:** No official OSCAL; **not compiled** — described on the card despite an authorising licence because the source lacks a structured, stable-id encoding.
**AU/NZ Relevance:** 🟡 MEDIUM (Australia), 🟡 MEDIUM (New Zealand)

## Overview

The Google Cloud Architecture Framework (Google's Well-Architected equivalent) is organised around **six pillars**: Operational excellence, Security/privacy/compliance, Reliability, Cost optimization, Performance optimization, and Sustainability — each with core principles and best-practice recommendations. It is Google's analogue of the AWS Well-Architected Framework (already shipped as `oscal/aws-well-architected.catalog.oscal.json`).

## Source

- **Official URL:** https://docs.cloud.google.com/architecture/framework
- **Licence:** **Creative Commons Attribution 4.0** (verified on the framework and pillar pages) — a derivative OSCAL catalogue is permitted with attribution
- **Machine-readable source:** **none published** — the framework ships as rendered HTML/markdown prose pages; no JSON/YAML/CSV artifact, no stable principle/question ids (unlike AWS's custom-lens JSON with `SEC01_BP01`-style ids), no release tags
- **Last Verified:** 2026-12-14

## Notes — buildable licence, not-yet-buildable source (honest)

The licence is **not** the blocker here, unlike OSSTMM/ISO/Azure: the GCAF is CC BY 4.0, so compiling it into an OSCAL catalogue (with attribution) would be permitted. The blocker is the **source form**: the framework is prose-only, with no stable identifiers for its principles, no machine-readable artefact, and no versioned releases. A catalogue built today would be a **PSPF-class analyst-maintained rendering** (analyst-assigned ids, manual re-review each time the docs move) — a permanent maintenance tax, and a fidelity downgrade next to the deterministic, machine-verified AWS catalogue.

**Unlock condition:** the catalog becomes buildable with generator quality if Google publishes a structured encoding (ids, machine format, release tags) — its recent "evaluate workloads using an agent skill" direction is the watch item. Until then, if the user explicitly wants GCP coverage today over determinism, the fallback is a PSPF-class analyst-maintained catalogue (see the PSPF recipe in the build docs) — deliberately NOT shipped yet because it would be the registry's only non-deterministic generated catalogue.

---

**Last Verified:** 2026-12-14
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official.
<!-- GCAF: CC BY 4.0 permits a build; blocker is prose-only source without stable ids. Revisit if Google ships a structured encoding. -->
