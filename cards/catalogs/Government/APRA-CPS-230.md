# APRA Prudential Standard CPS 230 Operational Risk Management

**[shipped]** — reference card + OSCAL catalog at `oscal/cps-230.catalog.oscal.json`.
**Version:** CPS 230 Operational Risk Management (determination No. 1 of 2026, F2026L00475) — OSCAL catalogue v1.0.0
**Published:** commenced 1 Jul 2026 (registered 29 Apr 2026; remade from an earlier edition); rendered 11 Dec 2026
**Authority:** Australian Prudential Regulation Authority (APRA)
**Type:** catalog — analyst-maintained, unofficial
**OSCAL Status:** Analyst-maintained OSCAL rendering (APRA does not publish OSCAL); paraphrased, unofficial — see Notes.
**AU/NZ Relevance:** 🟢 HIGH (Australia), ⚪ (New Zealand — n/a, APRA does not regulate NZ entities)

## Overview

A reference OSCAL catalog encoding **APRA Prudential Standard CPS 230 Operational Risk Management** — the prudential standard on operational risk, business continuity and service provider management, in force from **1 July 2026**. CPS 230 replaced the earlier CPS 231 (Outsourcing) and CPS 232 (Business Continuity Management), and asks every APRA-regulated entity: *when something breaks, does the business keep running — and can you show the number (tolerance level) it was meant to keep running to?*

**51 controls across 14 sections** (the standard's substantive paragraphs 11–61):

| Section | Paragraphs | Controls |
|---|---|---|
| Key principles | 11–14 | 4 |
| Risk management framework | 15–18 | 4 |
| Roles and responsibilities | 19–22 | 4 |
| Operational risk management | 23–24 | 2 |
| Operational risk profile and assessment | 25–27 | 3 |
| Operational risk controls | 28–30 | 3 |
| Operational risk incidents | 31–32 | 2 |
| Business continuity | 33–38 | 6 |
| Business continuity plan | 39–41 | 3 |
| Testing and review | 42–45 | 4 |
| Management of service provider arrangements | 46–47 | 2 |
| Material service providers | 48–51 | 4 |
| Service provider agreements | 52–58 | 7 |
| Monitoring, notifications and review | 59–61 | 3 |

Each control carries a `statement` part (an analyst **paraphrase** of the paragraph's requirement — not the regulator's text), a `guidance` part where the standard's context applies, and `citation` / `obligation-paragraph` props linking to the exact paragraph.

## Source

- **Official URL:** https://www.apra.gov.au/standards/cps-230
- **Legislation:** https://www.legislation.gov.au/F2026L00475 (determination No. 1 of 2026)
- **OSCAL URL:** `oscal/cps-230.catalog.oscal.json` (generated from `data/apra-hardening/cps-230/`)
- **Last Verified:** 2026-12-11

## AU/NZ Applicability

### Australia
- **Regulatory:** mandatory for all APRA-regulated entities — banks, general/life/private-health insurers and superannuation (RSE) licensees
- **Industry Relevance:** operational-resilience uplift is the defining APRA theme for 2025–2027; entities must identify critical operations, set tolerance levels (max disruption time, data loss, minimum service levels), maintain a tested BCP and manage material service providers
- **Compliance Context:** the service-provider and operational-resilience spine for banking/insurance/super; complements CPS 234 (infosec) and CPS 190 (recovery & exit planning). The first full compliance/assurance cycles under the remade standard land from late 2026 — a live compliance pressure.

### New Zealand
- **Regulatory:** n/a (APRA supervises only Australian entities)
- **Reference value:** NZ banks/super subject to RBNZ equivalents may find cross-mapping useful.

## Cross-References

- APRA CPS 230 (Operational Risk), CPS 234 (Information Security), CPS 220 (Risk Management), CPS 190 (Recovery & Exit Planning); NIST SP 800-53; ISO 22301 (BCM); ISO/IEC 27001; CIRMP (energy critical-infrastructure parallels)

## Notes

**Important — versioning (para numbers changed):** the 2026 remade CPS 230 **renumbered its paragraphs** relative to the 2025 edition (critical operations register moved 34→33, tolerance levels 38→37, processes/resources 27→26). This catalog follows the **F2026L00475 numbering (in force 1 Jul 2026)**. Do not cross-reference paragraph numbers from pre-July-2026 commentary.

**Provenance / honesty (important):** APRA does not publish machine-readable OSCAL, and Prudential Standards are Crown-copyright regulatory text. This catalog is an **analyst-maintained, unofficial** rendition whose statements *paraphrase* each paragraph's intent in plain language — they do **not** reproduce the regulator's text. Use it for planning, board-reporting aids and assessment scoping; it does **not** certify compliance, is not legal advice, and APRA has not reviewed it. For the authoritative obligation read the standard at the `canonical_url`. The metadata `licence` and `provenance` props state both facts.

Regenerate with `python scripts/generate-apra-hardening-catalogs.py cps-230` (deterministic; `--check` is the CI freshness gate).

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control counts are best-effort against the linked authoritative source — verify before relying on them.