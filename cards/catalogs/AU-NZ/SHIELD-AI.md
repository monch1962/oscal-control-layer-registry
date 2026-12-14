# SHIELD-AI — Sovereign Australian Framework for Secure Agentic AI Deployment

**[shipped]** — author-shipped OSCAL catalogue at `oscal/shield-ai.catalog.oscal.json`, generated deterministically from the framework's own control schema.
**Version:** SHIELD-AI **v1.27** (2026-12) — OSCAL catalogue v1.0.0
**Published:** ongoing (framework updates weekly); catalog rendered 14 Dec 2026
**Authority:** SHIELD-AI (David Mitchell) — author-owned framework, **released CC0 1.0 by the author's explicit choice**
**OSCAL Status:** **official-text (author-shipped)** — the same person owns the source schema and this OSCAL rendering; not an analyst paraphrase of third-party text (author consent recorded; the provenance rules' licence-blocking concerns do not apply)
**AU/NZ Relevance:** 🟢 HIGH (Australia), 🟡 MEDIUM (New Zealand)

## Overview

The **SHIELD-AI** framework — "Sovereign Australian Framework for Secure Agentic AI Deployment" — is a 7-pillar, 71-control framework for securing agentic AI deployments, authored for the Australian enterprise/government context. This catalogue renders it fully into OSCAL: every control carries its **statement** (description), **objective**, **assessment questions**, the author's **L1–L4 maturity rubrics**, and machine props for **artifacts**, **regulatory mappings**, **tags**, and — decisively — **real ISM control ids** (`ism` props): **101 distinct ids across 67 of 71 controls, every one machine-verified against the vendored official ASD ISM OSCAL** by `scripts/verify-crosswalks.py`.

| Pillar | Controls |
|---|---|
| MS — Model Security | 15 |
| IAM — Identity and Access | 11 |
| DS — Data Security | 8 |
| TP — Tool and Pipeline Security | 16 |
| MIR — Monitoring, Logging, and Incident Response | 6 |
| GRM — Governance and Risk Management | 7 |
| EE — Execution Environment | 8 |

## Source

- **Official URL:** https://github.com/monch1962/shield-ai
- **OSCAL URL:** `oscal/shield-ai.catalog.oscal.json` (generated from `data/shield-ai/shield-ai-control-schema.json`, checksum-pinned, SHIELD-AI v1.27)
- **Source data:** `data/shield-ai/` — `assets/shield-ai-control-schema.json` @ monch1962/shield-ai@`3e00bd2f` (SHA `abc2b554…`)
- **Last Verified:** 2026-12-14

## AU/NZ Applicability

- **AU:** agentic AI security is an emerging obligation surface for Australian enterprises (APRA CPS 234/230 expectations, Privacy Act APPs, ISM guidance). The catalogue's ISM `ism` props give a machine-checkable bridge from SHIELD-AI's agentic-AI controls onto the ISM compliance spine — the first agentic-AI framework in the registry.
- **NZ:** relevant to NZISM-aligned AI deployments; ISM props are equally resolvable.

## Notes (honesty)

SHIELD-AI is an **author-owned framework**, not a regulator publication — its controls are the author's professional guidance for agentic AI security, rendered to OSCAL with the author's consent and released CC0. Every `ism` prop expresses that the ISM control *contributes to* SHIELD-AI's intent (contributes-to, never satisfies). The framework version moves weekly (the schema is updated Mondays); this catalogue is pinned to v1.27 and re-ingested by a scheduled job after each weekly update.

**Regenerate:** `python scripts/generate-shield-ai-catalog.py` (deterministic; `--check` is the CI freshness gate).

---

**Last Verified:** 2026-12-14
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official.
