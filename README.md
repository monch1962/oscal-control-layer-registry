# OSCAL Control Layer Registry

A curated, vendor-neutral registry of NIST OSCAL catalogs and the regulator/AU/NZ frameworks mapped onto them — the "control layer" of an OSCAL-based compliance spine — with emphasis on Australia and New Zealand compliance contexts. Designed to evolve beyond catalogs to include other OSCAL artifact types (profiles, components, assessment plans, SSPs).

## What is here

Two distinct halves live in this repository, and it is worth telling them apart before you read further:

1. **The control-layer registry (this README).** Reference cards for security frameworks and the OSCAL catalogs that model them, and structured metadata (`metadata/`) a tool can consume. This is the public, vendor-neutral part.
2. **The Mantel product-planning documents** (`PHASE-1*`, `SIX-HATS-SYNTHESIS-RECOMMENDATION.md`, `TEAM-STRUCTURE-BUILD-STRATEGY.md`, `CATALOG-CURATION-STRATEGY.md`, `DELIVERABLES-INDEX.md`). These are internal working plans for building a fintech compliance capability. They are plans, not shipped artifacts — no fintech control catalog, SSP templates, or OSCAL artifacts from those phases exist in this tree yet. Read them as goals, not as a description of finished work.

Every catalogue ships with its own licence terms. `metadata/licence-manifest.json` records, per shipped OSCAL document, the underlying source, the licence that applies, whether the catalogue may be redistributed (including into a client GRC), and the boundary each source imposes. `scripts/validate-catalogs.py` enforces that every catalogue under `oscal/` is in the manifest and that generated catalogues carry a matching licence prop. Client-facing engagements ship with `docs/licence-note-client.md`, a short plain-English version of the same record.

## Honesty labels

Every claim in this registry carries a status so the README cannot over-claim:

- **`[shipped]`** — the reference card exists under `cards/` and the metadata indexes it. You can read it today.
- **`[indexed, planned]`** — the framework matters enough to track, but the card is not curated yet. Planned catalogs are listed in this README's tree only; `metadata/catalog-index.json` contains *only* shipped cards, because the index is a projection of what actually exists. Tooling sees intent in the README, and reality in the index.
- **`[illustrative]`** — analyst narrative (e.g. a coverage percentage in the compliance map). It is an estimate for planning, not a regulator-verified figure.

There is no fabricated catalog content in this registry. Where a framework has no official OSCAL publication, the card says so plainly rather than inventing one. Where an authority does ship OSCAL — as ASD does for E4EIT — the catalog is vendored as-shipped and labelled Official.

## Repository Structure

