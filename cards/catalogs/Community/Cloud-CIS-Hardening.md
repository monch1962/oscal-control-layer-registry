# CIS Amazon Web Services Foundations Benchmark v7.1.0 — Cloud Hardening Controls

**[shipped]** — reference card + vendored OSCAL catalog at `oscal/aws-hardening.catalog.oscal.json`.
**Version:** CIS Amazon Web Services Foundations Benchmark v7.1.0 (OSCAL catalog v1.0.0)
**Published:** Oct 2025-line CIS edition (rendered 11 Dec 2026); Prowler framework file @ v5.54.0
**Authority:** Center for Internet Security (CIS)
**Type:** catalog
**OSCAL Status:** Vendor/community OSCAL rendering — derived, unofficial rendering of the CIS benchmark (CIS has not published OSCAL; see Notes).
**AU/NZ Relevance:** 🟢 HIGH (Australia), 🟢 HIGH (New Zealand)

## Overview

A reference OSCAL catalog encoding the **CIS Amazon Web Services Foundations Benchmark v7.1.0** as a machine-readable control catalogue for AWS multi-account (AWS Organizations) estates — the cloud counterpart to the shipped Linux/Windows/Kubernetes hardening catalogues. Suitable for hardening planning, gap analysis, CIS-benchmark assessment scoping and cloud-posture remediation tracking. Generated deterministically from Prowler's `cis_7.0_aws.json` framework file (Apache-2.0) vendored under `data/cloud-hardening/prowler-cis-7.0/`.

**94 controls across 6 major sections:**

| Section | Title | Controls |
|---|---|---|
| 2 | Identity and Access Management | 26 |
| 3 | Storage (S3, RDS, EFS) | 11 |
| 4 | Logging | 10 |
| 5 | Monitoring | 16 |
| 6 | Networking (incl. EC2/VPC) | 9 |
| 7 | Machine Learning | 22 |

Each control carries its CIS statement (a `statement` part), a **rationale** guidance part, a **remediation** guidance part, and an **assessment** part with the audit procedure where Prowler/CIS encode them — plus props for **level** (L1/L2: 49 L1 / 45 L2) and **assessment-type** (automated/manual: 44 automated / 50 manual, matching CIS). A `prowler-checks` prop records the implementing Prowler check ids for automated ones.

## Source

- **Official URL:** https://www.cisecurity.org/benchmark/amazon_web_services
- **OSCAL URL:** `oscal/aws-hardening.catalog.oscal.json` (vendored, generated)
- **Source data:** `data/cloud-hardening/prowler-cis-7.0/` — Prowler `cis_7.0_aws.json` (https://github.com/prowler-cloud/prowler/tree/main/prowler/compliance/aws), Apache-2.0
- **Last Verified:** 2026-12-11

## AU/NZ Applicability

### Australia
- **Regulatory:** not an AU regulation; aligns with ISM / Essential Eight cloud hardening guidance
- **ISM Crosswalk:** shipped — `data/aws_ism_crosswalk.py` maps all 94 controls onto 52 real ISM controls (machine-verified by `verify-crosswalks.py`); contributes-to ISM, never satisfies
- **Industry Relevance:** AWS estates across AU government (ISM-hosted-cloud), banking (APRA CPS 234), energy (SOCI/CIRMP + AESCSF), health and retail; the dominant AU public cloud
- **Compliance Context:** a common cloud-hardening baseline paired with the ISM; useful input to Essential Eight, CIRMP/AESCSF and CSPF mapping for AWS workloads

### New Zealand
- **Regulatory:** reference
- **Industry Relevance:** NZ organisations operating AWS (incl. government and Pacific SaaS)
- **Compliance Context:** optional hardening baseline per NZISM cloud guidance.

## Cross-References

- CIS Amazon Web Services Foundations Benchmark v7.1.0, NIST SP 800-53 (AC/CM/SC/IA families), NIST 800-171, ISM cloud hosting, Essential Eight (cloud), SP 800-218 (SSDF), E4EIT, AESCSF

## Notes

**Licence / provenance honesty (important):** CIS retains copyright over the benchmark control text. This catalog is an **unofficial, analyst-maintained rendering** for hardening planning and assessment scoping — CIS has not reviewed it and it does not certify compliance. Prowler's Apache-2.0 licence covers the machine-readable framework file (the structure, sectioning and check ids) used to build this catalog; the benchmark prose itself remains CIS-copyright. Cloud benchmarks move quickly — CIS publishes new major editions ~yearly, so verify each control and the current edition (AWS Foundations v7.x) before acting. The catalog's metadata `provenance` prop states the same use-gate and separates source-release from render date, so it survives into any consumer.

Regenerate with `python scripts/generate-cloud-hardening-catalog.py` (deterministic; `--check` is a CI freshness gate; output `oscal/aws-hardening.catalog.oscal.json`). The official CIS benchmark PDF requires a CIS account (access.cis.org); CIS machine-readable XCCDF is SecureSuite-only, so this catalogue is built from the redistributable Apache-2.0 Prowler encoding instead.

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control-count figures here are best-effort from the linked official source — verify them against the publication before relying on them.