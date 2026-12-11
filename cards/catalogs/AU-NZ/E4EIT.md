# ASD Essentials for Enterprise IT (E4EIT)

**[shipped]** — reference card. This describes the framework and links the official sources; the authoritative OSCAL catalog is vendored at `oscal/e4eit.catalog.oscal.json`.
**Version:** ESSENTIALS-ENTERPRISE-IT-1 (OSCAL v2026.10.15)
**Published:** 15 October 2026 (ASD/ACSC)
**Authority:** Australian Signals Directorate — Australian Cyber Security Centre
**Type:** catalog
**OSCAL Status:** Official — ASD ships the OSCAL catalog, eight domain profiles, eight resolved catalogs and a mapping collection for this framework.
**AU/NZ Relevance:** 🔴 HIGH (Australia), 🟡 MEDIUM (New Zealand)

## Overview

ASD Essentials for Enterprise IT (E4EIT) is ASD's evolution of the Essential Eight: a prioritised, outcome-focused framework guiding organisations to protect enterprise IT environments against sophisticated cyber threats. It replaces the one-maturity-level view of the Essential Eight with a **Principles → Actions → Domains** structure, so organisations can sequence effort and report posture per domain rather than as a single maturity score.

The framework is the enterprise-IT chapter of the ASD Essentials series (enterprise IT, operational technology and cloud chapters share the same layer structure) and is a Horizon 1/2 deliverable of the 2023–2030 Australian Cyber Security Strategy. ASD publishes "Transitioning from the Essential Eight" guidance for existing E8 implementations.

## Source

- **Official URL:** https://www.cyber.gov.au/e4eit (chapter) — https://cyber.gov.au/e4eit/oscal (OSCAL releases)
- **OSCAL URL:** https://cyber.gov.au/e4eit/oscal/v2026.10.15/artifacts/E4EIT_catalog.json
- **Vendored OSCAL catalog:** `oscal/e4eit.catalog.oscal.json` (v2026.10.15, OSCAL 1.2.3, official)
- **Official OSCAL artifacts:** https://cyber.gov.au/e4eit/oscal/v2026.10.15/artifacts/
- **Authoritative mirror:** https://github.com/AustralianCyberSecurityCentre/e4eit-oscal (JSON/XML/YAML)
- **Last Verified:** 2026-12-10

## Coverage

- **5 principles:** Govern (GOV), Identify (IDE), Protect (PRO), Detect (DET), Respond (RES)
- **28 principle groups, 58 actions** (the controls, ids like `IT.GOV-01.1`)
- **8 domains** (carried as props on every control): governance-and-culture, visibility-and-response, identity-services, privileged-environments, business-systems, boundary-services, user-devices, critical-processes-and-services
- **Mapping collection:** E4EIT ↔ ISM (156), ↔ Essential Eight (169), ↔ NIST CSF 2.0 (205), ↔ SP 800-171 r3 (179), ↔ AESCSF (183) — all `intersects-with` relationships

Note: the mirrors' metadata title field reads "Assessment evidence guide for enterprise IT" — that is the release's catalog title as shipped by ASD; the content is the E4EIT principles/actions framework.

## AU/NZ Applicability

### Australia
- **Regulatory:** the framework that succeeds the Essential Eight; central to ASD's cyber uplift program under the 2023–2030 Cyber Security Strategy
- **Industry Relevance:** All AU organisations modernising their E8/ISM posture; enterprise IT, OT and cloud chapters
- **Compliance Context:** E4EIT actions map onto ISM controls (ASD's own mapping collection); posture reporting moves from a single E8 maturity level to per-domain assessment

### New Zealand
- **Regulatory:** reference (no NZ requirement to adopt)
- **Industry Relevance:** NZ organisations adopting AU-style baselines
- **Compliance Context:** Optional reference alongside ISM/NZISM.

## Cross-References

- Australian ISM (official OSCAL), Essential Eight (predecessor), NIST CSF 2.0, NIST SP 800-171 r3, AESCSF (the mapping collection covers all five)

## Notes

The vendored catalog is **official, regulator-shipped OSCAL** — this card does not restate the honest-status caveat other AU cards need. It is vendored as-shipped (sha256-pinned) and validated by the pinned NIST catalog schema gate.

The 8 domain profiles and 8 resolved catalogs shipped upstream in the same release are not yet vendored in this repository; if you need a domain-scoped baseline (e.g. identity-services: 35 actions), they are available at the official artifacts URL or the ACSC mirror.

---

**Last Verified:** 2026-12-10
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated. Version and control-count figures here are best-effort from the linked official source — verify them against the publication before relying on them.
