# CIS Microsoft Windows Server 2022 Benchmark — Windows Server Hardening Controls

**[shipped]** — reference card + vendored OSCAL catalog at `oscal/windows-server-hardening.catalog.oscal.json`.
**Version:** CIS Microsoft Windows Server 2022 Benchmark (OSCAL catalog v1.0.0)
**Published:** 2025-line CIS edition (rendered 11 Dec 2026); vendor encoding ~Nov 2026
**Authority:** Center for Internet Security (CIS)
**Type:** catalog
**OSCAL Status:** Vendor/community OSCAL rendering — derived, unofficial rendering of the CIS benchmark (CIS has not published OSCAL; see Notes).
**AU/NZ Relevance:** 🟡 MEDIUM (Australia), 🟡 MEDIUM (New Zealand)

## Overview

A reference OSCAL catalog encoding the **CIS Microsoft Windows Server 2022 Benchmark** as a machine-readable control catalogue for Windows Server **domain controllers and member servers**, suitable for hardening planning, gap analysis and assessment scoping. It is generated deterministically from the `ansible-lockdown/Windows-2022-CIS` Ansible collection (MIT) vendored under `data/windows-server-hardening/cis-2022/`.

**444 controls across 7 major sections.**

| Section | Title | Controls |
|---|---|---|
| 1 | Account Policies | 11 |
| 2 | Local Policies (User Rights 2.2; Security Options 2.3) | 122 |
| 5 | System Services | 2 |
| 9 | Windows Defender Firewall with Advanced Security | 23 |
| 17 | Advanced Audit Policy Configuration | 34 |
| 18 | Administrative Templates (Machine) | 240 |
| 19 | Administrative Templates (User) | 12 |

Each control carries a `statement` part, plus props for **level** (L1/L2), **assessment-type** (automated/manual) and **NIST cross-references** (e.g. `NIST800-53R5_AC-6`, `NIST800-171_3.1.5`) where the source encodes them. 442 of 444 are automatable checks.

## Source

- **Official URL:** https://www.cisecurity.org/benchmark/microsoft_windows_server
- **OSCAL URL:** `oscal/windows-server-hardening.catalog.oscal.json` (vendored, generated)
- **Source data:** `data/windows-server-hardening/cis-2022/` — `ansible-lockdown/Windows-2022-CIS` (https://github.com/ansible-lockdown/Windows-2022-CIS), MIT
- **Last Verified:** 2026-12-11

## AU/NZ Applicability

### Australia
- **Regulatory:** not an AU regulation; aligns with ISM hardening guidance for Windows servers (including Essential Eight application control)
- **Industry Relevance:** AU government, fintech, energy-sector IT; Windows Server is the dominant AD/DC platform
- **Compliance Context:** a common Windows-server hardening baseline paired with the ISM; useful input to Essential Eight / CIRMP / AESCSF mapping

### New Zealand
- **Regulatory:** reference
- **Industry Relevance:** NZ organisations operating Windows Server
- **Compliance Context:** optional hardening baseline per NZISM host guidance.

## Cross-References

- CIS Microsoft Windows Server 2022 Benchmark, NIST SP 800-53 (AC/CM/SC/IA), NIST 800-171 (CUI), ISM Windows host hardening, Essential Eight (passphrase/credential-store), E4EIT (identity — the source itself tags domain-controller vs member-server variants)

## Notes

**Licence / provenance honesty (important):** CIS retains copyright over the benchmark control text. This catalog is an **unofficial, analyst-maintained rendering** for hardening planning and assessment scoping — CIS has not reviewed it and it does not certify compliance. The control text mirrors the benchmark; the encoding follows `ansible-lockdown/Windows-2022-CIS` (MIT) and **may trail a newer CIS edition** — verify each control and remedy against the current benchmark before acting. The catalog's metadata `provenance` prop states the same use-gate.

**Why OSCAL here:** the CIS Windows benchmark's machine-readable (XCCDF/OVAL) content is licensed behind paid CIS SecureSuite / CIS-CAT; this catalogue is built from a redistributable **MIT-licensed community encoding** instead, so it can be vendored legally. Prefer the official CIS PDF when you hold a CIS subscription.

Regenerate with `python scripts/generate-windows-server-hardening-catalog.py` (deterministic; `--check` is a CI freshness gate).

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control-count figures here are best-effort from the linked official source — verify them against the publication before relying on them.