# CIS Linux Workstation Hardening — (no distinct benchmark exists)

**[indexed, planned]** — **no distinct CIS Linux-workstation benchmark exists.** This card records that fact honestly and points you to the closest available catalogue.

**Version:** n/a — see Overview
**Authority:** Center for Internet Security (CIS)
**Type:** catalog
**OSCAL Status:** Not applicable — see Overview.
**AU/NZ Relevance:** 🟡 MEDIUM (Australia), 🟡 MEDIUM (New Zealand)

## Overview

**CIS publishes no separate "Linux workstation" / "Linux desktop" benchmark.** Its Linux benchmark families are server-oriented: the **Distribution-Independent Linux Benchmark** and the distro-specific Debian / RHEL / Ubuntu / SUSE editions. Only Windows has explicit desktop variants (Windows 10/11 Enterprise and Stand-alone).

For Linux workstations, the practical hardening baseline is the **distribution-independent Linux catalogue shipped here** (`Linux-Server-CIS-Hardening.md` / `oscal/linux-hardening.catalog.oscal.json`), which covers the host-level controls that apply regardless of server-vs-desktop role (filesystems, kernel, network, SSH, PAM, audit).

## Source

- **Official URL:** https://www.cisecurity.org/benchmark/linux (the Distribution-Independent Linux Benchmark; no separate workstation edition)
- **OSCAL URL:** `oscal/linux-hardening.catalog.oscal.json` (the shipped Linux catalogue — use this for Linux workstations too)
- **Last Verified:** 2026-12-11

## Notes

Treat the shipped **Linux hardening catalogue** as the baseline for Linux workstations; there is no distinct CIS benchmark to author a separate catalogue from, and fabricating one would over-claim. If a distro-pinned desktop edition matters for your estate, linux-bench also carries `cfg/Ubuntu_24.04`, `cfg/Red_hat_enterprise_linux_9`, etc., under the same vendored-source pattern.

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, or no distinct framework exists, that is stated plainly and no OSCAL form is fabricated-to-claim-official.