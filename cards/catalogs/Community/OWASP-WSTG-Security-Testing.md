# OWASP Web Security Testing Guide (WSTG) — web-application security testing (OSCAL)

**[shipped]** — reference card + OSCAL catalogue of the WSTG's **test procedures** at `oscal/wstg.catalog.oscal.json`.
**Version:** OWASP WSTG **v5.0** (2025) — OSCAL catalogue v1.0.0
**Published:** WSTG ongoing; catalog rendered 12 Dec 2026
**Authority:** OWASP Foundation
**OSCAL Status:** Unofficial analyst-maintained rendering (official OSCAL not published by OWASP) — test names/objectives reproduced from WSTG under **CC BY-SA 4.0**
**AU/NZ Relevance:** 🟢 HIGH (Australia), 🟢 HIGH (New Zealand)
**Related shipped catalogs:** ISM (`ism.catalog.oscal.json`), PCI DSS 4.0.1, E4EIT — the compliance spine whose pentest requirements this testing catalogue operationalises.

## Overview

A **web-application security TESTING** category — not a compliance-control set. It encodes the 134 test procedures in the OWASP Web Security Testing Guide: each is a single, repeatable check a security tester performs (`WSTG-<CAT>-NN` id), with the WSTG's stated objective. It is the machine-readable, cross-walkable "what a web-app test must verify" layer that sits alongside the registry's compliance spine.

| Entry | Meaning |
|---|---|
| 134 test procedures | WSTG v5.0 tests, one OSCAL control each (`wstg-info-01`, `wstg-inpv-04`, …) |
| 13 categories | Information Gathering, Configuration & Deployment, Identity, Authentication, Authorization, Session Mgmt, Injection, Error Handling, Weak Crypto, Business Logic, Client-side, API, WebAssembly |
| 371 objectives | the WSTG's stated check objectives, as control parts |
| 41 CRE-linked | test procedures carrying a Common Requirements Enumeration (`cre-id`) cross-reference prop |

Because the WSTG is **CC BY-SA 4.0** (share-alike), this catalogue ships under **CC BY-SA 4.0** — it is a derivative rendering, **not** CC0 like the registry's own-authored content. Test names and objectives are reproduced verbatim with attribution to OWASP WSTG v5.0; it is not a substitute for the guide (see wstg.owasp.org).

## Source

- **Official URL:** https://wstg.owasp.org/
- **OSCAL URL:** `oscal/wstg.catalog.oscal.json` (generated from `data/wstg/checklist.json`, checksum-pinned, WSTG v5.0)
- **Machine source:** https://github.com/OWASP/wstg/blob/master/checklists/checklist.json (checksum-pinned, WSTG v5.0, CC BY-SA 4.0)
- **Last Verified:** 2026-12-12

## AU/NZ Applicability

- **AU:** directly operationalises ISM penetration-testing requirements and Essential Eight vulnerability-assessment; complements the APRA CPS 234/230 testing expectations. A web-app penetration test scoped to the WSTG procedures is a common engagement deliverable for AU/Gov and financial-sector clients.
- **NZ:** relevant to NZISM and NZ banking-regulator testing expectations.

## Notes — testing vs compliance (honest)

This is the **testing layer**, deliberately separate from the compliance layer: it encodes *what to actually do* (the 134 WSTG test procedures), whereas the ISM/PCI/E4EIT catalogues encode *that you must test*. Do not read a WSTG test as a compliance obligation or a pentest as "satisfying" a control solely by having run the procedure — the two sides must be cross-referenced (e.g. a WSTG test evidences the *implementation* of an ISM/PCI 11.x requirement). The catalogue is unofficial/analyst-maintained; the WSTG itself is the authoritative reference.

**Regenerate:** `python scripts/generate-wstg-catalog.py` (deterministic; `--check` is the CI freshness gate).

---

**Last Verified:** 2026-12-12
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control counts are best-effort against the linked authoritative source — verify before relying on them.