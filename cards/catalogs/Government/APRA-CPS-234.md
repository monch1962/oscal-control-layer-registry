# APRA Prudential Standard CPS 234 Information Security

**[shipped]** — reference card + OSCAL catalog at `oscal/cps-234.catalog.oscal.json`.
**Version:** CPS 234 Information Security, determination No. 1 of 2018 (F2018L01745) — OSCAL catalogue v1.0.0
**Published:** commenced 1 Jul 2019 (registered 12 Dec 2018); rendered 11 Dec 2026
**Authority:** Australian Prudential Regulation Authority (APRA)
**Type:** catalog — analyst-maintained, unofficial
**OSCAL Status:** Analyst-maintained OSCAL rendering (APRA does not publish OSCAL); paraphrased, unofficial — see Notes.
**AU/NZ Relevance:** 🟢 HIGH (Australia), ⚪ (New Zealand — n/a, APRA does not regulate NZ entities)

## Overview

A reference OSCAL catalog encoding **APRA Prudential Standard CPS 234 Information Security** — the prudential standard requiring Australian banks, insurers, private-health insurers and superannuation funds to maintain information security capability proportionate to the threats they face, implement and test controls, and notify APRA of material incidents.

**24 controls across 9 sections** (the standard's substantive paragraphs 13–36):

| Section | Paragraphs | Controls |
|---|---|---|
| Roles and responsibilities | 13–14 | 2 |
| Information security capability | 15–17 | 3 |
| Policy framework | 18–19 | 2 |
| Information asset identification and classification | 20 | 1 |
| Implementation of controls | 21–22 | 2 |
| Incident management | 23–26 | 4 |
| Testing control effectiveness | 27–31 | 5 |
| Internal audit | 32–34 | 3 |
| APRA notification | 35–36 | 2 |

Each control carries a `statement` part (an analyst **paraphrase** of the paragraph's requirement — not the regulator's text), a `guidance` part where the standard's footnotes/context apply, and `citation` / `obligation-paragraph` props linking to the exact paragraph of the authoritative standard.

## Source

- **Official URL:** https://www.apra.gov.au/standards/cps-234
- **Legislation:** https://www.legislation.gov.au/F2018L01745 (determination No. 1 of 2018)
- **OSCAL URL:** `oscal/cps-234.catalog.oscal.json` (generated from `data/apra-hardening/cps-234/`)
- **Last Verified:** 2026-12-11

## AU/NZ Applicability

### Australia
- **Regulatory:** mandatory for all APRA-regulated entities — ADIs (banks), general insurers, life companies, private health insurers, and RSE licensees (superannuation)
- **Industry Relevance:** the primary information-security prudential standard for AU financial services; a board-level accountability framework (Board ultimately responsible)
- **Compliance Context:** sits alongside CPS 230 (operational risk/resilience) and the CPS 220/SPS 220 risk-management framework; pairs with ISM/Essential Eight for technical control mapping. APRA maintains a heightened supervisory focus on CPS 234 cyber resilience — a common audit and remediation target.

### New Zealand
- **Regulatory:** n/a (APRA supervises only Australian entities)
- **Reference value:** NZ banks/super subject to RBNZ equivalents may find cross-mapping useful.

## Cross-References

- APRA CPS 234 (Information Security), CPS 230 (Operational Risk), CPS 220 (Risk Management); NIST SP 800-53; ISO/IEC 27001:2022; ISM; Essential Eight; CIRMP (energy critical-infrastructure parallels)

## Notes

**Provenance / honesty (important):** APRA does not publish machine-readable OSCAL, and Prudential Standards are Crown-copyright regulatory text. Unlike the CIS hardening catalogs (which vendor a redistributable Apache/MIT encoding), this catalog is an **analyst-maintained, unofficial** rendition whose statements *paraphrase* each paragraph's intent in plain language — they do **not** reproduce the regulator's text. Use it for planning, board-reporting aids and assessment scoping; it does **not** certify compliance, is not legal advice, and APRA has not reviewed it. For the authoritative obligation read the standard at the `canonical_url`. The metadata `licence` and `provenance` props state both facts.

Regenerate with `python scripts/generate-apra-hardening-catalogs.py cps-234` (deterministic; `--check` is the CI freshness gate).

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control counts are best-effort against the linked authoritative source — verify before relying on them.