```text
oscal-control-layer-registry/
├── README.md                          (this file)
├── CONTRIBUTING.md                    (how to add/update catalogs)
├── cards/
│   ├── catalogs/                      reference cards for OSCAL *catalogues*, by sector
│   │   ├── NIST/
│   │   │   ├── SP-800-53-rev5.2.0.md  [shipped] official NIST controls
│   │   │   ├── SP-800-171-rev3.md     [shipped] CUI requirements
│   │   │   ├── SP-800-172-rev3.md     [shipped] enhanced CUI
│   │   │   ├── CSF-2.0.md             [shipped] cybersecurity framework
│   │   │   ├── AI-RMF.md              [shipped] AI risk management
│   │   │   ├── SP-800-218-v1.1.md     [shipped] secure software dev
│   │   │   └── SP-800-115.md          [shipped] security testing & assessment (reference card)
│   │   ├── AU-NZ/
│   │   │   ├── Australian-ISM.md      [shipped] Australia Info Security Manual (official ASD OSCAL, CC-BY, vendored)
│   │   │   ├── NIST-to-AU-ISM.md      [shipped] NIST ↔ ISM cross-reference
│   │   │   ├── Essential-Eight.md     [shipped] ASD top-8 mitigations
│   │   │   ├── APP-to-ISM-Crosswalk.md [shipped] APP ↔ ISM analyst crosswalk (25 ISM controls cited)
│   │   │   ├── PSPF-to-ISM-Crosswalk.md [shipped] PSPF ↔ ISM analyst crosswalk (151 ISM controls cited)
│   │   │   ├── WSTG-to-ISM-Crosswalk.md [shipped] WSTG ↔ ISM analyst crosswalk (102 ISM controls cited)
│   │   │   ├── MASVS-to-ISM-Crosswalk.md [shipped] MASVS ↔ ISM analyst crosswalk (43 ISM controls cited)
│   │   │   ├── E4EIT.md               [shipped] ASD Essentials for Enterprise IT (official OSCAL)
│   │   │   ├── SHIELD-AI.md           [shipped] agentic-AI security framework (author-shipped, CC0, 71 controls)
│   │   │   ├── NZ-ISM.md              [shipped] NZ Information Security Manual
│   │   │   ├── PCI-DSS-v4.0.1-AU.md   [shipped] PCI DSS + AU/NZ context
│   │   │   └── GLBA-AU-Equivalents.md [shipped] GLBA ↔ AU Privacy equivalence
│   │   ├── Fintech/
│   │   │   ├── GLBA-Safeguards-Rule.md [shipped] US GLBA CFR 314
│   │   │   ├── PCI-DSS-v4.0.1.md      [shipped] payment card industry
│   │   │   └── ISO-27001-2022.md      [shipped] ISO controls - vendor mapping
│   │   ├── Government/
│   │   │   ├── FedRAMP-Baselines.md   [shipped] US Federal Risk & Authorization
│   │   │   ├── AESCSF.md              [shipped] AU energy sector (community OSCAL)
│   │   │   ├── CIRMP.md               [shipped] AU CIRMP Rules (analyst OSCAL)
│   │   │   ├── SOCI-Act.md            [shipped] AU SOCI Act (analyst OSCAL)
│   │   │   ├── APRA-CPS-234.md        [shipped] APRA CPS 234 Information Security (analyst OSCAL)
│   │   │   ├── APRA-CPS-230.md        [shipped] APRA CPS 230 Operational Risk (analyst OSCAL)
│   │   │   ├── Australian-Privacy-Act.md [shipped] Privacy Act 1988 APPs (official-text OSCAL)
│   │   │   ├── PSPF.md                 [shipped] AU Protective Security Policy Framework 2026 (analyst OSCAL, 220 reqs)
│   │   │   ├── Defence-Security-Principles-Framework.md [indexed, planned] AU DSPF OSCAL not yet vendorable (restricted framework)
│   │   │   └── AU-Cyber-Strategy.md   [indexed, planned]
│   │   └── Community/
│   │       ├── Grundschutz-Plus-Plus.md [shipped] BSI German controls
│   │       ├── CIS-Controls.md          [shipped] Center for Internet Security
│   │       ├── Kubernetes-CIS-Hardening.md [shipped] CIS Kubernetes Benchmark v2.0.0 (rendered OSCAL)
│   │       ├── Cloud-CIS-Hardening.md [shipped] CIS AWS Foundations v7.1.0 (rendered OSCAL, 94 controls, Apache-2.0 Prowler source)
│   │       ├── Google-Cloud-CIS-Hardening.md [shipped] CIS GCP Foundations v5.0.1 (rendered OSCAL, 93 controls, Apache-2.0 Prowler source)
│   │       ├── Microsoft-Azure-CIS-Hardening.md [shipped] CIS Azure Foundations v6.0.0 (rendered OSCAL, 127 controls, Apache-2.0 Prowler source)
│   │       ├── Microsoft-365-CIS-Hardening.md [shipped] CIS M365 Foundations v7.0.0 (rendered OSCAL, 160 controls, Apache-2.0 Prowler source)
│   │       ├── ISO-27017.md          [shipped] ISO/IEC 27017:2015 control index (CC0, index-only OSCAL)
│   │       ├── ISO-27701.md          [shipped] ISO/IEC 27701:2019 control index (CC0, index-only OSCAL)
│   │       ├── ISO-27018.md          [indexed, planned] no redistributable ISO 27018 encoding exists (paid)
│   │       ├── OWASP-WSTG-Security-Testing.md [shipped] web-app security testing catalogue (134 procedures)
│   │       ├── OWASP-MASVS-Mobile-Security-Testing.md [shipped] mobile-app security testing catalogue (24 controls)
│   │       ├── PTES.md               [indexed, planned] process standard — not compiled to OSCAL
│   │       ├── OSSTMM.md             [indexed, planned] licence-blocked from OSCAL (CC BY-NC-ND)
│   │       ├── Azure-Well-Architected.md [indexed, planned] licence-blocked from OSCAL (Microsoft Learn ToU)
│   │       ├── Google-Cloud-Well-Architected.md [indexed, planned] CC BY 4.0 but prose-only source (no stable ids)
│   │       └── MITRE-CAPEC.md        [indexed, planned] non-web attack-pattern dictionary — not a control set
│   │       ├── Linux-Server-CIS-Hardening.md   [shipped] CIS Dist-Independent Linux 2.0.0 (rendered OSCAL, 353 controls)
│   │       ├── Linux-Workstation-CIS-Hardening.md [indexed, planned] no distinct CIS Linux desktop benchmark exists
│   │       ├── Windows-Server-CIS-Hardening.md  [shipped] CIS Windows Server 2022 (rendered OSCAL, 444 controls)
│   │       └── Windows-Workstation-CIS-Hardening.md [indexed, planned] CIS Windows 11 OSCAL not yet vendorable (paid CIS-CAT)
│   └── profiles/                      reference cards for OSCAL *profiles*
│       └── Energy-Supplier-Profiles.md  [shipped] AU electricity-supplier composite OSCAL profiles
├── components/                         [planned] OSCAL component definitions
├── assessments/                        [planned] OSCAL assessment plans/results
├── profiles/
│   ├── energy-sp-1.profile.oscal.json          [shipped] composite electricity-supplier baseline (CIRMP + AESCSF SP1)
│   ├── energy-sp-2.profile.oscal.json          [shipped] enhanced composite (CIRMP + AESCSF SP2)
│   ├── resolved/
│   │   ├── energy-sp-1.resolved-catalog.oscal.json  [shipped] resolved-profile Catalog (SP1)
│   │   └── energy-sp-2.resolved-catalog.oscal.json  [shipped] resolved-profile Catalog (SP2)
│   └── README.md                        provenance of the vendored profiles
├── oscal/
│   ├── e4eit.catalog.oscal.json            [shipped] vendored official ASD E4EIT catalog
│   ├── ism.catalog.oscal.json               [shipped] vendored official ASD ISM OSCAL (CC-BY, 1192 controls, ism-####)
│   ├── kubernetes-hardening.catalog.oscal.json [shipped] CIS Kubernetes Benchmark v2.0.0 (rendered)
│   ├── linux-hardening.catalog.oscal.json [shipped] CIS Distribution-Independent Linux 2.0.0 (rendered, 353 controls)
│   ├── aws-hardening.catalog.oscal.json [shipped] CIS AWS Foundations v7.1.0 (rendered, 94 controls, Apache-2.0 Prowler source)
│   ├── gcp-hardening.catalog.oscal.json   [shipped] CIS GCP Foundations v5.0.1 (rendered, 93 controls, Apache-2.0 Prowler source)
│   ├── azure-hardening.catalog.oscal.json [shipped] CIS Azure Foundations v6.0.0 (rendered, 127 controls, Apache-2.0 Prowler source)
│   ├── m365-hardening.catalog.oscal.json  [shipped] CIS M365 Foundations v7.0.0 (rendered, 160 controls, Apache-2.0 Prowler source)
│   ├── windows-server-hardening.catalog.oscal.json [shipped] CIS Windows Server 2022 (rendered, 444 controls)
│   ├── cps-234.catalog.oscal.json          [shipped] APRA CPS 234 Information Security (analyst OSCAL, 24 controls)
│   ├── cps-230.catalog.oscal.json          [shipped] APRA CPS 230 Operational Risk (analyst OSCAL, 51 controls)
│   ├── privacy-act.catalog.oscal.json      [shipped] Privacy Act 1988 Schedule 1 APPs (official-text OSCAL, 65 controls)
│   ├── pspf.catalog.oscal.json             [shipped] PSPF Release 2026 (analyst OSCAL, 220 requirements)
│   ├── cirmp-rules.catalog.oscal.json       [shipped] vendored CIRMP OSCAL catalog
│   ├── soci-act.catalog.oscal.json          [shipped] vendored SOCI OSCAL catalog
│   ├── aescsf-v2.catalog.oscal.json          [shipped] vendored AESCSF v2 catalog (community)
│   ├── iso-27017.catalog.oscal.json         [shipped] ISO/IEC 27017:2015 control index (CC0, 121 controls, index-only)
│   ├── iso-27701.catalog.oscal.json         [shipped] ISO/IEC 27701:2019 control index (CC0, 189 controls, index-only)
│   ├── wstg.catalog.oscal.json              [shipped] OWASP WSTG v5.0 web-app security testing (134 procedures, CC BY-SA)
│   ├── aws-well-architected.catalog.oscal.json [shipped] AWS Well-Architected Framework (50 controls, MIT-0 vendor mapping)
│   ├── masvs.catalog.oscal.json             [shipped] OWASP MASVS v2.1.0 mobile verification (24 controls, CC BY-SA)
│   ├── shield-ai.catalog.oscal.json         [shipped] SHIELD-AI agentic-AI framework (71 controls, author-shipped, CC0)
│   ├── aescsf-cirmp-crosswalk.py       analyst crosswalk for the composite profiles
│   ├── VERSION-VERIFICATION.md        Federal Register verification record
│   └── README.md                      provenance of the vendored catalogs
├── data/
│   ├── k8s-hardening/cis-2.0/        vendored kube-bench cis-2.0 source for the CIS K8s catalog
│   ├── linux-hardening/cis-2.0/      vendored linux-bench 2.0.0 source for the CIS Linux catalog
│   ├── windows-server-hardening/cis-2022/  vendored ansible-lockdown Windows-2022-CIS source
│   ├── cloud-hardening/prowler-cis-7.0/   vendored Prowler cis_7.0_aws.json for the CIS AWS catalog
│   ├── cloud-hardening/prowler-cis-gcp-5.0/   vendored Prowler cis_5.0_gcp.json for the CIS GCP catalog
│   ├── cloud-hardening/prowler-cis-azure-6.0/ vendored Prowler cis_6.0_azure.json for the CIS Azure catalog
│   ├── cloud-hardening/prowler-cis-m365-7.0/  vendored Prowler cis_7.0_m365.json for the CIS M365 catalog
│   ├── apra-hardening/              analyst paraphrase source + pinned PDFs for APRA CPS 234/230
│   ├── privacy-act/                 pinned FRL statutory XHTML (Comp No. 104) + ADM additions pin for the APPs catalog
│   ├── pspf/                        pinned PSPF Release 2026 PDF + List of Requirements + analyst paraphrase source
│   ├── ism-oscal/                   vendored official ASD ISM OSCAL catalog (CC-BY-4.0, pinned release)
│   ├── iso/                         vendored CC0 control-index sources (MONARC MOSP) for ISO 27017/27701
│   ├── app_ism_crosswalk.py          analyst APP → ISM crosswalk (65 controls → real ISM ids)
│   ├── pspf_ism_crosswalk.py         analyst PSPF → ISM crosswalk (220 controls → real ISM ids)
│   ├── wstg_ism_crosswalk.py         analyst WSTG → ISM crosswalk (134 tests → real ISM ids)
│   ├── masvs_ism_crosswalk.py        analyst MASVS → ISM crosswalk (24 controls → real ISM ids)
│   ├── wstg/                        vendored WSTG v5.0 checklist.json (checksum-pinned, CC BY-SA 4.0)
│   ├── masvs/                       vendored MASVS v2.1.0 cdx.json + MASWE v1.0.0 yaml + MASTG v2 test front-matter (CC BY-SA)
│   ├── shield-ai/                   vendored SHIELD-AI control schema v1.27 (checksum-pinned, author-released CC0)
│   └── well-architected/            vendored AWS WAF custom-lens JSON (checksum-pinned, MIT-0)
├── schemas/
│   └── oscal_catalog_schema.json      pinned NIST OSCAL catalog schema (v1.2.3)
├── metadata/
│   ├── catalog-index.json             machine-readable index (shipped vs planned)
│   ├── au-nz-compliance-map.json      AU/NZ regulatory → catalog mappings [illustrative]
│   └── sources.json                   source URLs + verification dates
└── scripts/
    ├── validate-catalogs.py           consistency gate: index ↔ files ↔ sources
    ├── validate-oscal.py              schema gate: vendored catalogs valid per NIST v1.2.3
    ├── generate-index.py              rebuild catalog-index.json from the cards
    ├── generate-k8s-hardening-catalog.py       rebuild the CIS K8s catalog from vendored data
    ├── generate-linux-hardening-catalog.py     rebuild the CIS Linux catalog from vendored data
    ├── generate-windows-server-hardening-catalog.py  rebuild the CIS Windows Server catalog from vendored data
    ├── generate-cloud-hardening-catalog.py     rebuild the CIS AWS Foundations catalog from vendored data
    ├── generate-cloud-hardening-gcp-azure-catalogs.py  rebuild the CIS GCP / Azure Foundations catalogs from vendored data
    ├── generate-m365-hardening-catalog.py  rebuild the CIS Microsoft 365 Foundations catalog from vendored data
    ├── generate-apra-hardening-catalogs.py     rebuild the APRA CPS 234 / CPS 230 catalogs from analyst source
    └── generate-privacy-act-catalog.py     rebuild the Privacy Act APPs catalog from pinned statutory source
    ├── generate-pspf-catalog.py            rebuild the PSPF Release 2026 catalog from pinned analyst source
    ├── generate-iso-index-catalogs.py      rebuild the ISO 27017/27701 control-index catalogs from CC0 sources
    ├── generate-wstg-catalog.py            rebuild the OWASP WSTG security-testing catalog from vendored checklist
    ├── generate-masvs-catalog.py           rebuild the OWASP MASVS mobile verification catalog from vendored sources
    ├── generate-waf-catalog.py             rebuild the AWS Well-Architected catalog from the vendored custom-lens JSON
    ├── generate-shield-ai-catalog.py       rebuild the SHIELD-AI agentic-AI catalog from the vendored schema
```

