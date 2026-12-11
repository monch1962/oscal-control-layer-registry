# CIS Distribution-Independent Linux Benchmark 2.0.0 — Linux Server Hardening Controls

**[shipped]** — reference card + vendored OSCAL catalog at `oscal/linux-hardening.catalog.oscal.json`.
**Version:** CIS Distribution-Independent Linux Benchmark 2.0.0 (OSCAL catalog v1.0.0)
**Published:** Sep 2025 (CIS v2.0.0); rendered 11 Dec 2026
**Authority:** Center for Internet Security (CIS)
**Type:** catalog
**OSCAL Status:** Vendor/community OSCAL rendering — derived, unofficial rendering of the CIS benchmark (CIS has not published OSCAL; see Notes).
**AU/NZ Relevance:** 🟡 MEDIUM (Australia), 🟡 MEDIUM (New Zealand)

## Overview

A reference OSCAL catalog encoding the full **CIS Distribution-Independent Linux Benchmark 2.0.0** as a machine-readable control catalogue — the baseline for hardening Linux **servers** (and, where the desktop edition is not separately licensed, Linux workstations running the same distributions). Suitable for hardening planning, gap analysis and assessment scoping. It is generated deterministically from linux-bench's `cfg/2.0.0/definitions.yaml` (Aqua Security, Apache-2.0) vendored under `data/linux-hardening/cis-2.0/`.

**353 controls across 6 major sections / 130 OSCAL groups.**

| Section | Title | Controls |
|---|---|---|
| 1 | Initial Setup | 80 |
| 2 | Services | 52 |
| 3 | Network Configuration | 75 |
| 4 | Logging and Auditing | 48 |
| 5 | Access, Authentication and Authorization | 58 |
| 6 | System Maintenance | 40 |

Each control carries its CIS statement and, where the benchmark supplies it, a **guidance** part with the remediation, plus a `scored` prop (320 of 353 are scored). Note this is the **distribution-independent** benchmark — it does not carry distro-specific sections (SELinux vs AppArmor appear as sub-groups; also separate linux-bench `cfg/` configs exist for Ubuntu 24.04, RHEL 9, Amazon Linux 2023, etc. should you need a distro-pinned edition).

## Source

- **Official URL:** https://www.cisecurity.org/benchmark/linux
- **OSCAL URL:** `oscal/linux-hardening.catalog.oscal.json` (vendored, generated)
- **Source data:** `data/linux-hardening/cis-2.0/` — linux-bench `cfg/2.0.0` (https://github.com/aquasecurity/linux-bench/tree/main/cfg/2.0.0), Apache-2.0
- **Last Verified:** 2026-12-11

## AU/NZ Applicability

### Australia
- **Regulatory:** not an AU regulation; aligns with ISM hardening guidance for Linux servers
- **Industry Relevance:** most server estates (§ 4.1/4.2 in energy-sector OT/IT), AU government, fintech
- **Compliance Context:** a common server-hardening baseline paired with the ISM; useful input to Essential Eight / CIRMP mapping for Linux hosts

### New Zealand
- **Regulatory:** reference
- **Industry Relevance:** NZ organisations operating Linux servers
- **Compliance Context:** optional hardening baseline per NZISM host guidance.

## Cross-References

- CIS Distribution-Independent Linux Benchmark 2.0.0, NIST SP 800-53 (AC/CM/SC/IA), ISM host hardening, Essential Eight (patch/application control), E4EIT (identity, privileged environments)

## Notes

**Licence / provenance honesty (important):** CIS retains copyright over the benchmark control text. This catalog is an **unofficial, analyst-maintained rendering** for hardening planning and assessment scoping — CIS has not reviewed it and it does not certify compliance. The control text mirrors the benchmark; the audit/remediation labelling follows linux-bench (Apache-2.0). Verify each remediation against the current benchmark edition before acting. The catalog's metadata `provenance` prop states the same use-gate, so it survives into any consumer.

**"Linux workstation" caveat:** CIS publishes no distinct Linux *desktop/workstation* benchmark — the Distribution-Independent Linux benchmark (and the distro-specific Ubuntu/RHEL editions) is the closest, and it is server-oriented. If you need a Linux-workstation-specific hardening catalogue, treat this catalogue as the baseline for both and see the `Linux-Workstation-CIS-Hardening` planned card.

Regenerate with `python scripts/generate-linux-hardening-catalog.py` (deterministic; `--check` is a CI freshness gate). The available CIS benchmark PDFs require a CIS account (access.cis.org); the vendored YAML is the machine-readable encoding used here.

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control-count figures here are best-effort from the linked official source — verify them against the publication before relying on them.