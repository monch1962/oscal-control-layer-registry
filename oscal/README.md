# Vendored OSCAL catalogs

This directory vendors the **actual OSCAL catalogs** this registry curates, so a
consumer can pull them from the repo rather than following a link. It is
deliberately distinct from `cards/` (the reference *cards* that describe each
framework); this is the machine-readable content those cards point to.

| File | Catalog | Status |
|---|---|---|
| `e4eit.catalog.oscal.json` | ASD Essentials for Enterprise IT (E4EIT) v2026.10.15 | **Official** ASD OSCAL — vendored as-shipped (see card `cards/catalogs/AU-NZ/E4EIT.md`; sha256 `29b602fb…`) |
| `kubernetes-hardening.catalog.oscal.json` | CIS Kubernetes Benchmark v2.0.0 (131 controls) | analyst-maintained rendering, unofficial (CIS retains copyright) |
| `linux-hardening.catalog.oscal.json` | CIS Distribution-Independent Linux 2.0.0 (353 controls) | analyst-maintained rendering, unofficial (CIS retains copyright; source linux-bench Apache-2.0) |
| `aws-hardening.catalog.oscal.json` | CIS Amazon Web Services Foundations v7.1.0 (94 controls) | analyst-maintained rendering, unofficial (CIS retains copyright; source Prowler Apache-2.0) |
| `gcp-hardening.catalog.oscal.json` | CIS Google Cloud Platform Foundations v5.0.1 (93 controls) | analyst-maintained rendering, unofficial (CIS retains copyright; source Prowler Apache-2.0) |
| `azure-hardening.catalog.oscal.json` | CIS Microsoft Azure Foundations v6.0.0 (127 controls) | analyst-maintained rendering, unofficial (CIS retains copyright; source Prowler Apache-2.0) |
| `m365-hardening.catalog.oscal.json` | CIS Microsoft 365 Foundations v7.0.0 (160 controls) | analyst-maintained rendering, unofficial (CIS retains copyright; source Prowler Apache-2.0) |
| `windows-server-hardening.catalog.oscal.json` | CIS Microsoft Windows Server 2022 (444 controls) | analyst-maintained rendering, unofficial (CIS retains copyright; source ansible-lockdown MIT) |
| `cps-234.catalog.oscal.json` | APRA CPS 234 Information Security (24 controls) | analyst-maintained paraphrase, unofficial (Crown copyright retained; APRA does not publish OSCAL) |
| `cps-230.catalog.oscal.json` | APRA CPS 230 Operational Risk Management (51 controls, F2026L00475) | analyst-maintained paraphrase, unofficial (Crown copyright retained; APRA does not publish OSCAL) |
| `privacy-act.catalog.oscal.json` | Privacy Act 1988 Schedule 1 — Australian Privacy Principles (65 controls, C2026C00227) | official-text-based, analyst-curated, unofficial OSCAL rendering (verbatim statutory text, s.182A copyright-free; APPs as in force 4 Jun 2026 + APP 1.7-1.9 commenced 10 Dec 2026) |
| `pspf.catalog.oscal.json` | Protective Security Policy Framework Release 2026 (220 requirements) | analyst-maintained paraphrase, unofficial (Crown copyright retained; Home Affairs does not publish OSCAL) |
| `ism.catalog.oscal.json` | Information Security Manual (ISM) Release 2026.09.4 (1192 controls) | official ASD OSCAL catalog, CC-BY-4.0, vendored as the AU crosswalk spine |
| `iso-27017.catalog.oscal.json` | ISO/IEC 27017:2015 (121 controls, control index) | unofficial control-index rendering, CC0 (ISO normative text copyright, not reproduced) |
| `iso-27701.catalog.oscal.json` | ISO/IEC 27701:2019 (189 controls, control index) | unofficial control-index rendering, CC0 (ISO normative text copyright, not reproduced) |
| `wstg.catalog.oscal.json` | OWASP WSTG v5.0 (134 web-app security test procedures, 13 categories) | unofficial test-procedure catalogue, **CC BY-SA 4.0** (OWASP; share-alike — not CC0) |
| `masvs.catalog.oscal.json` | OWASP MASVS v2.1.0 (24 mobile-app verification controls, 8 groups; linked to MASWE v1.0.0 + MASTG v2 tests) | unofficial verification catalogue, **CC BY-SA 4.0** (OWASP; share-alike — not CC0) |
| `shield-ai.catalog.oscal.json` | SHIELD-AI v1.27 (71 agentic-AI controls, 7 pillars; statement/objective/assessment/maturity L1–L4 + 101 machine-verified ISM id props) | **official-text (author-shipped)**, **CC0 1.0** by the author's explicit choice |
| `aws-well-architected.catalog.oscal.json` | AWS Well-Architected Framework (50 controls / 6 pillars / 266 best-practice parts; statements + improvement plans + risk rules) | **vendor mapping** of AWS's MIT-0 custom-lens JSON (not AWS-published OSCAL, no endorsed-implied) |
| `cirmp-rules.catalog.oscal.json` | CIRMP Rules 2023 (LIN 23/006) obligations | analyst-maintained, unofficial |
| `soci-act.catalog.oscal.json` | SOCI Act 2018 cyber / risk-management obligations | analyst-maintained, unofficial |
| `aescsf-v2.catalog.oscal.json` | AESCSF v2 (AEMO energy-sector framework) — imported by the energy-supplier profiles | community-generated, unofficial (badenh/aescsf-oscal) |
| `aescsf-cirmp-crosswalk.py` | Analyst crosswalk CIRMP cyber obligation → AESCSF v2 controls | analyst-maintained, unofficial |
| `VERSION-VERIFICATION.md` | Record the vendored text was verified against the Federal Register (2026-12-10) | — |

## Provenance (why these are unofficial)

Neither the CIRMP Rules nor the SOCI Act has a **regulator-published** OSCAL
catalog. The catalogs here are **analyst-maintained, unofficial** derivations:
converted from the compiled instrument, pinned to a specific compilation, and
cross-verified against the Federal Register. Each catalog's `metadata.props`
records the pin: `registration-id` (principal instrument), `compilation-id`
(the exact compilation), `verified-at`, `licence`, and a `provenance` use-gate
(planning / cross-walk, not the legal basis for an assurance sign-off).

- **CIRMP Rules** — principal instrument `F2023L00112`; compilation id
  `F2026C00562` (Compilation No. 2, compilation date 10 June 2026).
- **SOCI Act** — principal instrument `C2018A00029`; compilation id
  `C2026C00213` (Compilation No. 9, compilation date 4 June 2026).

Validate against the pinned `schemas/` (NIST OSCAL catalog v1.2.3) and the
compiled legislation before relying on these in an engagement.

## Refreshing

If either instrument is amended and a newer compilation is published, the
catalog must be re-derived and re-pinned before the vendored copy is updated —
do not hand-edit the JSON. Regeneration is deterministic from the obligation
data and structured per the catalog's own generator; update the pin in
`VERSION-VERIFICATION.md` at the same time.

## Filename convention

A NIST-valid OSCAL document in this repo ends in `.oscal.json`, with the
OSCAL artifact type as the segment immediately before it:
`.catalog.oscal.json` (catalog), `.profile.oscal.json` (profile),
`.resolved-catalog.oscal.json` (resolved-profile Catalog). This marks the file
as a real OSCAL document (schema-gated by `scripts/validate-oscal.py` /
`validate-profiles.py`) rather than a loose JSON blob.

**Last updated:** 2026-12-10 — catalogs verified against the Federal Register,
validated against the NIST OSCAL catalog schema v1.2.3.