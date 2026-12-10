# PHASE 1.1 ROADMAP: SOC 2 & Service Organization Controls
## Post-GA Expansion (Weeks 13–16, v1.1.0 Release)

**Timeline:** Weeks 13–16 (4 weeks post-Phase 1 GA launch)  
**Effort:** 1 FTE (Consultant #1) + 0.5 FTE (Consultant #2)  
**Budget:** $5–8K (minimal, mostly labor already allocated)  
**Success Criteria:** v1.1.0 release with ~50 SOC 2 controls integrated into fintech catalog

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

## PHASE 1.1 SCOPE: SOC 2 & CIRMP (Once Clarified)

### **SOC 2 Trust Principles (AICPA)**

[Note: Confirm CIRMP definition — if CIRMP is a specific AU/NZ framework, we'll add it here]

**SOC 2 Control Categories** (mapping to NIST 800-53):

| SOC 2 Principle | Focus Area | Approx. Controls | NIST Families |
|---|---|---|---|
| **Security (CC)** | Access control, encryption, monitoring | 25–30 | AC, AT, AU, CP, IA, SC, SI |
| **Availability (A)** | System uptime, redundancy, disaster recovery | 10–15 | CP, CP |
| **Processing Integrity (PI)** | Data accuracy, completeness, authorization | 10–15 | AC, CA, SI |
| **Confidentiality (C)** | Data classification, access restrictions | 10–15 | AC, SC, SI |
| **Privacy (P)** | Personal data handling, consent, retention | 10–15 | CP, SC, SI |

**Total Phase 1.1 Controls:** ~50 SOC 2 controls (mapped to NIST 800-53)

### **CIRMP (Critical Infrastructure Risk Management Program)**

**CIRMP Definition:** Australia's Critical Infrastructure Risk Management Program under the Security of Critical Infrastructure Act (SOCI Act). Responsible entities managing critical infrastructure assets must adopt, maintain, and comply with a written risk management program.

**Applicability to Fintech:**
- Fintech companies involved in critical infrastructure (payment systems, settlement networks, banking platforms) are "responsible entities" under SOCI Act
- CIRMP applies to critical infrastructure protection, risk assessment, incident response, and resilience
- Complementary to fintech compliance controls (CPS-234, PCI, AML/CFT)

**Phase 1.1 Scope:**
1. Download official CIRMP framework (from CISA or Australian Cyber Security Centre)
2. Map CIRMP risk management components to NIST 800-53 families (CA, RA, IR, CP, CM)
3. Create ~25–30 CIRMP control definitions (risk assessment, mitigation, incident response, resilience)
4. Add fintech-specific guidance (how payment processors, neobanks, fintech platforms implement CIRMP)
5. Design evidence templates (risk registers, incident logs, resilience test results)
6. Governance board approval (bi-weekly review)
7. Merge into v1.1.0 release alongside SOC 2

**Total Phase 1.1 Controls:** ~75 controls (50 SOC 2 + 25 CIRMP)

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

- [ ] **Assess Fintech Applicability**
  - For each SOC 2 control: Feasible for payment processors, neobanks, fintech platforms?
  - Mark: APPLICABLE (all 3 fintech types), PARTIAL (1–2 types), NOT APPLICABLE (too generic)
  - Rationale: Why is this SOC 2 control relevant to fintech (beyond generic service org requirements)?

**Deliverable:** SOC 2 Mapping Matrix (CSV, 50 controls × 7 columns)

---

### **Week 13: CIRMP Research & Framework Analysis**

**Owner:** Consultant #1  
**Task:** Download & validate official CIRMP framework

- [ ] **Download CIRMP Framework**
  - Official source: Australian Cyber Security Centre (ACSC) https://www.cyber.gov.au/
  - Document: Security of Critical Infrastructure (SOCI) Act + CIRMP guidance
  - Confirm: Version, publication date, applicability to fintech

- [ ] **Map CIRMP → NIST 800-53**
  - Create CSV: CIRMP Control / Category / NIST 800-53 Family / Mapping Rationale
  - Focus on NIST families: CA (security assessment), RA (risk assessment), IR (incident response), CP (contingency planning), CM (configuration management)
  - Document: Gaps between CIRMP and NIST (CIRMP not in NIST, or vice versa)
  - Example mapping: "CIRMP Risk Assessment" → NIST RA-02, RA-03, RA-05

- [ ] **Assess Fintech Applicability**
  - For each CIRMP control: Feasible for payment processors, neobanks, fintech platforms?
  - Mark: APPLICABLE (all 3 fintech types), PARTIAL (1–2 types), NOT APPLICABLE
  - Rationale: Why is this CIRMP control relevant to fintech (beyond generic critical infrastructure)?

**Deliverable:** CIRMP Mapping Matrix (CSV, 25–30 controls × 7 columns)

---

### **Week 14: SOC 2 & CIRMP Control Narratives & Fintech Guidance**

**Owner:** Consultant #1 + Consultant #2 (pair work)  
**Task:** Create SOC 2 + CIRMP control definitions (similar to Phase 1 fintech controls)

**SOC 2 Controls (25 controls, by trust principle):**
For each of 50 SOC 2 controls, create YAML definition (see example below for SOC 2-CC-01)

**CIRMP Controls (25–30 controls, by risk management component):**
For each of 25–30 CIRMP controls, create YAML definition:

```yaml
control_id: CIRMP-RA-01
title: "Critical Infrastructure Risk Assessment"
source: "Australian SOCI Act, CIRMP Guidance"
nist_mapping: "RA-02, RA-03, RA-05"
narrative: |
  Responsible entities must conduct comprehensive risk assessments of 
  critical infrastructure assets, identifying threats, vulnerabilities, 
  and mitigation strategies.
  
  For fintech: Risk assessment is critical for payment systems, 
  settlement networks, banking platforms identified as critical infrastructure.

fintech_implementation: |
  Payment Processor: Annual risk assessment of payment processing pipeline 
  (data ingestion → validation → routing → settlement). Include threat model 
  (fraud, cyber-attack, outage), vulnerability scan, impact analysis.
  
  Neobank: Risk assessment of core banking system, identity platform, 
  fund transfer network. Include business continuity risk, data breach risk, 
  operational resilience.
  
  Fintech Platform: Risk assessment of lending/BNPL platform, borrower data, 
  credit decisioning system. Include algorithmic risk, credit risk, fraud risk.

evidence_types:
  - Risk assessment report (annual, signed by CISO/compliance officer)
  - Risk register (threats, vulnerabilities, mitigations, owner, status)
  - Threat model documentation (attack trees, vectors, impact)
  - Vulnerability scan results (penetration test, security audit)
  - Risk mitigation evidence (controls in place, testing results)
```

**Deliverable:** 50 SOC 2 Control YAML definitions + 25–30 CIRMP Control YAML definitions + Evidence templates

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
- Approval checklist (same as Phase 1):
  - [ ] Is this control from an authoritative source? (AICPA SOC 2)
  - [ ] Is this control relevant to fintech? (payment processors, neobanks, fintech platforms)
  - [ ] Is the NIST mapping accurate?
  - [ ] Are evidence templates realistic?
  - [ ] Is the fintech implementation guidance clear?
- Approved controls → merge to GitHub branch `feature/soc2-v1.1`
- Rejected controls → revise + re-submit

**Deliverable:** Governance board meeting notes + approved control list (100% approval required for GA)

---

### **Week 15: Integration into Main Catalog**

**Owner:** Consultant #1 (or Python dev, if available)  
**Task:** Merge SOC 2 controls into fintech catalog

- [ ] **Update catalog structure**
  ```
  catalogs/fintech-controls-v1.0/
  ├── catalogs/fintech-controls-v1.1/  # NEW
  │   ├── fintech-controls.yaml (original fintech controls from v1.0)
  │   ├── soc2-controls.yaml (NEW: 50 SOC 2 controls)
  │   ├── cirmp-controls.yaml (NEW: IF applicable, ~20-30 controls)
  │   ├── control-sources.csv (UPDATED: include SOC 2 + CIRMP)
  │   └── README.md (UPDATED: scope + contents)
  ```

- [ ] **Update semantic version**
  - v1.0.0 → v1.1.0 (minor release: added SOC 2 controls, non-breaking)
  - Git tag: `v1.1.0-rc.1` (release candidate for final review)

- [ ] **Update catalog metadata**
  - `catalog-index.json`: Add SOC 2 catalog entry
  - `au-nz-compliance-map.json`: Add SOC 2 coverage (if relevant to AU/NZ)
  - `sources.json`: Add AICPA SOC 2 source reference

- [ ] **OSCAL schema validation**
  - Run oscal-cli validation on all new controls
  - Ensure backward compatibility (Phase 1 fintech controls unaffected)

**Deliverable:** v1.1.0 catalog with SOC 2 controls integrated + git commit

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
  - Known limitations: (if any, e.g., "CIRMP controls pending clarification")

- [ ] **v1.1.0 GA Release**
  - Git tag: `v1.1.0` (final release)
  - Announce: Blog post, LinkedIn, fintech community
  - Messaging: "Fintech MVP now includes Service Organization (SOC 2) controls"

**Deliverable:** v1.1.0 release + documentation + public announcement

---

## PHASE 1.1 MILESTONES & SUCCESS CRITERIA

| Milestone | Timeline | Gate | Approval |
|-----------|----------|------|----------|
| **SOC 2 Source & Mapping** | End of Week 13 | Governance board review | SOC 2 mapping rationale approved |
| **SOC 2 Narratives & Guidance** | End of Week 14 | Governance board review | 50 control definitions approved |
| **Governance Board Approval** | Week 15 | Consensus vote | 100% of SOC 2 controls approved |
| **Catalog Integration** | End of Week 15 | OSCAL validation pass | v1.1.0-rc.1 builds without errors |
| **Internal Beta Testing** | End of Week 15 | Customer feedback | 4.0+/5 on control clarity + evidence usefulness |
| **v1.1.0 GA Release** | End of Week 16 | Leadership approval | Public announcement + GitHub release tag |

**Success Criteria (Phase 1.1 Completion):**
- ✅ 50 SOC 2 controls curated + approved + released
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
1. [ ] Confirm Phase 1.1 scope (this document)
2. [ ] Clarify CIRMP: What is it? Should it be in Phase 1.1?
3. [ ] Get governance board buy-in on Phase 1.1 timeline (Weeks 13–16)

**After Phase 1 GA (Week 13):**
1. [ ] Download AICPA SOC 2 Trust Services Criteria
2. [ ] Download CIRMP documentation (once clarified)
3. [ ] Begin SOC 2 source analysis + mapping (Consultant #1)
4. [ ] Execute Week 13–16 roadmap as planned

**Definition Needed:**
- **CIRMP:** Please clarify definition + relevance to fintech + official source (URL)
  - Is it AU/NZ specific?
  - Should it be in Phase 1.1 scope?
  - What's the size (20 controls? 50 controls?)

---

**Prepared by:** Hermes Agent  
**Version:** 1.0  
**Date:** 2026-12-10  
**Status:** ✅ Approved (Option B: Defer SOC 2 to Phase 1.1, v1.1.0 release Weeks 13–16)  
**Assumption:** Phase 1.1 runs parallel to Phase 2 planning; no delay to Phase 2 start (Week 17)
