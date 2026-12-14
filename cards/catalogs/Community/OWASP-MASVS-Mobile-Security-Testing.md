# OWASP MASVS / MASTG / MASWE — mobile application security testing (OSCAL)

**[shipped]** — reference card + OSCAL catalogue of the OWASP **MASVS verification controls** (with MASTG test + MASWE weakness links) at `oscal/masvs.catalog.oscal.json`.
**Version:** MASVS **v2.1.0** / MASWE **v1.0.0** / MASTG **v2** — OSCAL catalogue v1.0.0
**Published:** MASVS ongoing; catalog rendered 12 Dec 2026
**Authority:** OWASP Foundation
**OSCAL Status:** Unofficial analyst-maintained rendering (official OSCAL not published by OWASP) — MASVS control text reproduced from OWASP under **CC BY-SA 4.0**
**AU/NZ Relevance:** 🟢 HIGH (Australia), 🟢 HIGH (New Zealand)
**Related shipped catalogs:** OWASP WSTG security-testing catalogue (`wstg.catalog.oscal.json`) — its web-app sibling; ISM / PCI DSS / E4EIT compliance spine.

## Overview

A **mobile application security VERIFICATION** catalogue — the non-web sibling of the shipped OWASP WSTG testing catalogue. It encodes the **24 MASVS v2.1.0 controls** across the **8 MASVS groups** (Storage, Cryptography, Authentication & Authorization, Network Communication, Platform Interaction, Code Quality, Resilience, Privacy), each control carrying its stated requirement text and machine links to the **MASWE weaknesses** (v1.0.0) and the **MASTG v2 test procedures** that verify it — the complete OWASP MAS chain (MASVS controls → MASWE weaknesses → MASTG tests) in one OSCAL document.

| Entry | Meaning |
|---|---|
| 24 controls | MASVS v2.1.0 verification controls, one OSCAL control each (`masvs-storage-1`, `masvs-auth-2`, …) |
| 8 groups | the MASVS control groups (incl. **MASVS-PRIVACY**, new in v2.1.0) |
| 346 test links | MASTG v2 `mastg-test` props (all 202 distinct v2 tests reachable via the weakness chain) |
| 118 weakness links | MASWE `maswe` props + CWE / platform / profile props per control |

Because MASVS/MASTG/MASWE are **CC BY-SA 4.0** (share-alike), this catalogue ships under **CC BY-SA 4.0** — the second non-CC0 catalogue in the registry (alongside `wstg.catalog.oscal.json`), explicitly labelled. Control requirement text is reproduced from the official OWASP releases with attribution; it is not a substitute for the OWASP publications (mas.owasp.org).

## Source

- **Official URL:** https://mas.owasp.org/MASVS (MASVS) · https://mas.owasp.org/MASTG (MASTG) · https://mas.owasp.org/MASWE (MASWE)
- **OSCAL URL:** `oscal/masvs.catalog.oscal.json` (generated from `data/masvs/`, checksum-pinned)
- **Machine sources:** OWASP_MASVS.cdx.json (v2.1.0 release asset) · OWASP_MASWE.yaml (v1.0.0 release asset) · MASTG v2 `tests-beta/` front-matter
- **Last Verified:** 2026-12-12

## AU/NZ Applicability

- **AU:** mobile apps are central to Australian banking, government-service and identity offerings; the MASVS controls map to ISM mobile-security requirements and APRA CPS 234/230 expectations, and to the Privacy Act APPs (the shipped privacy-act catalogue) via the MASVS-PRIVACY group. The catalogue gives a machine-checkable "what a mobile-app test must verify" layer for mobile pen-test engagements.
- **NZ:** relevant to NZISM and NZ banking-regulator testing expectations.

## Notes — verification vs compliance (honest)

This is the **testing/verification layer**, deliberately separate from the compliance layer: MASVS controls encode *what a mobile app must verify*, and the linked MASTG tests *how to test it* — while ISM/PCI/E4EIT encode *that you must test*. Do not read a MASVS control as a compliance obligation or a passed MASTG test as "satisfying" an ISM/PCI requirement solely on its own; cross-reference the two layers (a MASVS/MASWE check evidences the *implementation* of the corresponding ISM/PCI requirement). The catalogue is unofficial/analyst-maintained; the OWASP publications are authoritative.

**Regenerate:** `python scripts/generate-masvs-catalog.py` (deterministic; `--check` is the CI freshness gate). Source re-vendoring: `python data/masvs/fetch_mastg_frontmatter.py` (network; MASTG tests-beta front-matter only).

---

**Last Verified:** 2026-12-12
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control counts are best-effort against the linked authoritative source — verify before relying on them.