## Catalogs Included

### NIST Official (Tier 1) — `[shipped]`

- **SP 800-53 Rev 5.2.0** — comprehensive security controls (1,000+), 20 families.
- **SP 800-171 Rev 3** — CUI requirements, 97 controls, 17 families.
- **SP 800-172 Rev 3** — enhanced CUI (eCUI), higher assurance.
- **NIST CSF 2.0** — 6 Functions, 22 Categories, 106 Subcategories.
- **NIST AI RMF** — Govern, Map, Measure, Manage functions for AI systems.
- **SP 800-218 v1.1 (SSDF)** — secure software development, 42+ tasks, 4 groups.

### AU/NZ Specific (Tier 2) — `[shipped]`

- **Australian Information Security Manual** — the ASD baseline; mandatory for AU government.
- **NIST 800-53 ↔ AU ISM mapping** — cross-reference between NIST and ISM.
- **ASD Essential Eight** — ACSC's top 8 mitigations.
- **NZ Information Security Manual** — NZ government baseline.
- **PCI DSS v4.0.1 (AU/NZ context)** — payment card standard with local notes.
- **GLBA ↔ AU Privacy** — equivalence for AU/NZ fintech serving US customers.

### Fintech — `[shipped]`

- **PCI DSS v4.0.1** — payment card industry, 12 requirements.
- **GLBA Safeguards Rule** — US CFR 314.
- **ISO/IEC 27001:2022** — ISMS, vendor mapping to NIST.

