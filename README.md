# OSCAL Catalog Registry

A curated, vendor-neutral registry of NIST OSCAL catalogs and related frameworks, with emphasis on Australia and New Zealand compliance contexts. Designed to evolve beyond catalogs to include other OSCAL artifact types (profiles, components, assessment plans, SSPs).

## Repository Structure

```
oscal-catalog-registry/
├── README.md                          (this file)
├── CONTRIBUTING.md                    (how to add/update catalogs)
├── catalogs/
│   ├── NIST/
│   │   ├── SP-800-53-rev5.2.0.md      (official NIST security controls)
│   │   ├── SP-800-171-rev3.md         (CUI requirements)
│   │   ├── SP-800-172-rev3.md         (enhanced CUI)
│   │   ├── CSF-2.0.md                 (cybersecurity framework)
│   │   ├── AI-RMF.md                  (AI risk management framework)
│   │   └── SP-800-218-v1.1.md         (secure software development)
│   ├── AU-NZ/
│   │   ├── IRAP-Essential8.md         (ASD Essential Eight Mitigations)
│   │   ├── NIST-to-AU-ISM.md          (NIST 800-53 ↔ Australian Info Security Manual)
│   │   ├── NZ-ISM.md                  (New Zealand Information Security Manual)
│   │   ├── PCI-DSS-v4.0.1-AU.md       (PCI DSS + local AU/NZ considerations)
│   │   └── GLBA-AU-Equivalents.md     (US GLBA ↔ AU Privacy Act equivalence)
│   ├── Fintech/
│   │   ├── GLBA-Safeguards-Rule.md    (US GLBA CFR 314)
│   │   ├── PCI-DSS-v4.0.1.md          (Payment Card Industry)
│   │   └── ISO-27001-2022.md          (ISO controls - vendor mapping)
│   ├── Government/
│   │   ├── FedRAMP-Baselines.md       (US Federal Risk & Authorization Management)
│   │   └── AU-Cyber-Strategy.md       (Australian Cyber Security Centre guidance)
│   └── Community/
│       ├── Grundschutz-Plus-Plus.md   (BSI German security controls)
│       └── CIS-Controls.md            (Center for Internet Security)
├── profiles/                           (OSCAL profiles - for future expansion)
│   └── README.md                      (placeholder; defines profiles when added)
├── components/                         (OSCAL components - for future expansion)
│   └── README.md                      (placeholder; defines components when added)
├── assessments/                        (OSCAL assessment plans/results - future)
│   └── README.md                      (placeholder)
├── metadata/
│   ├── catalog-index.json             (machine-readable index of all catalogs)
│   ├── au-nz-compliance-map.json      (AU/NZ regulatory → catalog mappings)
│   └── sources.json                   (definitive source URLs + verification dates)
└── scripts/
    ├── validate-catalogs.py           (schema validation)
    ├── sync-nist-catalogs.py          (pulls latest NIST OSCAL weekly)
    └── generate-index.py              (builds catalog-index.json from markdown files)
```

## Catalogs Included

### NIST Official (Tier 1)
- **SP 800-53 Rev 5.2.0** — Comprehensive security controls (1000+), 20 families. Latest 2026-12-10.
- **SP 800-171 Rev 3** — CUI (Controlled Unclassified Information) requirements, 97 controls, 17 families. May 2024.
- **SP 800-172 Rev 3** — Enhanced CUI (eCUI), higher assurance. May 2026.
- **NIST CSF 2.0** — Cybersecurity Framework (6 Functions, 22 Categories, 106 Subcategories).
- **AI Risk Management Framework** — Govern, Map, Measure, Manage functions for AI systems.
- **SP 800-218 v1.1** — Secure Software Development Framework (SSDF), 42+ tasks, 4 groups, 19 practices.

### AU/NZ Specific (Tier 2 — AU/NZ Regulatory Relevance)

#### Australian Information Security Manual (ISM)
- **NIST 800-53 ↔ AU ISM Mapping** — Cross-reference between US federal controls and AU government security requirements.
- **ASD Essential Eight Mitigations** — Australian Cyber Security Centre's top 8 mitigations (endpoint, email, web, OS patching, encryption, MFA, logging, incident response).
- **ACSC Guidance** — ACSC Cyber Security Centre recommendations aligned to control families.

#### New Zealand ISM
- **NZ ISM Alignment** — New Zealand Government's information security standard mapping.
- **NZ Privacy Act 2020** — Aligns to NIST controls relevant to privacy/personal data protection.

#### Fintech (AU/NZ Specific)
- **PCI DSS v4.0.1 (AU/NZ Considerations)** — Payment Card Industry standards; local bank/fintech adoption.
- **GLBA Equivalent (AU Privacy Act)** — US GLBA ↔ Australian Privacy Act / NZ Privacy Act equivalence.
- **NYDFS 23 NYCRR 500 (AU/NZ Applicability)** — Applies to AU/NZ fintech firms serving NY customers.

#### Government & Critical Infrastructure
- **AU Cyber Security Strategy** — Alignment to Australian Government cyber security priorities.
- **NZ Government Security & Privacy Principles** — Government data classification and security requirements.

