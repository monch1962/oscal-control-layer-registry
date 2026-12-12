# Microsoft 365 — CIS M365 Foundations Benchmark (OSCAL)

**[shipped]** — reference card + OSCAL catalog at `oscal/m365-hardening.catalog.oscal.json`.
**Version:** CIS Microsoft 365 Foundations Benchmark **v7.0.0** — OSCAL catalogue v1.0.0
**Published:** benchmark released 2025; catalog rendered 11 Dec 2026
**Authority:** Center for Internet Security (CIS)
**Type:** catalog — unofficial, analyst-maintained rendering (machine-vendored source, Prowler Apache-2.0)
**OSCAL Status:** [Analyst-maintained OSCAL rendering (official OSCAL status — see Notes)]
**AU/NZ Relevance:** 🟢 HIGH (Australia), 🟡 MEDIUM (New Zealand)

## Overview

A reference OSCAL catalog encoding the **160 controls** of the CIS Microsoft 365 Foundations Benchmark v7.0.0 — the M365 securing/hardening baseline across Exchange Online, SharePoint Online, OneDrive for Business, Teams, Power BI (Fabric), **Microsoft Entra ID (identity)**, Intune and Microsoft Purview.

| Section | Title | Controls |
|---|---|---|
| 1 | Microsoft 365 admin center | 15 |
| 2 | Microsoft Defender | 21 |
| 3 | Microsoft Purview | 5 |
| 4 | Microsoft Intune admin center | 2 |
| 5 | Microsoft Entra admin center | 63 |
| 6 | Exchange admin center | 13 |
| 7 | SharePoint admin center | 12 |
| 8 | Microsoft Teams admin center | 17 |
| 9 | Microsoft Fabric | 12 |

**Profiles:** E3 Level 1 (100 controls), E3 Level 2 (37), E5 Level 1 (14), E5 Level 2 (9). **Assessment:** 143 automated / 17 manual.

Each control carries its CIS statement, a **rationale** and **impact** guidance part, a **remediation** guidance part, and an **assessment** part with the audit procedure — plus props for **profile** (E3/E5 Level 1/2), **edition**, **assessment-type** (automated/manual) and **prowler-checks** ids for automated ones.

## Source

- **Official URL:** https://www.cisecurity.org/benchmark/microsoft_365 (CIS WorkBench / SecureSuite — paid)
- **OSCAL URL:** `oscal/m365-hardening.catalog.oscal.json` (generated from `data/cloud-hardening/prowler-cis-m365-7.0/`, vendored + hashed)
- **Source data:** Prowler `cis_7.0_m365.json` (Apache-2.0) @ `prowler-cloud/prowler@5.54.0`
- **Last Verified:** 2026-12-11

## AU/NZ Applicability

- **AU:** M365 is the dominant AU Government and enterprise productivity/identity cloud; the CIS M365 benchmark covers Microsoft Entra ID (identity + MFA + Conditional Access) that PAIRS with — and in large part replaced the identity section of — the CIS Azure Foundation benchmark. A standard input to Essential Eight MFA and AU ISM-aligned M365 build guidance; complements the shipped Azure (`azure-hardening.catalog.oscal.json`) and AWS/GCP cloud catalogues for a complete cloud-hardening view.
- **NZ:** relevant to M365 workloads under NZISM-aligned cloud security guidance.

## Notes

**Regenerate:** `python scripts/generate-m365-hardening-catalog.py` (deterministic; `--check` is the CI freshness gate).

**Provenance / honesty:** The control TEXT is CIS benchmark content (CIS retains copyright). The machine-readable structure is vendored under Prowler's Apache-2.0 framework licence (the same redistribution basis as the AWS/GCP/Azure catalogs). This catalogue is an **unofficial, analyst-maintained** rendering for hardening planning and assessment scoping — it does not certify compliance, is not reviewed by CIS, and each remediation should be re-verified against the current benchmark edition before acting. It is the identity-and-productivity counterpart to the Azure catalogue: CIS moved Microsoft 365 identity hardening out of the Azure benchmark into the M365 benchmark from Azure v6.0.0, so these two catalogues together cover the Microsoft cloud estate.

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control counts are best-effort against the linked authoritative source — verify before relying on them.