### Government & Critical Infrastructure

- **FedRAMP Baselines** — `[shipped]`.
- **CIRMP Rules 2023** — `[shipped]` — SOCI Act risk-management program obligations, with an analyst-maintained unofficial OSCAL catalogue.
- **SOCI Act 2018** — `[shipped]` — critical-infrastructure security obligations, with an analyst-maintained unofficial OSCAL catalogue.
- **APRA CPS 234** — `[shipped]` — information-security prudential standard (banks/super/insurers), 24 controls, analyst-maintained unofficial OSCAL catalogue.
- **APRA CPS 230** — `[shipped]` — operational risk/resilience + service-provider management (in force 1 Jul 2026), 51 controls, analyst-maintained unofficial OSCAL catalogue.
- **Australian Privacy Act 1988 APPs** — `[shipped]` — the 13 Australian Privacy Principles (Schedule 1), 65 controls, official-text-based analyst-curated OSCAL catalogue (verbatim statutory text, version-pinned to compilation C2026C00227 + the 10-Dec-2026 ADM additions).
- **Protective Security Policy Framework (PSPF) Release 2026** — `[shipped]` — the AU Government's protective-security policy spine, 220 requirements across 6 domains / 24 sections, analyst-maintained *paraphrase* OSCAL catalogue (Crown-copyright policy, not statutory → unofficial; generated from pinned PSPF Release 2026 PDF + List of Requirements).
- **AESCSF v2** — `[shipped]` — AEMO energy-sector framework, community OSCAL catalogue vendored at `oscal/aescsf-v2.catalog.oscal.json`.
- **Australian Information Security Manual (ISM)** — `[shipped]` — the AU Government's prescriptive security manual as the **official ASD OSCAL catalog** (CC-BY-4.0, 1192 controls, `ism-####` ids), vendored at `oscal/ism.catalog.oscal.json` and used as the machine-verified spine for this registry's AU crosswalks.
- **ISO/IEC 27017:2015 control index** — `[shipped]` — CC0 control-id/title **index** of the ISO 27017 cloud-security standard's 121 controls (`oscal/iso-27017.catalog.oscal.json`). ISO normative text is copyright and is intentionally not reproduced (edition-pinned to the withdrawn 2015 edition).
- **ISO/IEC 27701:2019 control index** — `[shipped]` — CC0 control-id/title **index** of the ISO 27701 privacy-information management standard's 189 controls (`oscal/iso-27701.catalog.oscal.json`). Edition-pinned to the withdrawn 2019 edition; normative text not reproduced.
- **ISO/IEC 27018** — `[indexed, planned]` — no redistributable encoding exists; tracked as a gap card (`ISO-27018.md`).
- **OWASP WSTG v5.0 security testing** — `[shipped]` — the 134 web-application security **test procedures** from the OWASP Web Security Testing Guide rendered as a testing catalogue (`oscal/wstg.catalog.oscal.json`) under **CC BY-SA 4.0** (share-alike; the WSTG's tests, not a compliance-obligation set). PTES and OSSTMM are reference/gap cards: PTES is a process standard (not compiled) and OSSTMM is **licence-blocked** (CC BY-NC-ND).
- **OWASP MASVS v2.1.0 mobile security** — `[shipped]` — the **24 MASVS verification controls** across 8 groups (incl. MASVS-PRIVACY), each linked to its **MASWE weaknesses** (v1.0.0) and **MASTG v2 tests** (346 links, 202 distinct tests) — the full OWASP MAS chain in one catalogue (`oscal/masvs.catalog.oscal.json`), CC BY-SA 4.0. The non-web sibling of the WSTG catalogue.
- **Analyst crosswalks onto ISM** — `[shipped]` — five machine-verified mappings from external frameworks onto the ISM spine (`scripts/verify-crosswalks.py` is the CI gate; every cited `ism-####` id resolves against the vendored official ISM catalog): **APP → ISM** (65 mapped / 25 cited), **PSPF → ISM** (220 / 151), **WSTG → ISM** (134 web tests / 102 cited), **MASVS → ISM** (24 mobile controls / 43 cited) and **AWS-CIS → ISM** (94 hardening controls / 52 cited). All analyst-maintained, unofficial, contributes-to (never satisfies).
- **MITRE CAPEC** — `[indexed, planned]` — the non-web pen-testing reference layer: an attack-pattern *dictionary* (559 patterns), not a verification-control set, so it stays a reference card rather than an OSCAL catalogue (PTES and OSSTMM are the other non-web cards: PTES a process standard, OSSTMM licence-blocked).
- **SHIELD-AI agentic-AI framework** — `[shipped]` — the 71-control, 7-pillar "Sovereign Australian Framework for Secure Agentic AI Deployment" rendered as an **author-shipped, official-text** OSCAL catalogue (`oscal/shield-ai.catalog.oscal.json`), **CC0 1.0 by the author's explicit choice**. Every control carries its statement, objective, assessment questions, L1–L4 maturity rubrics and machine props, including **101 real ISM ids** (numeric + principle) — all machine-verified against the vendored official ISM catalog by `verify-crosswalks.py`. The first agentic-AI framework in the registry; re-ingested weekly after the SHIELD-AI Monday schema update.
- **AWS Well-Architected Framework** — `[shipped]` — the 6-pillar, 50-question, 266-best-practice cloud architecture review framework as a **vendor mapping** OSCAL catalogue (`oscal/aws-well-architected.catalog.oscal.json`), generated deterministically from the **MIT-0** custom-lens JSON AWS itself publishes (the same schema the Well-Architected Tool consumes). No ISM anchors are fabricated (the WAF cites none — every control honestly no-anchor); it is a review-and-improvement framework, contributes-to the ISM spine at most, never satisfies. The cloud *architecture-quality* layer that completes hardening (CIS/Prowler) + testing (WSTG/MASVS) coverage.
- **Azure Well-Architected / Google Cloud Architecture frameworks** — `[indexed, planned]` — the tri-cloud siblings of the AWS catalogue, tracked as honest gap cards. **Azure** is licence-blocked: its content lives only on Microsoft Learn, whose Terms of Use expressly forbid derivative works (the same class as OSSTMM/ISO 27018); it becomes buildable if Microsoft moves the content into a CC BY public repo (as azure-docs already is) or ships a structured export. **GCP** is *not* licence-blocked (CC BY 4.0) but its framework is prose-only — no stable ids, no machine-readable artefact, no release tags — so a catalogue today would be analyst-maintained (PSPF-class) rather than the deterministic generator the AWS entry enjoys; revisit if Google publishes a structured encoding (its agent-skill direction is the watch item).
- **Energy-Supplier Profiles** — `[shipped]` — the composite OSCAL profiles modeling an Australian electricity supplier under SOCI + CIRMP + AESCSF; indexed as `type: profile`.
- **AU Cyber Security Strategy** — `[indexed, planned]` — not yet curated.

### Profiles (tailoring the control layer)

A catalogue lists every obligation; a **profile** decides which obligations a
baseline brings into scope. The registry's first profiles are the **energy-
supplier composite baselines** — the worked example of an Australian electricity
supplier bound by SOCI + CIRMP + AESCSF at once:

- `profiles/energy-sp-1.profile.oscal.json` — CIRMP baseline (6) + AESCSF v2 SP1 (123) — s.4(1) asset.
- `profiles/energy-sp-2.profile.oscal.json` — CIRMP enhanced (13) + AESCSF v2 SP2 (275) — s.4A(1) / SoNS asset.
- `profiles/resolved/energy-sp-1.resolved-catalog.oscal.json` / `energy-sp-2.resolved-catalog.oscal.json` — the flat control sets re-exported as **valid OSCAL Catalogs** (a resolved profile is canonically a resolved-profile Catalog). Validated by `validate-oscal.py`.

Also vendored are the **E4EIT domain profiles** — the official ASD Essentials
for Enterprise IT per-domain selections, from the same v2026.10.15 OSCAL release
as the vendored catalog:

- `profiles/e4eit-<domain>.profile.oscal.json` (×8) — one profile per E4EIT
  domain, each importing the E4EIT catalog and selecting that domain's actions
  (37/27/37/9/35/35/20/12 for boundary-services / business-systems /
  critical-processes-and-services / governance-and-culture / identity-services /
  privileged-environments / user-devices / visibility-and-response).
- `profiles/resolved/e4eit-<domain>.resolved-catalog.oscal.json` (×8) — those
  selections flattened into valid OSCAL Catalogs.
- Their import hrefs are remapped from ASD's `#uuid` fragments to the in-repo
  catalog path (`../oscal/e4eit.catalog.oscal.json`) by
  `scripts/remap-e4eit-profiles.py`; the profiles are otherwise as-shipped and
  **official** (the energy-supplier profiles below remain analyst-maintained).

The energy-supplier profiles are vendored in-repo (not linked), `alter`
directives attach the analyst CIRMP→AESCSF crosswalk
(`oscal/aescsf-cirmp-crosswalk.py`), and both are unofficial /
analyst-maintained. A reference card
(`cards/profiles/Energy-Supplier-Profiles.md`) describes them and surfaces
them in `catalog-index.json` as `type: profile`. Full provenance in
`profiles/README.md`.

### Community & International — `[shipped]`

- **CIS Kubernetes Benchmark v2.0.0** — the full 131-control hardening catalogue rendered as OSCAL (`oscal/kubernetes-hardening.catalog.oscal.json`), generated deterministically from kube-bench's cis-2.0 encoding.
- **CIS Amazon Web Services Foundations Benchmark v7.1.0** — the full 94-control AWS cloud-hardening catalogue rendered as OSCAL (`oscal/aws-hardening.catalog.oscal.json`), generated from Prowler's Apache-2.0 `cis_7.0_aws.json` encoding.
- **CIS Google Cloud Platform Foundations Benchmark v5.0.1** — the 93-control GCP cloud-hardening catalogue rendered as OSCAL (`oscal/gcp-hardening.catalog.oscal.json`), generated from Prowler's Apache-2.0 `cis_5.0_gcp.json`.
- **CIS Microsoft Azure Foundations Benchmark v6.0.0** — the 127-control Azure cloud-hardening catalogue rendered as OSCAL (`oscal/azure-hardening.catalog.oscal.json`), generated from Prowler's Apache-2.0 `cis_6.0_azure.json`.
- **CIS Microsoft 365 Foundations Benchmark v7.0.0** — the 160-control M365 hardening catalogue rendered as OSCAL (`oscal/m365-hardening.catalog.oscal.json`), generated from Prowler's Apache-2.0 `cis_7.0_m365.json`. Covers Entra ID identity (which moved out of Azure v6.0.0), Exchange, SharePoint, Teams, Fabric, Defender, Purview and Intune.
- **CIS Distribution-Independent Linux Benchmark 2.0.0** — the full 353-control Linux server-hardening catalogue rendered as OSCAL (`oscal/linux-hardening.catalog.oscal.json`), generated from linux-bench's Apache-2.0 `cfg/2.0.0` encoding. No distinct CIS Linux-workstation benchmark exists; this is the baseline for both roles.
- **CIS Microsoft Windows Server 2022 Benchmark** — the full 444-control Windows server-hardening catalogue rendered as OSCAL (`oscal/windows-server-hardening.catalog.oscal.json`), generated from the MIT-licensed ansible-lockdown `Windows-2022-CIS` encoding.
- **Windows 11 workstation hardening** — `[indexed, planned]`: no redistributable machine-readable CIS source exists (paid CIS-CAT); OSCAL rendering is not yet vendorable. Tracked as the card `Windows-Workstation-CIS-Hardening.md`.
- **Defence Security Principles Framework (DSPF)** — `[indexed, planned]`: the AU Department of Defence's protective-security framework is a restricted document (DISP portal / business-case access), not freely redistributable, with no public machine-readable/OSCAL form; OSCAL rendering is therefore not vendorable. Tracked as a known gap in the card `Defence-Security-Principles-Framework.md`.
- **Grundschutz++ (BSI)** — German controls, published in OSCAL.
- **CIS Controls** — Center for Internet Security top 20.

## Catalog Format

Each `[shipped]` card under `cards/` follows the template in
`CONTRIBUTING.md`. Every card states its **OSCAL Status** honestly:

- **Official OSCAL** — the authority ships an OSCAL publication (NIST, FedRAMP, ASD/ACSC's E4EIT and ISM).
- **Control-index rendering** — derived, unofficial OSCAL of a sold/copyright standard's control *identifiers and titles* only (ISO/IEC 27017/27701; ISO normative text is not reproduced).
- **Official-text / analyst rendering** — unofficial OSCAL carrying verbatim statutory text (Australian Privacy Act APPs, copyright-free under s.182A) or an analyst paraphrase of a copyright policy (APRA CPS 234/230, PSPF).
- **Vendor/community mapping** — no official OSCAL; a mapping exists, labelled as such.
- **Not yet OSCAL** — no official or maintained OSCAL (PCI DSS, GLBA, ISO/IEC 27018 today).

A card that says a framework has no OSCAL publication is stating that as a
fact about the source — it is not an invitation to guess at one.

## Usage

### For Compliance Implementers (AU/NZ Organizations)

1. Find your regulatory requirement in `metadata/au-nz-compliance-map.json`.
2. Look up the matching card in `cards/`.
3. Follow the OSCAL source link (where an official OSCAL publication exists) for machine-readable control definitions.

### For Tool Builders

- Use `metadata/catalog-index.json` to discover catalogs, profiles and their source URLs. The index contains only `[shipped]` cards — everything in it is readable today; each entry carries a `type` (`catalog`, `profile`, …) so a tool can tell a catalogue from a tailoring artifact. Planned catalogs (intent only) are listed in the README, not the index, so a tool never mistakes intent for content.
- Pull OSCAL XML/JSON from the **official** sources listed in each card, or from the vendored content under `oscal/` / `profiles/`.
- Validate index↔file↔source consistency with `python scripts/validate-catalogs.py` (offline).

### For Auditors & Assessors

- Use the AU/NZ applicability notes to contextualise controls for local audits.
- The compliance map's coverage figures are `[illustrative]` analyst estimates — planning input, never a regulator-verified mapping.
- The registry "describes, never certifies": a card states what a framework is and links official sources; it does not establish that any organisation satisfies its controls.

## Maintenance & Updates

### Index regeneration

`python scripts/generate-index.py` rebuilds `metadata/catalog-index.json`
from the `[shipped]` cards under `cards/`, so the index and the tree cannot
silently drift apart. It is deterministic: identical inputs produce identical
output.

### Consistency gate

`python scripts/validate-catalogs.py` is an offline consistency check. It
verifies that every index entry marked `shipped` has a real card, that each
card's source URL is present and well-formed, that the index marks nothing
`shipped` that does not exist, and — since the licence pass — that every
shipped OSCAL document under `oscal/`, `profiles/` and `profiles/resolved/`
is recorded in `metadata/licence-manifest.json`, with the analyst-authored
ones carrying a licence prop that contains the manifest's determination
(whitespace-normalised substring match; the gate is negative-proven in the
test suite). Exit code is non-zero on any breach.

### Freshness gates

Every generator that derives a committed artifact from vendored data is wired
into `registry-ci.yml` with a `--check` byte-compare: catalogues (8),
privacy-act, PSPF, ISO indices, the profiles in `profiles/` vs the
`data/energy-supplier/` source pin (`generate-energy-profiles.py --check`),
and the licence manifest. A stale artifact fails the build, not a later
review.

### Unit tests

`python -W ignore::ResourceWarning -m unittest discover -s tests` runs the
stdlib-only suite (no extra deps beyond the gate venv): the licence manifest
must be bijective with the shipped files and its sentences must match
`scripts/_licence.py`, and the energy pin must re-derive the committed
profiles/resolved catalogs byte-identically. Wired into CI alongside the
gates.

### Vendored-catalog and profile schema gates

`python scripts/validate-oscal.py` validates every vendored `.catalog.oscal.json`
under `oscal/` and every `.resolved-catalog.oscal.json` under `profiles/resolved/`
against the **pinned NIST OSCAL catalog schema v1.2.3** stored in
`schemas/`; `python scripts/validate-profiles.py` does the same for the
profiles under `profiles/` (NIST **profile** schema) **and** verifies that
every import href resolves to a real catalogue, every selected control id
exists in it, and every `alter` targets a selected control. These are the
machine-readable-content counterpart to the consistency gate: the docs stay
consistent, and the content stays structurally valid. Both use the `regex`
module (installed with `jsonschema`) because NIST's schemas use `\p{...}`
unicode-property patterns that Python's stdlib `re` rejects on 3.11+. Run them
before committing any change to `oscal/` or `profiles/`:

```bash
pip install jsonschema regex
python scripts/validate-oscal.py
python scripts/validate-profiles.py
```

### Validation against live sources

The registry is primarily a **reference database of links and framing**, and
does not clone official catalogs (NIST, FedRAMP, etc.) — consumers fetch those
from the sources the cards point to, and link accessibility is checked
manually, not over the network in CI, so an offline run is never a false
failure. The exception is the **analyst-maintained, unofficial** AU content that
no regulator publishes — CIRMP and SOCI Act (vendored in `oscal/`), the AESCSF
community catalogue and the energy-supplier composite **profiles** that compose
them (`profiles/`) — because pulling those in is what makes them usable at all.
Link accessibility otherwise remains a manual, offline CI-friendly check.

### Quarterly AU/NZ Compliance Review

- Check for new AU/NZ regulatory guidance.
- Update fintech framework mappings.
- Verify all OSCAL sources are still current.

## Confidence & Authority Levels

| Level | Authority | OSCAL Status | AU/NZ Trust |
|-------|-----------|---|---|
| **Tier 1 (Official)** | NIST, CISA, government bodies | Official OSCAL XML/JSON | High; regulatory basis |
| **Tier 2 (Vendor-Sourced)** | Security vendors, compliance platforms | Vendor-created mappings | Medium; reference-only disclaimers |
| **Tier 3 (Community)** | Open-source, international standards bodies | Community OSCAL publications | Medium; monitoring for official adoption |

## Disclaimers

- **Fintech Mappings:** vendor-sourced GLBA/PCI/ISO mappings are for reference only. Verify all fintech control mappings with your auditor before implementation.
- **AU/NZ Applicability:** this registry maps international standards to AU/NZ contexts. Consult local compliance experts and regulatory bodies (ASD, NZIST, Privacy Commissioner) to confirm applicability.
- **Not Compliance Advice:** this is a curated reference database. It informs compliance decisions; it is not a substitute for professional compliance guidance.
- **Plans are not products:** the `PHASE-1*` and strategy documents describe intended work. Until the referenced artifacts land in `cards/` or `profiles/`, treat them as goals.

## Contributing

See `CONTRIBUTING.md` for how to add new catalogs, update existing entries, propose AU/NZ regulatory mappings, and submit OSCAL artifact types.

## Questions?

- **For catalog accuracy:** see `metadata/sources.json` for source URLs and verification dates.
- **For AU/NZ applicability:** consult the compliance map and each card's notes.
- **For OSCAL technical details:** see the [NIST OSCAL Project](https://pages.nist.gov/OSCAL/).

**Last Updated:** 2026-12-12
**Maintainer:** David Mitchell (Mantel Group)
**License:** CC0 (public domain reference database)
