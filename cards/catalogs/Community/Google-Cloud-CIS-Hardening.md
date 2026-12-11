# Google Cloud Platform — CIS GCP Foundations Benchmark (OSCAL)

**[shipped]** — reference card + OSCAL catalog at `oscal/gcp-hardening.catalog.oscal.json`.
**Version:** CIS Google Cloud Platform Foundations Benchmark **v5.0.1** — OSCAL catalogue v1.0.0
**Published:** benchmark released 2025; catalog rendered 11 Dec 2026
**Authority:** Center for Internet Security (CIS)
**Type:** catalog — unofficial, analyst-maintained rendering (machine-vendored source, Prowler Apache-2.0)
**OSCAL Status:** [Analyst-maintained OSCAL rendering (official OSCAL status — see Notes)]
**AU/NZ Relevance:** 🟢 HIGH (Australia), 🟡 MEDIUM (NZ)

## Overview

A reference OSCAL catalog encoding the **93 controls** of the CIS Google Cloud Platform Foundations Benchmark v5.0.1 — the GCP hardening baseline (IAM, logging/monitoring, networking, VM, storage, Cloud SQL, BigQuery, Dataproc). Level 1 = baseline (54 controls), Level 2 = defense-in-depth (39).

| Section | Title | Controls |
|---|---|---|
| 1 | Identity and Access Management | 22 |
| 2 | Logging and Monitoring | 21 |
| 3 | Networking | 12 |
| 4 | Virtual Machines | 11 |
| 5 | Storage | 6 |
| 6 | Cloud SQL Database Services | 8 |
| 7 | BigQuery | 8 |
| 8 | Dataproc | 5 |

**Assessment:** 71 automated / 22 manual.

## Source

- **Official URL:** https://www.cisecurity.org/benchmark/google_cloud_computing_platform (CIS WorkBench / SecureSuite — paid)
- **OSCAL URL:** https://github.com/prowler-cloud/prowler/blob/5.54.0/prowler/compliance/gcp/cis_5.0_gcp.json (source data); generated catalog at `oscal/gcp-hardening.catalog.oscal.json` (vendored + hashed)
- **Source data:** Prowler `cis_5.0_gcp.json` (Apache-2.0) @ `prowler-cloud/prowler@5.54.0`
- **Last Verified:** 2026-12-11

## AU/NZ Applicability

- **AU:** GCP CIS Foundations baseline maps onto the PSPF/ISM and NeCTAR/ARC-funded research-transit controls; a standard input to AU ISM-aligned cloud build guidance. Complements the Essential Eight by covering platform config (not just endpoint/identity).
- **NZ:** relevant to GCP workloads under NZISM-aligned cloud security guidance.

## Notes

**Regenerate:** `python scripts/generate-cloud-hardening-gcp-azure-catalogs.py gcp` (deterministic; `--check` is the CI freshness gate).

**Provenance / honesty:** The control TEXT is CIS benchmark content (CIS retains copyright). The machine-readable structure is vendored under Prowler's Apache-2.0 framework licence (the same redistribution basis as the AWS catalog). This catalogue is an **unofficial, analyst-maintained** rendering for hardening planning and assessment scoping — it does not certify compliance, is not reviewed by CIS, and each remediation should be re-verified against the current benchmark edition before acting. It is the GCP counterpart that completes the multi-cloud hardening view alongside the AWS (`cloud-hardening.catalog.oscal.json`) and Azure (`azure-hardening.catalog.oscal.json`) catalogues.

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control counts are best-effort against the linked authoritative source — verify before relying on them.