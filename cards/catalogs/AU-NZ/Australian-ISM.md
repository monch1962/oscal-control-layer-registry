# Australian Information Security Manual (ISM)

**[shipped]** — reference card + vendored **official ASD ISM OSCAL catalog** at `oscal/ism.catalog.oscal.json` (CC-BY-4.0).

**Version:** ISM OSCAL release **2026.09.4** (based on the September 2026 ISM; OSCAL v1.1.2)
**Published:** 2026-09-03 (OSCAL catalog); ISM updated continuously by ASD/ACSC
**Authority:** Australian Signals Directorate (ASD) — Australian Cyber Security Centre (ACSC)
**OSCAL Status:** Official OSCAL catalog (ASD publishes the ISM in OSCAL since 2023) — vendored CC-BY-4.0, OSCAL v1.1.2, 1192 controls, ids `ism-####`
**AU/NZ Relevance:** 🔴 CRITICAL (Australia), 🟡 MEDIUM (New Zealand)

## Overview

The Australian Information Security Manual (ISM) is the Australian Government's prescriptive security manual, defining security objectives and practices for information systems. It is mandatory for Australian Government agencies and strongly recommended for industry and critical infrastructure. The ISM is closely aligned with NIST SP 800-53 but includes Australian-specific requirements (privacy, compliance, incident reporting).

## Source

- **Official URL:** https://www.asd.gov.au/information-security-manual
- **Official OSCAL:** https://www.cyber.gov.au/ism/oscal — mirror: `https://github.com/AustralianCyberSecurityCentre/ism-oscal` (MIT-mirrored; catalog is CC-BY-4.0)
- **ISM Governance:** Australian Cyber Security Centre (ACSC)
- **OSCAL URL:** https://raw.githubusercontent.com/AustralianCyberSecurityCentre/ism-oscal/main/ISM_catalog.json (official ASD ISM OSCAL, CC-BY-4.0, pinned `2026.09.4`); vendored copy at `oscal/ism.catalog.oscal.json`
- **Last Verified:** 2026-12-12
- **Update Frequency:** Rolling updates; major guidance changes quarterly

## Coverage

- **Sections:** 10 key security objectives
  1. Information Security Governance
  2. Personnel Security
  3. Physical Security
  4. Cryptography and Key Management
  5. Communications and Operations
  6. Access Control
  7. System Development and Acquisition
  8. Operational Management
  9. Incident Response
  10. Compliance and Oversight

- **Guidance Type:** Prescriptive (must/should/consider format)
- **Scope:** All Australian Government agencies; voluntary adoption by industry/critical infrastructure

## AU/NZ Applicability

### Australia
- **Regulatory Status:** MANDATORY for Australian Government agencies; voluntary for industry (but expected for defense contractors, critical infrastructure, financial services)
- **Industry Adoption:**
  - **Government:** 100% (mandatory)
  - **Defense Contractors:** >90% (via ASD accreditation programs)
  - **Critical Infrastructure:** >70% (telecommunications, energy, water, financial)
  - **Financial Services:** >50% (adopted alongside ISO 27001 and PCI DSS)
- **Compliance Context:**
  - ISM is the baseline security requirement
  - ASD Essential Eight are top-priority mitigations
  - ISM + Essential Eight together form AU government security posture
  - Organizations integrate ISM with PCI DSS (payment), GLBA (US customers), ISO 27001 (certification)

### New Zealand
- **Regulatory Status:** Voluntary; NZ has its own ISM. ISM is referenced by some NZ organizations serving AU customers or AU parent companies.
- **Industry Adoption:** Limited direct adoption; NZ organizations primarily follow NZ ISM or ISO 27001.
- **Usefulness for NZ:** Medium; useful for NZ defense contractors serving AU/US customers or NZ cloud providers serving AU government.

## Cross-References

### Mapping to NIST Frameworks
- **NIST SP 800-53:** ~95% alignment. ISM controls map 1:1 to 800-53 control families. ISM is closely based on 800-53 with Australian customizations.
- **NIST CSF 2.0:** Complementary; ISM is control-based; CSF is function-based (Identify, Protect, Detect, Respond, Recover, Govern).

### Mapping to AU Frameworks
- **ASD Essential Eight:** Essential Eight are top-priority mitigations from ISM. Essential Eight + ISM together = comprehensive AU government security posture.
- **Privacy Act 1988:** ISM includes privacy controls aligned to Australian Privacy Principles.

