# PHASE 1.1 ROADMAP: SOC 2 & Service Organization Controls
## Post-GA Expansion (Weeks 13–16, v1.1.0 Release)

**Timeline:** Weeks 13–16 (4 weeks post-Phase 1 GA launch)  
**Effort:** 1 FTE (Consultant #1) + 0.5 FTE (Consultant #2)  
**Budget:** $5–8K (minimal, mostly labor already allocated)  
**Success Criteria:** v1.1.0 release with ~50 SOC 2 controls under Fintech/ and ~45–55 CIRMP/AESCSF/SOCI controls under Government/

---

## RATIONALE: Why Phase 1.1?

### **Why SOC 2 Matters for Fintech**

Many Mantel's fintech customers operate as **Service Organizations** (payment processors, identity platforms, fraud detection services, etc.) and need SOC 2 attestations. SOC 2 controls are complementary to fintech controls:

- **Fintech Controls (Phase 1):** APRA CPS-234, AML/CFT, payment-specific, lending-specific
- **SOC 2 Controls (Phase 1.1):** Service organization trust principles (security, availability, processing integrity, confidentiality, privacy)

**Problem:** Fintech companies need BOTH fintech + SOC 2 controls in their compliance framework.  
**Solution:** v1.1 adds SOC 2 as a secondary control set, mapped to NIST 800-53 (like Phase 1 controls).

### **Why Not in Phase 1?**

Phased approach rationale:
1. **Faster time-to-market:** Phase 1 fintech-only ships in 12 weeks (vs. 16 weeks if including SOC 2)
2. **Prove MVP first:** Validate fintech controls work before expanding scope
3. **Customer feedback:** Get Phase 1 customer feedback (Weeks 7–12) before designing Phase 1.1
4. **Lower execution risk:** 2-domain release (fintech + SOC 2) is cleaner than 3-domain GA

### **Phasing Timeline**

```
Phase 1 (Weeks 1–12): Fintech MVP (v1.0.0) → GA Launch
Phase 1.1 (Weeks 13–16): Add SOC 2 (v1.1.0) → Iterative Release
Phase 2 (Weeks 17+): Component Library (Option 2) OR Workflow Integration (Option 7)
```

---

## PHASE 1.1 SCOPE: SOC 2, CIRMP & AESCSF (CIRMP clarified ✅)

### **SOC 2 Trust Principles (AICPA)**

**SOC 2 Control Categories** (mapping to NIST 800-53):

| SOC 2 Principle | Focus Area | Approx. Controls | NIST Families |
|---|---|---|---|
| **Security (CC)** | Access control, encryption, monitoring | 25–30 | AC, AT, AU, CP, IA, SC, SI |
| **Availability (A)** | System uptime, redundancy, disaster recovery | 10–15 | CP, CP |
| **Processing Integrity (PI)** | Data accuracy, completeness, authorization | 10–15 | AC, CA, SI |
| **Confidentiality (C)** | Data classification, access restrictions | 10–15 | AC, SC, SI |
| **Privacy (P)** | Personal data handling, consent, retention | 10–15 | CP, SC, SI |

**Total SOC 2 Controls:** ~50 controls (mapped to NIST 800-53)

### **CIRMP (Critical Infrastructure Risk Management Program)**

**CIRMP Definition:** Australia's Critical Infrastructure Risk Management Program under the Security of Critical Infrastructure Act (SOCI Act). Responsible entities managing critical infrastructure assets must adopt, maintain, and comply with a written risk management program.

**Applicability:**
- CIRMP applies to "responsible entities" of Australia's critical infrastructure across all covered sectors (energy, communications, transport, health, financial markets, etc.), as defined by the SOCI Act — it is a cross-sector program, not sector- or fintech-specific
- CIRMP covers critical infrastructure protection, risk assessment, incident response, and resilience
- It overlaps with (but is not limited to) sector baseline frameworks and is complementary to the ISM

**Phase 1.1 Scope:**
1. Download official CIRMP framework (from ACSC or Australian Cyber Security Centre)
2. Map CIRMP risk management components to NIST 800-53 families (CA, RA, IR, CP, CM)
3. Create ~25–30 CIRMP control definitions (risk assessment, mitigation, incident response, resilience)
4. Capture sector-agnostic implementation guidance (how responsible entities across critical-infrastructure sectors implement CIRMP) — do NOT narrow it to one industry
5. Design evidence templates (risk registers, incident logs, resilience test results)
6. Governance board approval (bi-weekly review)
7. Merge into v1.1.0 release alongside SOC 2

**Total CIRMP Controls:** ~25–30 controls (mapped to NIST 800-53)

### **AESCSF (Australian Energy Sector Cyber Security Framework)**

**AESCSF Definition:** Australian Energy Sector Cyber Security Framework. Provides cyber security guidelines and control frameworks for critical energy infrastructure assets (power generation, transmission, distribution, control systems). Addresses critical infrastructure protection and operational resilience in energy sector.

**Applicability:**
- AESCSF applies to operators of critical energy infrastructure: generation, transmission, distribution, market operators, and their control systems
- Energy retailers and market operators must align with AESCSF for critical infrastructure protection and operational resilience
- It applies to any organisation that operates or materially supports energy-sector critical infrastructure — scope is determined by the energy regulatory framework, not by the industry of a company supplying services

**Phase 1.1 Scope:**
1. Download official AESCSF framework (from ACSC or relevant energy regulator)
2. Map AESCSF control components to NIST 800-53 families (CA, SI, IA, AU, IR, CP, CM)
3. Create ~20–25 AESCSF control definitions (operational resilience, control system security, incident response, asset management)
4. Capture energy-sector implementation guidance (how energy operators and their material suppliers implement AESCSF) — do NOT tie it to the financial sector
5. Design evidence templates (operational logs, control system access logs, incident reports, resilience test results)
6. Governance board approval (bi-weekly review)
7. Merge into v1.1.0 release alongside SOC 2 + CIRMP

**Total AESCSF Controls:** ~20–25 controls (mapped to NIST 800-53)

---

**Total Phase 1.1 Controls:** ~95–105 controls (50 SOC 2 + 25–30 CIRMP + 20–25 AESCSF)

---

## PHASE 1.1 EXECUTION PLAN (Weeks 13–16)

### **Week 13: SOC 2 Source Analysis & Mapping**

**Owner:** Consultant #1 (Compliance Lead)  
**Task:** Download & validate official SOC 2 sources

- [ ] **Download AICPA SOC 2 Trust Services Criteria**
  - Official source: https://www.aicpa.org/soc2
  - Document: "Trust Service Principles, Criteria, and Illustrations for Security, Availability, Processing Integrity, Confidentiality, and Privacy"
  - Version: Latest (confirm date/version)

- [ ] **Map SOC 2 → NIST 800-53**
  - Create CSV: SOC 2 Control / Category / NIST 800-53 Family / Mapping Rationale
  - For each of 5 trust principles (Security, Availability, Processing Integrity, Confidentiality, Privacy)
  - Document any gaps (SOC 2 not in NIST, or vice versa)
  - Example mapping: "SOC 2 CC6.1 (Logical and Physical Access) → NIST AC-02, AC-03, AC-04"

- [ ] **Assess Applicability to Fintech Customers**
  - For each SOC 2 control: Does it apply to payment processors, neobanks, fintech platforms acting as service organisations?
  - Mark: APPLICABLE (all 3 fintech customer types), PARTIAL (1–2 types), NOT APPLICABLE (too generic)
  - Rationale: Why does this SOC 2 control matter to fintech customers (beyond generic service org requirements)?

**Deliverable:** SOC 2 Mapping Matrix (CSV, 50 controls × 7 columns)

---

### **Week 13: CIRMP Research & Framework Analysis**

**Owner:** Consultant #1  
**Task:** Download & validate official CIRMP framework

- [ ] **Download CIRMP Framework**
  - Official source: Australian Cyber Security Centre (ACSC) https://www.cyber.gov.au/
  - Document: Security of Critical Infrastructure (SOCI) Act + CIRMP guidance
  - Confirm: Version, publication date, which organisation types are "responsible entities" (cross-sector, per the SOCI Act)

- [ ] **Map CIRMP → NIST 800-53**
  - Create CSV: CIRMP Control / Category / NIST 800-53 Family / Mapping Rationale
  - Focus on NIST families: CA (security assessment), RA (risk assessment), IR (incident response), CP (contingency planning), CM (configuration management)
  - Document: Gaps between CIRMP and NIST (CIRMP not in NIST, or vice versa)
  - Example mapping: "CIRMP Risk Assessment" → NIST RA-02, RA-03, RA-05

- [ ] **Assess Applicability**
  - For each CIRMP control: Apply to the SOCI-Act responsible-entity definition (cross-sector critical infrastructure), not to any single industry
  - Mark: APPLICABLE (responsible entities across covered sectors), PARTIAL (only some sectors), NOT APPLICABLE (not critical-infrastructure)
  - Rationale: CIRMP is a cross-sector critical-infrastructure program; scope is set by the SOCI Act, not by the industry of the entity.

**Deliverable:** CIRMP Mapping Matrix (CSV, 25–30 controls × 7 columns)

---

### **Week 13: AESCSF Research & Framework Analysis**

**Owner:** Consultant #1  
**Task:** Download & validate official AESCSF framework

- [ ] **Download AESCSF Framework**
  - Official source: Australian Cyber Security Centre (ACSC) or relevant energy sector regulator
  - Document: Australian Energy Sector Cyber Security Framework, control guidelines
  - Confirm: Version, publication date, which energy operators and suppliers fall in scope

- [ ] **Map AESCSF → NIST 800-53**
  - Create CSV: AESCSF Control / Category / NIST 800-53 Family / Mapping Rationale
  - Focus on NIST families: CA (security assessment), SI (system integrity), IA (identification/auth), AU (audit), IR (incident response), CP (contingency planning), CM (configuration management)
  - Core AESCSF controls: operational resilience, control system security, incident response, asset management, supply chain security
  - Document: Gaps between AESCSF and NIST (overlaps with CIRMP or other catalogued critical-infrastructure frameworks?)
  - Example mapping: "AESCSF Operational Resilience" → NIST CP-02, CP-04; "AESCSF Control System Security" → NIST SI-04, SI-07

- [ ] **Assess Applicability & Overlap**
  - For each AESCSF control: Apply to energy-sector operators and their material suppliers (generation, transmission, distribution, market operators, control systems) per the energy regulatory framework
  - Mark: APPLICABLE (energy operator / material supplier of one), PARTIAL (only some energy functions), NOT APPLICABLE
  - **Overlap check:** Does AESCSF overlap with CIRMP or other catalogued critical-infrastructure frameworks?
  - Rationale: AESCSF is an energy-sector framework; scope is set by the energy regulatory framework (not by the industry of any supplier), and the regulator — not the registry — decides who must comply.

**Deliverable:** AESCSF Mapping Matrix (CSV, 20–25 controls × 7 columns)

---

### **Week 14: SOC 2, CIRMP & AESCSF Control Narratives & Implementation Guidance**

**Owner:** Consultant #1 + Consultant #2 (pair work)  
**Task:** Create SOC 2 + CIRMP + AESCSF control definitions, with implementation guidance kept appropriate to each framework's scope (SOC 2 → service orgs; CIRMP → cross-sector critical infrastructure; AESCSF → energy sector)

**SOC 2 Controls (50 controls, by trust principle):**
For each of 50 SOC 2 controls, create YAML definition (see example below for SOC 2-CC-01)

**CIRMP Controls (25–30 controls, by risk management component):**
For each of 25–30 CIRMP controls, create YAML definition (see example below for CIRMP-RA-01)

**AESCSF Controls (20–25 controls, by core control area):**
For each of 20–25 AESCSF controls, create YAML definition:

```yaml
control_id: AESCSF-OP-01
title: "Operational Resilience & Control System Security"
source: "Australian Energy Sector Cyber Security Framework"
nist_mapping: "CP-02, CP-04, SI-04, SI-07"
narrative: |
  Energy infrastructure operators must maintain operational resilience and 
  secure control systems (SCADA / OT) to prevent disruption to energy supply 
  and protect critical infrastructure from cyber threats.

implementation_guidance: |
  Generation / Transmission / Distribution Operator: Ensure 99.9%+ availability 
  of control-system functions. Implement redundant systems, failover 
  mechanisms, and tested disaster recovery plans. Harden SCADA/OT network 
  segregation (air-gapped or strongly access-controlled interfaces) and monitor 
  control-system integrity. Provide audit trails for regulatory compliance 
  (AEMO, AER, state/territory energy regulators, market operators).

  Material Supplier to an Energy Operator: Align security requirements with the 
  operator's control-system and data-integrity obligations. Apply segregated 
  or restricted access to any interface into energy operational technology, 
  maintain audit logs, and provide incident-response capabilities for any 
  service or integration that touches operational systems.

  Energy Market Participant: Ensure transactional integrity and resilience of 
  settlement and market functions during peak demand periods, with appropriate 
  access controls, monitoring, and incident response.

evidence_types:
  - Availability/uptime logs for control-system functions (target confirmation)
  - Disaster recovery test results (failover capability confirmed)
  - SCADA/OT network access logs (restricted to authorized personnel)
  - Control-system integrity/audit trail (transaction and command verification)
  - Incident response records (operational events, service disruptions, resolution)
```

**Deliverable:** 50 SOC 2 + 25–30 CIRMP + 20–25 AESCSF Control YAML definitions + Evidence templates (~95–105 controls total)

---

### **Week 14: Evidence Templates for SOC 2**

**Owner:** Consultant #2  
**Task:** Design evidence templates for SOC 2 controls

For each SOC 2 control, identify evidence types:
- Logs (automated, continuous)
- Policies (manual, periodic review)
- Audit reports (3rd party or internal, annual or on-demand)

Example for SOC 2-CC-01 (Logical/Physical Access):
```
Evidence Type 1: MFA Integration Logs
  Source: Identity platform (Okta, Microsoft Entra, AWS Cognito)
  Frequency: Continuous
  Example: "user_id=12345, mfa_status=VERIFIED, mfa_method=TOTP, timestamp=2024-01-15T14:32Z"
  Validation: 100%+ of users with MFA enabled

Evidence Type 2: Access Control Policy
  Source: Compliance documentation (Confluence, GitHub Wiki)
  Frequency: Annual review + sign-off
  Example: "Logical Access Policy v2.0, approved by CISO, 2024-01-15"
  Validation: Policy signed, dated, reviewed within 12 months

Evidence Type 3: Access Review Audit
  Source: Internal audit or 3rd-party auditor
  Frequency: Quarterly (minimum)
  Example: "Q4 2024 Access Review: Sampled 50 active users, confirmed RBAC alignment, 0 excess permissions"
  Validation: Audit report signed, covers representative sample, no major findings
```

**Deliverable:** SOC 2 Evidence Template Library (CSV)

---

### **Week 15: Governance Board Review & Approval**

**Owner:** Consultant #1 (Chair), Consultant #2  
**Task:** Get governance board approval for SOC 2 controls

**Bi-weekly Governance Board Meeting (Week 15):**
- Review 50 SOC 2 controls (10–15 per session, spread over 2–3 meetings)
- Approval checklist (per framework):
  - [ ] Is this control from an authoritative source? (AICPA SOC 2; ASD/ACSC for CIRMP; energy regulator for AESCSF)
  - [ ] Is the applicability scoped correctly for the framework? (SOC 2 → service orgs; CIRMP → cross-sector critical infrastructure; AESCSF → energy sector)
  - [ ] Is the NIST mapping accurate?
  - [ ] Are evidence templates realistic?
  - [ ] Is the implementation guidance clear and correct for the framework's actual scope (not tied to one industry)?
- Approved controls → merge to GitHub branch `feature/soc2-v1.1`
- Rejected controls → revise + re-submit

**Deliverable:** Governance board meeting notes + approved control list (100% approval required for GA)

---

### **Week 15: Integration into Main Catalog**

**Owner:** Consultant #1 (or Python dev, if available)  
**Task:** Merge Phase 1.1 controls into the control-layer registry, keeping each framework in its own sector dir

Framework placement (NOT all under fintech — CIRMP/AESCSF/SOCI are critical-infrastructure & energy controls, they live under Government/ per the registry's canonical layout):

```
catalogs/
├── Fintech/
│   └── fintech-controls-v1.1/          # NEW — SOC 2 service-org overlay
│       ├── fintech-controls.yaml       # original fintech controls from v1.0 (unchanged)
│       └── soc2-controls.yaml          # NEW: 50 SOC 2 (AICPA TSC) controls
├── Government/
│   ├── cirmp-controls.yaml             # NEW: CIRMP ~25-30 controls (SOCI Act program)
│   ├── soci-act.md                     # NEW: SOCI Act reference card (legislation)
│   └── aescsf-controls.yaml            # NEW: AESCSF ~20-25 controls (energy sector)
└── control-sources.csv                 # UPDATED: include SOC 2 + CIRMP + AESCSF sources
```

- [ ] **Update semantic version**
  - v1.0.0 → v1.1.0 (minor release: added SOC 2 controls, non-breaking)
  - Git tag: `v1.1.0-rc.1` (release candidate for final review)

- [ ] **Update catalog metadata**
  - `catalog-index.json`: Add SOC 2 entry under Fintech; CIRMP/AESCSF/SOCI entries under Government
  - `au-nz-compliance-map.json`: Add SOC 2 + CIRMP + AESCSF coverage (all `[illustrative]`)
  - `sources.json`: Add AICPA SOC 2, SOCI Act, and AESCSF source references

- [ ] **OSCAL schema validation**
  - Run oscal-cli validation on all new controls
  - Ensure backward compatibility (Phase 1 fintech controls unaffected)

**Deliverable:** v1.1.0 release with SOC 2 under Fintech + CIRMP/AESCSF/SOCI under Government + git commit

---

### **Week 16: Testing, Refinement, & GA Release**

**Owner:** Both Consultants + Governance Board  
**Task:** Final review, testing, and v1.1.0 release

- [ ] **Internal Beta Testing** (Consultant #2 leads)
  - Test v1.1.0 catalog with 2–3 service org customers (neobanks that need SOC 2)
  - Feedback: Are SOC 2 controls clear? Are evidence templates realistic?
  - Refinement: Fix any gaps or unclear guidance

- [ ] **Documentation Updates**
  - README.md: Add SOC 2 scope + coverage
  - GETTING-STARTED-FINTECH.md: Add SOC 2 reference
  - Create new: GETTING-STARTED-SOC2.md (how to use SOC 2 controls)

- [ ] **Release Notes (v1.1.0)**
  - What's new: "Added 50 SOC 2 controls (AICPA Trust Services Criteria) + 50 evidence templates"
  - Breaking changes: None (backward compatible with v1.0.0)
  - Known limitations: (if any, e.g., "AESCSF applicability limited to energy-sector operators and their material suppliers")

- [ ] **v1.1.0 GA Release**
  - Git tag: `v1.1.0` (final release)
  - Announce: Blog post, LinkedIn, fintech community
  - Messaging: "Fintech MVP now includes Service Organization (SOC 2) controls"

**Deliverable:** v1.1.0 release + documentation + public announcement

---

## PHASE 1.1 MILESTONES & SUCCESS CRITERIA

| Milestone | Timeline | Gate | Approval |
|-----------|----------|------|----------|
| **SOC 2, CIRMP & AESCSF Source & Mapping** | End of Week 13 | Governance board review | SOC 2 + CIRMP + AESCSF mapping rationale approved |
| **Control Definitions & Guidance** | End of Week 14 | Governance board review | 95–105 control definitions approved |
| **Governance Board Approval** | Week 15 | Consensus vote | 100% of SOC 2 + CIRMP + AESCSF controls approved |
| **Catalog Integration** | End of Week 15 | OSCAL validation pass | v1.1.0-rc.1 builds without errors |
| **Internal Beta Testing** | End of Week 15 | Customer feedback | 4.0+/5 on control clarity + evidence usefulness |
| **v1.1.0 GA Release** | End of Week 16 | Leadership approval | Public announcement + GitHub release tag |

**Success Criteria (Phase 1.1 Completion):**
- ✅ 95–105 controls curated + approved + released (50 SOC 2 + 25–30 CIRMP + 20–25 AESCSF)
- ✅ Evidence templates validated in customer beta
- ✅ OSCAL schema validation passes (100%)
- ✅ v1.1.0 public release on schedule (Week 16)
- ✅ Customer/analyst feedback positive (4.0+/5)

---

## BUDGET & RESOURCE ALLOCATION

| Resource | Phase 1.1 Allocation | Cost |
|----------|---|---|
| **Consultant #1** | 1 FTE (Weeks 13–16) | Included in Phase 1 payroll (ongoing) |
| **Consultant #2** | 0.5 FTE (Weeks 13–16) | Included in Phase 1 payroll (ongoing) |
| **Python Dev** | 0 FTE (not needed; Phase 2 PoC complete) | — |
| **Tools & Infrastructure** | AICPA SOC 2 doc access, GitHub | $0–500 (minimal) |
| **Testing/Validation** | 1–2 fintech customers (beta testers) | $0 (goodwill/relationship building) |
| **Total Incremental Cost** | — | **$500–1K** (mostly Consultant labor already budgeted) |

**Timeline vs. Phase 2:**
- Phase 1.1 runs Weeks 13–16 (4 weeks post-GA)
- Phase 2 (Component Library or Workflow Integration) starts Week 17
- **No delay to Phase 2:** Phase 1.1 is parallel to Phase 2 planning (not sequential)

---

## NEXT STEPS

**Before Phase 1 GA (Week 12):**
1. [x] Confirm Phase 1.1 scope (this document)
2. [x] Clarify CIRMP: confirmed as Critical Infrastructure Risk Management Program (Australia's SOCI Act) and in Phase 1.1 scope — see Decision Record
3. [ ] Get governance board buy-in on Phase 1.1 timeline (Weeks 13–16)

**After Phase 1 GA (Week 13):**
1. [ ] Download AICPA SOC 2 Trust Services Criteria
2. [ ] Download CIRMP documentation (once clarified)
3. [ ] Begin SOC 2 source analysis + mapping (Consultant #1)
4. [ ] Execute Week 13–16 roadmap as planned

**CLARIFIED ✅:**
- **CIRMP:** Critical Infrastructure Risk Management Program (Australia's Security of Critical Infrastructure Act). AU/NZ-specific to Australia; confirmed in Phase 1.1 scope; ~25–30 controls mapped to NIST 800-53 (CA, RA, IR, CP, CM). Full definition + cross-sector applicability in the "CIRMP" section above.

---

**Prepared by:** Hermes Agent  
**Version:** 1.0  
**Date:** 2026-12-10  
**Status:** ✅ Approved (Option B: Defer SOC 2 to Phase 1.1, v1.1.0 release Weeks 13–16)  
**Assumption:** Phase 1.1 runs parallel to Phase 2 planning; no delay to Phase 2 start (Week 17)
