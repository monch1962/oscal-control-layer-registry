# Microsoft Azure — CIS Azure Foundations Benchmark (OSCAL)

**[shipped]** — reference card + OSCAL catalog at `oscal/azure-hardening.catalog.oscal.json`.
**Version:** CIS Microsoft Azure Foundations Benchmark **v6.0.0** — OSCAL catalogue v1.0.0
**Published:** benchmark released 2025; catalog rendered 11 Dec 2026
**Authority:** Center for Internet Security (CIS)
**Type:** catalog — unofficial, analyst-maintained rendering (machine-vendored source, Prowler Apache-2.0)
**OSCAL Status:** [Analyst-maintained OSCAL rendering (official OSCAL status — see Notes)]
**AU/NZ Relevance:** 🟢 HIGH (Australia), 🟡 MEDIUM (NZ)

## Overview

A reference OSCAL catalog encoding the **127 controls** of the CIS Microsoft Azure Foundations Benchmark v6.0.0 — the Azure hardening baseline (provides guidance for IAM, compute, networking, storage, identity, monitoring, and security). Level 1 = baseline (74 controls), Level 2 = defense-in-depth (53).

| Section | Title | Controls |
|---|---|---|
| 2 | Analytics Services | 12 |
| 3 | Compute Services | 1+ |
| 5 | Identity Services | 11 |
| 6 | Management and Governance Services | 25 |
| 7 | Networking Services | 16 |
| 8 | Security Services | 36 |
| 9 | Storage Services | 21 |

> **Section numbering note:** v6.0.0 has **no Section 1** (Identity/Microsoft Entra ID) — per CIS's v6.0 changelog those recommendations moved to the **CIS Microsoft 365 Foundations Benchmark**. Sections run 2, 3, 5, 6, 7, 8, 9.

**Assessment:** 89 automated / 38 manual.

## Source

- **Official URL:** https://www.cisecurity.org/benchmark/azure (CIS WorkBench / SecureSuite — paid)
- **OSCAL URL:** https://github.com/prowler-cloud/prowler/blob/5.54.0/prowler/compliance/azure/cis_6.0_azure.json (source data); generated catalog at `oscal/azure-hardening.catalog.oscal.json` (vendored + hashed)
- **Source data:** Prowler `cis_6.0_azure.json` (Apache-2.0) @ `prowler-cloud/prowler@5.54.0`
- **Last Verified:** 2026-12-11

## AU/NZ Applicability

- **AU:** Azure CIS Foundations baseline is a standard input to AU ISM-aligned Azure build guidance; cover platform config (RBAC, Defender, diagnostic settings, storage protection) that complements Essential Eight. Pairs with Microsoft's own security-baseline mitigations.
- **NZ:** relevant to Azure workloads under NZISM-aligned cloud security guidance.

## Notes

**Regenerate:** `python scripts/generate-cloud-hardening-gcp-azure-catalogs.py azure` (deterministic; `--check` is the CI freshness gate).

**Provenance / honesty:** The control TEXT is CIS benchmark content (CIS retains copyright). The machine-readable structure is vendored under Prowler's Apache-2.0 framework licence (the same redistribution basis as the AWS catalog). This catalogue is an **unofficial, analyst-maintained** rendering for hardening planning and assessment scoping — it does not certify compliance, is not reviewed by CIS, and each remediation should be re-verified against the current benchmark edition before acting. It completes the multi-cloud hardening view alongside AWS (`cloud-hardening.catalog.oscal.json`) and GCP (`gcp-hardening.catalog.oscal.json`).

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control counts are best-effort against the linked authoritative source — verify before relying on them.