### Mapping to Fintech Frameworks
- **PCI DSS v4.0.1:** Complementary. ISM is broader; PCI DSS is narrowly focused on payment card security. AU fintech firms often implement both.
- **ISO 27001:2022:** Different approach; ISM is prescriptive (must/should), ISO is outcomes-focused. Many AU organizations use both.

## Key Characteristics

- **Prescriptive:** ISM uses "must/should/consider" language; more directive than ISO 27001.
- **Australian-Focused:** Includes AU-specific requirements (Privacy Act compliance, Australian Data Sovereignty, incident reporting to ACSC).
- **Regularly Updated:** ASD updates ISM guidance ongoing (not tied to major version releases like NIST 800-53).
- **Essential Eight Priority:** ASD emphasizes top 8 mitigations as highest priority.
- **Government-Endorsed:** ASD is the official steward; ISM is the baseline for AU government security.

## Notes — official ISM OSCAL

ASD/ACSC publishes the ISM itself as an **official OSCAL catalog** (since 2023, current release **2026.09.4**, OSCAL v1.1.2) with `ism-####` control ids and per-control label/class props, plus illustrative profiles and resolved-profile catalogs for each classification level (NON-CLASSIFIED / OFFICIAL:Sensitive / PROTECTED / SECRET / TOP SECRET) and for **Essential Eight Maturity Levels 1–3**. This registry vendors that official catalog (CC-BY-4.0) at `oscal/ism.catalog.oscal.json` as the machine-verified ISM spine for its AU crosswalks (e.g. the APP→ISM and PSPF→ISM mappings). The catalog text is CC-BY (attribution to ASD); the Coat of Arms and ASD logo are excluded from that licence.

### For AU Organizations
- **Government Agencies:** ISM is mandatory. Use in conjunction with agency-specific guidance and RMF processes.
- **Defense Contractors:** ISM + ASD accreditation (Cyber 1.0, Cyber 2.0) are essential for AU government contracts.
- **Financial Services:** Useful as baseline; integrate with PCI DSS (cards), GLBA (US customers), ISO 27001 (certification).
- **Critical Infrastructure:** Essential Infra providers often follow ISM or sector-specific guidance (ACSC Critical Infrastructure guidance).

### For NZ Organizations
- **If AU Customers:** Use ISM to demonstrate alignment for AU government contracts or AU parent company requirements.
- **If US Federal Customers:** Use FedRAMP or NIST 800-53 instead of ISM.

### Implementation Considerations
- **Effort:** Moderate; 100-200 controls depending on scope. Implementation 3-6 months for most organizations.
- **Tools:** Many AU compliance tools support ISM mapping (RegScale, GovReady-Q, ServiceNow).
- **Assessment:** ACSC provides assessment guidance; external assessments available from ACSC-endorsed assessors.
- **Certification:** No formal "ISO 27001-style" certification for ISM. Assessment is against ISM baseline + agency-specific requirements.

## ASD Essential Eight Mitigations

The Australian Cyber Security Centre (ACSC) identifies the **Essential Eight** as the top-priority mitigations:

1. **Application Whitelisting** — Allow only approved applications
2. **Patch Applications** — Keep software patched and up-to-date
3. **Configure Microsoft Office Macro Settings** — Disable macros in Office
4. **User Application Hardening** — Harden web browsers and email clients
5. **Disable Unnecessary Microsoft Excel Macros** — Prevent macro execution
6. **Restrict Administrative Privileges** — Limit admin access to essential staff
7. **Patch Operating System** — Keep OS patched and current
8. **Encryption of Data-in-Transit and Data-at-Rest** — Encrypt sensitive data

**Note:** Essential Eight are top-priority; ISM provides comprehensive coverage beyond Essential Eight.

## Related Resources

- [ASD Information Security Manual (ISM)](https://www.asd.gov.au/information-security-manual)
- [ASD Essential Eight Maturity Model](https://www.cyber.gov.au/resources-business-and-government/essential-eight-maturity-model)
- [ACSC Cyber Security Centre](https://www.cyber.gov.au/)
- [NIST 800-53 ↔ ISM Mapping (Community)](https://github.com/usnistgov/OSCAL/issues)

---

**Disclaimer:** This entry is a reference guide. For AU Government compliance, consult ASD directly and your agency's security policies. For industry/critical infrastructure, consult ACSC guidance and your sector regulator.

**Last Updated:** 2026-12-10
