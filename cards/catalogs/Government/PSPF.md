# Australian Government Protective Security Policy Framework (PSPF)

**[shipped]** — reference card + analyst-maintained OSCAL catalog at `oscal/pspf.catalog.oscal.json`.
**Version:** PSPF Release 2026 (issued 1 July 2026) — OSCAL catalogue v1.0.0
**Published:** 1 July 2026 (annual release); rendered 11 Dec 2026
**Authority:** Australian Government — Department of Home Affairs
**Type:** catalog (policy framework — Crown-copyright, analyst-maintained paraphrase)
**OSCAL Status:** Analyst-maintained OSCAL rendering (unofficial — see Notes)
**AU/NZ Relevance:** 🟢 HIGH (Australia), 🟡 MEDIUM (New Zealand)

## Overview

A reference OSCAL catalog encoding the **220 in-force mandatory requirements** of the **Protective Security Policy Framework (PSPF) Release 2026** — the Australian Government's minimum protective security standards across **six security domains**, structured by Home Affairs as a tiered set of requirements (numbers 1–223, in four-digit `NNNN` form, `001`…`223`).

| Domain | Controls | Sections |
|---|---|---|
| Governance | 36 | 4 |
| Risk | 23 | 4 |
| Information | 26 | 4 |
| Technology | 39 | 3 |
| Personnel | 74 | 6 |
| Physical | 22 | 3 |
| **Total** | **220** | **24** |

Sections are the PSPF's own numbered subject areas (01 Whole-of-Government Protective Security Roles through 25 Physical Security Measures and Controls); there is **no section 20** in Personnel. Each control carries the requirement number, domain, section, applicability (All entities / DOS / TAE / SSPE / AVA / SOGS), start date, and the mandatory/scored reporting properties where the List of Requirements encodes them. Retired requirements 91 and 92 and the un-rendered numbering gap 113 are excluded. Requirements introduced by Release 2026 (211–223, incl. post-quantum cryptography, Technology Asset Stocktake, Systems of Government Significance) are present.

## Source

- **Official URL:** https://www.protectivesecurity.gov.au/pspf-annual-release (PSPF Release 2026)
- **OSCAL URL:** `oscal/pspf.catalog.oscal.json` (analyst-paraphrase catalogue, generated from pinned PDF + List of Requirements)
- **Source data:** `data/pspf/` — pinned PSPF Release 2026 policy PDF + "List of Requirements" spreadsheet + `source.json` (analyst paraphrase), SOURCES.sha256
- **Last Verified:** 2026-12-11

## AU/NZ Applicability

- **Regulatory:** mandatory for non-corporate Commonwealth entities (per the PGPA Act / Directive on the Security of Government Business) and applies to service providers per relevant deeds/agreements. This catalogue models the framework for GRC/assurance tooling and security-planning scoping.
- **Industry Relevance:** the governance and risk-management spine under which cloud/tech/security controls (incl. the shipped CIRMP/SOCI/AESCSF and ISM-aligned catalogues) operate for Australian Government workloads.
- **NZ:** aligned to (not interchangeable with) NZISM-aligned protective security guidance; reference value for Five Eyes / whole-of-government interoperability.
- **Related shipped catalogues:** CIRMP (SOCI Act 2018), AESCSF, APRA CPS 234/230, Privacy Act APPs — together these cover the Statutory/regulator-catalogued AU government spine; this PSPF catalogue is the policy-layer neighbour to the Privacy Act and CIRMP.

## Notes — why analyst-maintained / unofficial (honest)

The PSPF is **Australian Government policy, not statutory text**, so the verbatim/`official-text` treatment that applies to enacted legislation (s.182A Copyright Act 1968 — e.g. the Privacy Act APPs catalogue) does **not** apply here. The framework text is **Crown-copyright**, published by Home Affairs as PDFs, and there is **no redistributable machine-readable encoding** (its XCCDF/structured form is not publicly reusable in the way the vendored CIS Prowler encodings are). Accordingly this catalogue is an **analyst-authored paraphrase**: each control's `statement` restates the numbered requirement's intent in plain language, grounded in the pinned PSPF Release 2026 PDF and its List of Requirements, and is **not** a reproduction of the policy text. It does **not** certify compliance, is **not** legal advice, and has **not** been reviewed or endorsed by the Department of Home Affairs. For the authoritative obligation, read the pinned Release 2026 policy (the card's Source data and the catalogue's back-matter link to it). `verified-at`/render-day is kept separate from `published` (Release 2026 issue date) via two-clock provenance.

**Regenerate:** `python scripts/generate-pspf-catalog.py` (deterministic; `--check` is the CI freshness gate).

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control counts are best-effort against the linked authoritative source — verify before relying on them.