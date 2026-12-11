# CIS Microsoft Windows 11 Benchmark — Windows Workstation Hardening

**[indexed, planned]** — **structured OSCAL not yet vendorable.** This card tracks the Windows workstation hardening framework; no OSCAL catalogue is shipped for it yet (see Notes).

**Version:** CIS Microsoft Windows 11 Enterprise / Stand-alone Benchmark *(current CIS 2025-line editions)*
**Authority:** Center for Internet Security (CIS)
**Type:** catalog
**OSCAL Status:** Not yet OSCAL — see Notes.
**AU/NZ Relevance:** 🟡 MEDIUM (Australia), 🟡 MEDIUM (New Zealand)

## Overview

The CIS **Microsoft Windows 11 Benchmark** covers Windows 11 Enterprise and Stand-alone (desktop) editions — the workstation counterpart to the shipped `Windows-Server-CIS-Hardening` catalogue. Current CIS editions: **Windows 11 Enterprise v5.1.1**, **Windows 11 Stand-alone v5.0.1** (verified 2026-12-11).

A Windows workstation hardening catalogue would sit alongside the shipped Windows Server catalogue in the OSCAL reference set.

## Source

- **Official URL:** https://www.cisecurity.org/benchmark/microsoft_windows_desktop
- **OSCAL URL:** *none yet* — see Notes
- **Last Verified:** 2026-12-11

## Notes — why no OSCAL yet (honest)

1. **CIS machine-readable (XCCDF/OVAL) content is paid.** CIS ships the structured Windows 11 benchmark only within CIS SecureSuite / CIS-CAT (XCCDF/OVAL); it is **not freely or legally redistributable**. CIS-CAT Lite covers a limited Windows 10/11 set but is a proprietary tool with a non-redistribution EULA.
2. **No redistributable community encoding.** Unlike Windows Server 2022 (for which an MIT-licensed ansible-lockdown encoding exists), no current, legally-vendorable, machine-readable Windows 11 CIS encoding was found at verification time. Community PowerShell repos either lack a clear licence or are unsupported.
3. **When it becomes buildable:** if a redistributable structured Windows 11 CIS encoding appears (an ansible-lockdown/InSpec profile under MIT/Apache-2.0), this card will be upgraded to `[shipped]` with a generator + vendored OSCAL catalogue, same pattern as the Windows Server 2022 catalogue.

For now, treat the shipped **Windows Server 2022** catalogue as the reference for Windows hardening and rely on the official (paid) CIS Windows 11 benchmark for the workstation-specific set.

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official.