### Community & International (Tier 3)
- **Grundschutz++ (BSI)** — German security controls (1,000+ measures), published in OSCAL September 2025.
- **CIS Controls** — Center for Internet Security top 20 controls, applicable globally.

---

## Catalog Format

Each markdown file follows this structure:

```markdown
# [Catalog Name]

**Version:** [version number]
**Published:** [YYYY-MM-DD]
**Authority:** [official source / vendor-sourced / community]
**OSCAL Status:** [official OSCAL | vendor mappings | not yet OSCAL]
**AU/NZ Relevance:** [High | Medium | Low | Not Applicable]

## Overview
[2-3 sentences: what is this catalog, who uses it, why it matters]

## Source
- **Official URL:** [link]
- **OSCAL XML:** [GitHub link or repo link]
- **OSCAL JSON:** [GitHub link]
- **Last Verified:** [YYYY-MM-DD]

## Coverage
- **Control Families:** [number and list]
- **Total Controls:** [number]
- **Key Domains:** [list of domains/families covered]

## AU/NZ Applicability

### Australia
- **Regulatory:** [ASD ISM, Privacy Act, Telco Act, etc.]
- **Industry Relevance:** [which AU industries/sectors use this?]
- **Compliance Context:** [how do AU orgs use this catalog?]

### New Zealand
- **Regulatory:** [NZ ISM, Privacy Act 2020, NZ Government Standards, etc.]
- **Industry Relevance:** [which NZ industries/sectors use this?]
- **Compliance Context:** [how do NZ orgs use this catalog?]

## Cross-References
- [Links to other related catalogs in this registry]
- [Mapping to other frameworks if applicable]

## Notes
[Any special considerations, caveats, or implementation guidance specific to AU/NZ]
```

---

## Usage

### For Compliance Implementers (AU/NZ Organizations)

1. **Find your regulatory requirement** in `metadata/au-nz-compliance-map.json`
2. **Look up the matching catalog** in `catalogs/AU-NZ/` or the mapping file
3. **Reference the OSCAL source** (XML/JSON) for machine-readable control definitions
4. **Cross-reference to NIST** (if needed) for broader context

### For Tool Builders
- Use `metadata/catalog-index.json` to programmatically discover catalogs
- Pull OSCAL XML/JSON from official GitHub sources
- Validate against OSCAL schema using scripts in `scripts/`

### For Auditors & Assessors
- Use cross-reference mappings to link audit findings to multiple frameworks simultaneously
- Reference AU/NZ applicability notes to contextualize controls for local audits

---

## Maintenance & Updates

### Weekly NIST Catalog Sync
```bash
python scripts/sync-nist-catalogs.py
```
Automatically pulls latest NIST OSCAL catalogs from GitHub and updates markdown files.

### Quarterly AU/NZ Compliance Review
- Check for new AU/NZ regulatory guidance
- Update fintech framework mappings
- Verify all OSCAL sources are still current

### Validation
```bash
python scripts/validate-catalogs.py
```
Ensures all OSCAL XML/JSON references are valid and accessible.

---

## Confidence & Authority Levels

| Level | Authority | OSCAL Status | AU/NZ Trust |
|-------|-----------|---|---|
| **Tier 1 (Official)** | NIST, CISA, government bodies | Official OSCAL XML/JSON | High; regulatory basis |
| **Tier 2 (Vendor-Sourced)** | Security vendors, compliance platforms | Vendor-created mappings | Medium; reference-only disclaimers |
| **Tier 3 (Community)** | Open-source, international standards bodies | Community OSCAL publications | Medium; monitoring for official adoption |

---

## Disclaimers

- **Fintech Mappings:** Vendor-sourced GLBA/PCI/ISO mappings are for reference only. Verify all fintech control mappings with your auditor before implementation. No liability.
- **AU/NZ Applicability:** This registry maps international standards to AU/NZ contexts. Consult with local compliance experts and regulatory bodies (ASD, NZIST, Privacy Commissioner) to confirm applicability.
- **Not Compliance Advice:** This is a curated reference database. Use it to inform compliance decisions, not as a substitute for professional compliance guidance.

---

## Contributing

See `CONTRIBUTING.md` for how to:
- Add new catalogs
- Update existing entries
- Propose AU/NZ regulatory mappings
- Submit OSCAL artifact types (profiles, components, etc.)

---

## Future Expansion

This registry is designed to grow:

- **Profiles:** OSCAL profiles (tailored control selections for specific use cases: fintech, healthcare, government)
- **Components:** OSCAL component definitions (how tools/platforms implement controls)
- **Assessment Plans & Results:** OSCAL assessment artifacts (how to measure/verify controls)
- **System Security Plans (SSPs):** OSCAL SSPs (how organizations document their control implementations)
- **Automation:** GitHub Actions to auto-sync NIST/CISA catalogs, validate OSCAL schema, generate reports

---

## Questions?

- **For catalog accuracy:** See `metadata/sources.json` for verification dates and source URLs
- **For AU/NZ applicability:** Consult the AU/NZ regulatory mapping in `metadata/au-nz-compliance-map.json`
- **For OSCAL technical details:** See official docs at [NIST OSCAL Project](https://pages.nist.gov/OSCAL/)

---

**Last Updated:** 2026-12-10
**Maintainer:** David Mitchell (Mantel Group)
**License:** CC0 (public domain reference database)
