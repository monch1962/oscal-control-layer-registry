# Privacy Act 1988 — Schedule 1 Australian Privacy Principles

**[shipped]** — reference card + OSCAL catalog at `oscal/privacy-act.catalog.oscal.json`.
**Version:** Privacy Act 1988 (Cth), Schedule 1 APPs — consolidated compilation **C2026C00227**, Compilation No. 104, compilation date **4 June 2026** — OSCAL catalogue v1.0.0
**Published:** APPs commenced 12 Mar 2014; catalog rendered 11 Dec 2026
**Authority:** Office of the Australian Information Commissioner (OAIC) / Federal Register of Legislation
**Type:** catalog — official-text-based, analyst-curated (verbatim statutory text)
**OSCAL Status:** Analyst-maintained OSCAL rendering (not an OAIC/FRL publication). Statements are the **verbatim text of Schedule 1** — Australian legislation is not subject to copyright (s.182A Copyright Act 1968), so this catalog carries the exact statutory wording.
**AU/NZ Relevance:** 🟢 HIGH (Australia), ⚪ (New Zealand — n/a; NZ has its own Privacy Act 2020)

## Overview

A reference OSCAL catalog encoding the **13 Australian Privacy Principles** (Schedule 1 of the Privacy Act 1988) — the core framework for how Australian Government agencies and most private-sector organisations must handle personal information: collection, use, disclosure, storage/security, access and correction.

**65 controls across 13 APPs, grouped under the Schedule's 5 Parts:**

| Part | APPs | Controls |
|---|---|---|
| Part 1 — Consideration of personal information privacy | APP 1, 2 | 11 |
| Part 2 — Collection of personal information | APP 3, 4, 5 | 13 |
| Part 3 — Dealing with personal information | APP 6, 7, 8, 9 | 21 |
| Part 4 — Integrity of personal information | APP 10, 11 | 5 |
| Part 5 — Access to, and correction of, personal information | APP 12, 13 | 15 |

Each control is one statutory sub-clause (e.g. `app-11-1` = APP 11.1) with a **verbatim `statement` part**, a `statutory-citation` prop, and an `official-text` source label.

**Reform deltas flagged (version-strict):**
- **APP 1.7–1.9 (automated decision-making transparency)** — added by the *Privacy and Other Legislation Amendment Act 2024* (POLA Act, C2024A00128), commenced **10 December 2026** — appended here with a `commenced-by: POLA Act 2024` prop.
- **Tranche-2 reform** (Privacy Amendment (Personal Data Protection) Bill 2026) is **only an exposure draft** (consultation closed 18 Sep 2026; not introduced; no commencement dates). It is **NOT** reflected — including its proposed changes to APP 3 (fair-and-reasonable test), APP 11 (security & destruction), controllers/processors, and data-trader consent. The small-business (≤$3M) and employee-records exemptions remain in force.

## Source

- **Official URL:** https://www.legislation.gov.au/C2004A03712/latest
- **Authorised compilation:** https://www.legislation.gov.au/C2026C00227 (Compilation No. 104, compilation date 4 Jun 2026)
- **Guidance:** https://www.oaic.gov.au/privacy/australian-privacy-principles
- **OSCAL URL:** `oscal/privacy-act.catalog.oscal.json` (generated from `data/privacy-act/`, vendored statutory XHTML + ADM pin, both hashed)
- **Last Verified:** 2026-12-11

## AU/NZ Applicability

### Australia
- **Regulatory:** applies to Australian Government agencies and most private-sector organisations (APP entities), subject to exemptions (small-business operator ≤$3M turnover, employee records, some others)
- **Industry Relevance:** the baseline across all sectors; the 13 APPs govern every privacy program. Combined with the Notifiable Data Breaches scheme (Part IIIC) it is the practical data-protection law most AU enterprises must comply with
- **Compliance Context:** pairs with ISM/Essential Eight for technical controls, APRA CPS 234/230 for financial-sector resilience, and the Children's Online Privacy Code (registered 10 Dec 2026, in force 10 Dec 2027) for child-heavy online services

### New Zealand
- **Regulatory:** n/a (NZ Privacy Act 2020)
- **Reference value:** cross-mapping with NZ IPPs useful in trans-Tasman operations

## Cross-References

- Privacy Act 1988 (Cth) — Part IIIC Notifiable Data Breaches; ALRC/OAIC APP Guidelines; NZ Privacy Act 2020; APRA CPS 234/230 (AU financial sector); ISO/IEC 27701 (privacy management extension to 27001); ISM; Essential Eight

## Notes

**Provenance / honesty (important):** This is an **official-text-based, analyst-curated** OSCAL catalog. Unlike the APRA prudential-standard catalogs (plausible-paraphrase, because standards are Crown-copyright determinations), the APPs are **statutory text in an Act**, and Australian legislation is free of copyright (s.182A Copyright Act 1968) — so each control reproduces the **exact statutory wording** from the pinned FRL compilation C2026C00227 (Compilation No. 104, as in force 4 Jun 2026). APP 1.7–1.9 are appended from the POLA Act 2024 (commenced 10 Dec 2026). The catalog is **version-strict**: always consult the FRL "latest" compilation before relying on it, and re-verify on any new compilation or enactment (especially tranche 2). It is a planning/assessment aid, not legal advice.

Regenerate with `python scripts/generate-privacy-act-catalog.py` (deterministic; `--check` is the CI freshness gate).

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control counts are best-effort against the linked authoritative source — verify before relying on them.