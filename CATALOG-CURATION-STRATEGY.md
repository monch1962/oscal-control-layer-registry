# PHASE 2 DELIVERABLE: CATALOG CURATION STRATEGY
## Fintech Control Catalog Design & Source Mapping for Phase 1

**Purpose:** Define HOW Phase 1 will curate fintech controls (which sources, mapping rationale, validation approach)  
**Owner:** Compliance Consultant #1 (leads curation), Compliance Consultant #2 (validates against fintech architecture)  
**Timeline:** Weeks 1–6 of Phase 1 (control design & mapping); Weeks 7–12 (refinement & customer feedback)

---

## TABLE OF CONTENTS

1. [Control Catalog Overview](#control-catalog-overview)
2. [Trusted Sources & Authority Hierarchy](#trusted-sources--authority-hierarchy)
3. [Control Curation Process](#control-curation-process)
4. [Fintech Control Domains (8 Categories, 175 Controls)](#fintech-control-domains-8-categories-175-controls)
5. [Mapping Methodology (CPS-234 → NIST 800-53)](#mapping-methodology-cps-234--nist-800-53)
6. [Evidence Templates & Validation](#evidence-templates--validation)
7. [Versioning & Update Cadence](#versioning--update-cadence)
8. [Governance Board & Review Process](#governance-board--review-process)

---

## CONTROL CATALOG OVERVIEW

### **What We're Building (Phase 1)**

**Fintech Control Catalog v1.0**
- **Scope:** 150–200 controls for payment processors, neobanks, fintechs (AU/NZ primary)
- **Format:** OSCAL Catalog (JSON/YAML) + Markdown narratives
- **Coverage:** AML, fraud, KYC, wire transfers, data privacy, access control, audit logging, incident response
- **Authority:** Based on APRA CPS-234, FATF 40 Recs, PCI DSS v4, NIST 800-53, internal Mantel IP
- **Audience:** Mantel consultants (internal IP engine), fintech customers (compliance guide), regulators (Mantel authority)

### **Why This Matters**

**Problem:** Fintech compliance today is a patchwork.
- APRA CPS-234 (AU fintech regulation) exists but NOT in OSCAL format
- PCI DSS v4 official OSCAL coming 2026, but not fintech-specific
- NIST 800-53 is US-centric (not tailored to Australian fintech context)
- No single reference for "fintech controls in OSCAL" = consultants duplicate work for every project

**Solution:** Mantel builds the reference.
- One curated fintech control catalog (CPS-234 → 800-53 mapping)
- Reusable across all fintech customer engagements
- Becomes Mantel's defensible IP (encodes fintech compliance expertise)
- Positions Mantel as fintech OSCAL authority (market differentiation)

---

## TRUSTED SOURCES & AUTHORITY HIERARCHY

### **Source Hierarchy (Used in Curation)**

| Rank | Source | Authority | OSCAL Status | Phase 1 Use |
|------|--------|-----------|---|---|
| **1** | NIST SP 800-53 Rev. 5.2.0 | Official US security controls (federal standard) | ✅ Official OSCAL v1.2.0 | Base catalog; map fintech controls to 800-53 families |
| **2** | APRA CPS-234 | Official AU fintech regulation (binding for AU banks) | ❌ No official OSCAL | Custom mapping (Mantel IP); core of fintech MVP |
| **3** | FATF 40 Recommendations | International AML/CFT standard (endorsed by G20) | ❌ No OSCAL | Custom synthesis; AML/CFT controls mapping |
| **4** | PCI DSS v4.0 | Payment card industry standard (de facto for payment processors) | ⚠️ PoC OSCAL (official TBD 2026) | Reference; wait for official OSCAL before full mapping |
| **5** | FedRAMP Baselines | US federal cloud security (reference for profile structure) | ✅ Official OSCAL | Reference for control family organization |
| **6** | Australian ISM | Australian information security manual (AU national baseline) | ⚠️ OSCAL in progress | Reference; align with AU compliance context |
| **7** | NZ ISM** | NZ information security manual (NZ national baseline) | ⚠️ OSCAL in progress | Reference; align with NZ compliance context |
| **8** | Mantel Internal IP | Fintech compliance expertise from client engagements | — | Synthetic controls (not in frameworks above) |

### **Why This Hierarchy Matters**

- **Rank 1–2:** NIST 800-53 is globally trusted; APRA CPS-234 is AU legal requirement (must include both)
- **Rank 3–4:** FATF & PCI are de facto standards (fintech cannot ignore them)
- **Rank 5–7:** References for alignment + regulatory context
- **Rank 8:** Defensible IP (Mantel's fintech expertise differentiates)

### **Example: "Real-time Transaction Monitoring" Control**

| Requirement | Source | Mapping |
|---|---|---|
| **"Real-time transaction monitoring"** | APRA CPS-234 (Sect. 11.2) | Detect suspicious patterns in <1 second |
| **Maps to NIST 800-53?** | SI-04 (Information System Monitoring) | "The organization monitors the information system... for unusual activity" |
| **Fintech-specific guidance** | Mantel IP | "Use Stripe Radar, AWS Fraud Detector, or custom ML; alert >$10K transactions, velocity spikes, geographic anomalies" |

---

## CONTROL CURATION PROCESS

### **Phase 1 Curation Workflow (Weeks 1–6)**

**Step 1: Source Document Assembly (Week 1, Consultant #1)**

```
Gather official documents:
├─ NIST 800-53 Rev. 5.2.0 (PDF + OSCAL download from https://csrc.nist.gov/)
├─ APRA CPS-234 (PDF from https://www.apra.gov.au/)
├─ FATF 40 Recommendations (PDF from https://www.fatf-gafi.org/)
├─ PCI DSS v4.0 (PDF from https://www.pcisecuritystandards.org/)
├─ FedRAMP Baseline Profiles (GitHub: https://github.com/GSA/fedramp-automation/)
├─ Australian ISM (PDF from https://www.asd.gov.au/)
└─ NZ ISM (PDF from https://www.gcsb.govt.nz/)

Validation: All sources confirmed as official (not 3rd-party reinterpretations)
```

**Step 2: Domain Prioritization (Week 1, Consultant #1 + #2)**

Review fintech customer engagements (last 24 months):
- What control families came up most often?
- What compliance gaps did we see?
- Which controls do *all* fintech clients need?

Result: Prioritized control domains (AML > fraud > KYC > wire transfers, etc.)

**Step 3: Control Synthesis (Weeks 2–4, Consultant #1)**

For each prioritized domain:

1. **Extract controls from APRA CPS-234**
   - Example: "CPS-234, Sect. 11 (Anti-Money Laundering)"
   - Identify all AML-related controls
   - Document source paragraph + rationale

2. **Map to NIST 800-53 families**
   - Does NIST have equivalent control?
   - If YES: Document mapping (CPS-234 → 800-53 family)
   - If NO: Mark as "fintech-specific" (Mantel synthetic control)
   - Example: "Real-time transaction monitoring" → SI-04 (Monitoring) + CA-07 (Continuous Monitoring)

3. **Cross-reference FATF 40 Recommendations**
   - For AML/CFT: Does FATF strengthen or contradict APRA/NIST?
   - Merge authoritative guidance; note conflicts
   - Example: "FATF Rec. 1 → AML-01 (Customer Due Diligence)"

4. **Document fintech-specific implementation**
   - What does this control mean for a payment processor / neobank / fintech platform?
   - Provide concrete implementation guidance
   - Example: "Real-time transaction monitoring" → Implementation: "Use Stripe Radar + webhook to flag $10K+ transactions"

**Result (per control):**
```yaml
control_id: AML-01
title: "Customer Due Diligence (CDD)"
source: "APRA CPS-234, Sect. 10"
nist_mapping: "IA-01 (Identification and Authentication), AC-02 (Account Management)"
fatf_reference: "FATF Recommendation 10"
narrative: |
  Fintech firms must conduct customer due diligence (CDD) on all customers 
  before onboarding. CDD includes identity verification, beneficial ownership 
  verification, and risk assessment.
fintech_implementation: |
  Implement automated identity verification (IDV) using:
  - Government ID scan + liveness check (video or selfie)
  - Database lookup (govt registries, if available)
  - Beneficial ownership verification via company registry (ASIC for AU)
  Risk assessment: Classify customer as low/medium/high based on geography, 
  transaction patterns, industry.
  Validation: Cross-check against DFAT sanctions list, AUSTRAC alerts.
evidence_types:
  - IDV integration logs (successful verifications, rejections)
  - Beneficial ownership verification records
  - Customer risk classification data
  - Audit trail of CDD decision-making
```

**Step 4: Validation Against Fintech Architectures (Weeks 5–6, Consultant #2)**

For each control, ask:
- **Payment Processor:** How would Stripe/Square implement this? Feasible?
- **Neobank:** How would a neobank (Judo Bank, Volt Bank) implement this? Feasible?
- **Fintech Platform:** How would a fintech platform (Buy Now Pay Later, lending) implement this? Feasible?

If control is infeasible for 2+ fintech types, adjust or mark as "not applicable."

**Result:** Control validation matrix
```
| Control | Payment Processor | Neobank | Fintech Platform | Feasibility |
|---------|---|---|---|---|
| AML-01 | ✅ Yes | ✅ Yes | ✅ Yes | FEASIBLE |
| AML-05 | ✅ Yes | ⚠️ Limited | ❌ No (no UBO data) | PARTIAL |
| SI-04 | ✅ Yes | ✅ Yes | ✅ Yes | FEASIBLE |
```

---

## FINTECH CONTROL DOMAINS (8 Categories, 175 Controls)

### **Domain 1: Anti-Money Laundering (AML) — ~30 controls**

**Overview:** Prevent use of fintech systems for money laundering, terrorist financing, sanctions evasion

**Key Controls:**

| ID | Title | NIST Mapping | Source | Fintech Application |
|---|---|---|---|---|
| AML-01 | Customer Due Diligence (CDD) | IA-01, AC-02 | APRA 10, FATF 10 | IDV + beneficial ownership verification |
| AML-02 | Enhanced Due Diligence (EDD) | IA-01 | APRA 10, FATF 10 | High-risk customer extra screening |
| AML-03 | Beneficial Ownership Verification | AC-02 | APRA 10 | ASIC registry lookup for AU companies |
| AML-04 | Sanctions & PEP Screening | AC-02 | APRA 11 | DFAT list + AUSTRAC alerts |
| AML-05 | Real-time Transaction Monitoring | SI-04 | APRA 11, FATF 15 | ML-based anomaly detection, velocity checks |
| AML-06 | Suspicious Activity Reporting (SAR) | AU-02 | APRA 11, FATF 16 | Report to AUSTRAC within 10 days |
| AML-07 | Currency Transaction Reporting | AU-02 | APRA 11 | Report to AUSTRAC (if applicable) |
| AML-08 | Record Keeping (AML Records) | AU-02 | APRA 11 | Maintain transaction logs 7+ years |
| AML-09 | Beneficial Ownership Updates | AC-02 | APRA 10 | Annual re-verification of UBO data |
| AML-10 | Correspondent Banking Due Diligence | IA-01 | FATF 13 | Vet payment partners; map correspondent networks |
| *[20 more AML controls...]* | — | — | — | — |

**Fintech-Specific Notes:**
- Payment processors: Use Stripe Radar, AWS Fraud Detector, or custom ML for monitoring
- Neobanks: Integrate with AUSTRAC (if licensed FI) for real-time reporting
- Fintech platforms: May outsource AML to licensed partner (must document controls)

**Validation:** Customer pilots (Week 7–8) will confirm AML control completeness vs. real fintech architecture

---

### **Domain 2: Know Your Customer (KYC) — ~25 controls**

**Overview:** Identify customers, verify identity, classify risk, maintain records

**Key Controls:**
- KYC-01: Identity Verification (automated, real-time)
- KYC-02: Proof of Address
- KYC-03: Risk Classification (geography, industry, transaction type)
- KYC-04: Ongoing Monitoring (periodic re-verification)
- KYC-05: Document Retention
- *[20 more KYC controls...]*

**Sources:** APRA CPS-234 (Sect. 10), PCI DSS (Req. 8), NIST 800-53 (IA-01)

---

### **Domain 3: Fraud Prevention — ~30 controls**

**Overview:** Prevent/detect/respond to fraudulent transactions, unauthorized access, identity theft

**Key Controls:**
- FRAUD-01: Transaction Monitoring (rule-based + ML)
- FRAUD-02: Velocity Checks (frequency, amount thresholds)
- FRAUD-03: Device Fingerprinting
- FRAUD-04: Biometric Authentication (fingerprint, face, liveness)
- FRAUD-05: 3D Secure / EMV Compliance
- FRAUD-06: Chargeback Management
- FRAUD-07: Account Takeover Detection
- *[23 more fraud controls...]*

**Sources:** PCI DSS v4 (Req. 6, 7), NIST 800-53 (SI-04, CA-07), Mantel IP

---

### **Domain 4: Wire Transfer Controls — ~20 controls**

**Overview:** Secure cross-border and domestic wire transfers; prevent fraud/sanctions violations

**Key Controls:**
- WIRE-01: Originating Account Verification
- WIRE-02: Beneficiary Bank Validation
- WIRE-03: Cross-Border Sanctions Screening
- WIRE-04: Remittance Data Accuracy (name matching)
- WIRE-05: Wire Transfer Logging & Audit Trail
- *[15 more wire transfer controls...]*

**Sources:** FATF Recommendation 7, APRA CPS-234 (Sect. 13), NIST 800-53 (SC-07)

---

### **Domain 5: Data Privacy & Confidentiality — ~25 controls**

**Overview:** Protect personal data (customer PII), ensure confidentiality, comply with privacy laws

**Key Controls:**
- PRIV-01: Personal Data Classification
- PRIV-02: Data Minimization
- PRIV-03: Consent Management
- PRIV-04: Encryption in Transit (TLS 1.3+)
- PRIV-05: Encryption at Rest (AES-256)
- PRIV-06: Data Retention & Deletion Policies
- PRIV-07: Third-Party Data Processing Agreements (DPAs)
- PRIV-08: Vendor Data Privacy Audit
- *[17 more privacy controls...]*

**Sources:** Australian Privacy Act 1988, NZ Privacy Act 2020, NIST 800-53 (SC-28, CP-02)

---

### **Domain 6: Access Control & Authentication — ~20 controls**

**Overview:** Restrict system access, enforce multi-factor authentication, manage privileged accounts

**Key Controls:**
- AC-01: Multi-Factor Authentication (MFA) for all users
- AC-02: Passwordless Authentication (FIDO2, biometric)
- AC-03: Role-Based Access Control (RBAC)
- AC-04: Privileged Access Management (PAM)
- AC-05: Session Management (timeout, concurrent sessions)
- AC-06: SSH Key Rotation
- AC-07: VPN/Network Access Controls
- AC-08: API Key Management
- *[12 more access control controls...]*

**Sources:** NIST 800-53 (AC-02, IA-02), PCI DSS v4 (Req. 2, 3, 8)

---

### **Domain 7: Audit Logging & Monitoring — ~20 controls**

**Overview:** Log user activity, system events, security incidents; monitor for anomalies; retain audit trails for compliance

**Key Controls:**
- LOG-01: User Activity Logging (who, what, when, where)
- LOG-02: API Call Logging
- LOG-03: Database Query Logging
- LOG-04: Centralized Log Aggregation (SIEM)
- LOG-05: Log Retention (7+ years for financial/compliance logs)
- LOG-06: Log Integrity (tamper-proof, immutable logs)
- LOG-07: Real-time Alert Monitoring (anomaly detection)
- LOG-08: Audit Log Access Control (restrict who can read logs)
- *[12 more logging controls...]*

**Sources:** NIST 800-53 (AU-02, AU-12), APRA CPS-234 (Sect. 7)

---

### **Domain 8: Incident Response & Business Continuity — ~15 controls**

**Overview:** Detect/respond to security incidents, minimize impact, ensure business continuity, recover from disasters

**Key Controls:**
- IR-01: Incident Detection (IDS/IPS, alert monitoring)
- IR-02: Incident Classification & Severity
- IR-03: Incident Response Team & Contacts
- IR-04: Containment & Eradication
- IR-05: Forensics & Evidence Preservation
- IR-06: Notification & Communication (customers, regulators)
- IR-07: Post-Incident Analysis & Improvements
- BC-01: Backup Strategy (RTO/RPO targets)
- BC-02: Disaster Recovery Plan & Testing
- BC-03: Business Continuity Plan & Exercising
- *[5 more IR/BC controls...]*

**Sources:** NIST 800-53 (IR-01 to IR-08), APRA CPS-234 (Sect. 9)

---

## MAPPING METHODOLOGY (CPS-234 → NIST 800-53)

### **Why Map CPS-234 to NIST?**

**Problem:** 
- APRA CPS-234 is AU-specific, written in regulatory language
- NIST 800-53 is global, technical, with established OSCAL format
- Clients expect OSCAL to be universal; Mantel must bridge the two

**Solution:**
- Map each CPS-234 requirement → Corresponding NIST 800-53 control(s)
- Document mapping rationale (why this control, not another?)
- Use NIST as scaffolding; CPS-234 as substance

### **Mapping Rules**

**Rule 1: 1-to-1 Mapping (Common)**
```
CPS-234 Sect. 10 (Customer Due Diligence)
  → NIST 800-53 IA-01 (Identification and Authentication)
  → NIST 800-53 AC-02 (Account Management)
  
Rationale: Both require identity verification + customer info management
```

**Rule 2: 1-to-Many Mapping (Also Common)**
```
CPS-234 Sect. 11 (Real-time Transaction Monitoring)
  → NIST 800-53 SI-04 (Information System Monitoring)
  → NIST 800-53 CA-07 (Continuous Monitoring)
  → NIST 800-53 RA-05 (Vulnerability Scanning)
  
Rationale: Transaction monitoring involves system monitoring, continuous scan, 
and vulnerability assessment across multiple NIST families
```

**Rule 3: No Direct NIST Equivalent (Fintech-Specific)**
```
CPS-234 Sect. 11.2 (Velocity Checks on Large Transactions)
  → No direct NIST 800-53 control
  → Mantel synthetic: FRAUD-02 (Velocity Checks)
  → Links to: NIST SI-04 (Information System Monitoring)
  
Rationale: Velocity checks are fintech-specific; map to nearest NIST 
(monitoring), but document as fintech extension
```

### **Mapping Template (CSV Format)**

```csv
Mantel_Control_ID,Title,CPS234_Source,NIST_Primary,NIST_Secondary,Rationale,Fintech_Specific,Evidence_Types
AML-01,Customer Due Diligence (CDD),CPS-234 Sect 10,IA-01,AC-02,Identity verification required by both,No,IDV logs;Beneficial ownership records;Customer risk classification
AML-05,Real-time Transaction Monitoring,CPS-234 Sect 11.2,SI-04,CA-07,Transaction monitoring is core NIST monitoring requirement,Yes (velocity checks),Monitoring dashboard;Alert logs;ML model outputs;Transaction audit trail
FRAUD-02,Velocity Checks,CPS-234 Sect 11 (implicit),SI-04,RA-05,No direct NIST control; closest is monitoring + risk assessment,Yes,Velocity check rules;Alert threshold logs;Customer flagged for review
```

### **Fintech-Specific Considerations**

| Scenario | Mapping Approach | Example |
|----------|---|---|
| **CPS-234 is stricter than NIST** | Use CPS-234; note stricter requirement | "CPS-234 requires real-time transaction monitoring; NIST SI-04 allows periodic" |
| **NIST is stricter** | Use both; stack requirements | "APRA requires monitoring; NIST requires continuous + vulnerability scanning" |
| **CPS-234 not in NIST** | Synthetic fintech control | "Velocity checks" (not in NIST) → Synthetic FRAUD-02 control |
| **NIST too generic for fintech** | Use NIST family; add fintech guidance | "NIST AC-02 (Account Management)" + "Fintech guidance: MFA for sensitive operations" |

---

## EVIDENCE TEMPLATES & VALIDATION

### **Evidence Strategy**

For each control, Mantel will provide templates for:
1. **System logs** (automated evidence)
   - Example for AML-01: "IDV integration logs showing successful/rejected verifications"
   
2. **Policy documents** (manual evidence)
   - Example for AML-01: "CDD Policy document, signed by compliance officer"
   
3. **Audit reports** (periodic evidence)
   - Example for AML-01: "Annual CDD audit report (3rd party or internal), showing sampling + findings"

### **Evidence Template Library (Phase 1)**

```yaml
control_id: AML-01
title: "Customer Due Diligence (CDD)"

evidence_templates:
  - type: "logs"
    name: "IDV Integration Logs"
    source: "Payment gateway, IDV vendor, internal logging system"
    example: |
      timestamp=2024-01-15T14:32:00Z
      customer_id=CUST_12345
      idv_status=VERIFIED
      idv_method=GOVERNMENT_ID_SCAN
      verification_time_ms=2500
      liveness_check=PASSED
      government_database_match=YES
    validation: "Logs show 100%+ of customers processed through IDV"
    
  - type: "policy"
    name: "Customer Due Diligence Policy"
    source: "Compliance documentation"
    template: |
      ## Customer Due Diligence (CDD) Policy
      
      **Purpose:** Identify and verify customers before onboarding
      
      **Scope:** All customers (individuals, businesses)
      
      **Process:**
      1. Collect customer information (name, DOB, address, ID number)
      2. Verify identity using government ID scan + liveness check
      3. Validate against sanctions lists (DFAT, UN)
      4. Classify customer risk (low/medium/high)
      5. Approve or reject onboarding
      
      **Approval:** [Compliance Officer name, date]
    validation: "Policy must be signed, dated, and reviewed annually"
    
  - type: "audit_report"
    name: "Annual CDD Audit"
    source: "Internal audit or 3rd-party auditor"
    template: |
      ## Annual CDD Audit Report
      
      **Audit Period:** January 1 – December 31, 2024
      **Auditor:** [Name, credentials]
      **Scope:** All CDD controls (AML-01 to AML-09)
      
      **Methodology:** Sample 50 customer onboarding records
      
      **Findings:**
      - 100% of customers passed IDV verification
      - 100% matched against sanctions lists
      - Risk classification documented for all customers
      - No customers onboarded without CDD completion
      
      **Conclusion:** CDD controls operating effectively
      
      **Signed:** [Auditor name, date]
    validation: "Report must cover representative sample; auditor must be independent"
```

### **Validation Approach (Customer Pilots)**

Week 7–8 (Customer Pilots), verify that evidence templates align with real fintech architecture:
- **Payment processor pilot:** "Can you gather evidence for AML-01 from your IDV system?" (YES/NO)
- **Neobank pilot:** "Can you gather evidence for AML-01 from your core banking system?" (YES/NO)
- **Fintech platform pilot:** "Can you gather evidence for AML-01 (outsourced to partner)?" (YES/NO)

If evidence is unavailable or unrealistic, adjust control or evidence template before GA launch.

---

## VERSIONING & UPDATE CADENCE

### **Version Numbering: Semantic Versioning**

```
v1.0.0 (GA launch, Week 12)
  ├─ 1 = Major version (breaking changes: control removal, major restructure)
  ├─ 0 = Minor version (non-breaking: control addition, refinement)
  └─ 0 = Patch version (bug fixes: typo, mapping clarification)

Examples:
  v1.0.0 → GA (all controls finalized)
  v1.1.0 → Added 20 new controls for insurance fintech (non-breaking)
  v1.0.1 → Fixed typo in AML-01 narrative (patch)
  v2.0.0 → Restructured control families (breaking; bump major)
```

### **Update Cadence (Phase 1 & Beyond)**

| Event | Cadence | Owner | Update Type |
|-------|---------|-------|---|
| **CPS-234 Regulatory Update** | Ad hoc (1–2x/year) | Consultant #1 | Minor or Major (depends on scope) |
| **PCI DSS New Version** | Annual (new version releases) | Consultant #1 | Minor (add new controls) |
| **Customer Feedback** | Quarterly | Consultant #1 | Patch or Minor |
| **Fintech Architecture Changes** | Annual | Consultant #2 | Minor (refine implementation guidance) |
| **NIST 800-53 Updates** | Annual | Consultant #1 | Minor (align mappings) |

### **Release Process**

1. **Proposal:** Consultant proposes control changes (issue/PR on GitHub)
2. **Review:** Governance board reviews (see section below)
3. **Testing:** Customer pilots validate (if significant changes)
4. **Release:** Merge to main branch; tag version (v1.1.0, etc.)
5. **Communication:** Blog post, customer email, Slack announcement

---

## GOVERNANCE BOARD & REVIEW PROCESS

### **Governance Board Composition**

```
┌─────────────────────────────────────────┐
│ FINTECH CONTROL GOVERNANCE BOARD        │
├─────────────────────────────────────────┤
│ 1. Consultant #1 (Chair)                │
│    └─ Control curation lead             │
│                                         │
│ 2. Consultant #2                        │
│    └─ Fintech architecture expertise    │
│                                         │
│ 3. Compliance Manager                   │
│    └─ Oversight; escalation path        │
│                                         │
│ 4. Customer Representative (optional)   │
│    └─ Pilot customer feedback           │
│    └─ Joins for major changes (v1.1+)   │
│                                         │
│ 5. APRA Liaison (if available)          │
│    └─ Advisory (not voting)              │
│    └─ Contacts regulator if needed      │
└─────────────────────────────────────────┘
```

### **Control Review Checklist**

Before approving a control, board answers:

- [ ] **Authoritative Source:** Is this control from APRA, FATF, PCI, or NIST? (Or internal IP with rationale?)
- [ ] **Fintech Applicability:** Is this control relevant to payment processors, neobanks, or fintech platforms?
- [ ] **NIST Mapping:** Is the mapping to NIST 800-53 accurate? (Or justified if no mapping)
- [ ] **Implementation Feasibility:** Can a fintech customer realistically implement this?
- [ ] **Evidence Availability:** Are evidence templates realistic and testable?
- [ ] **Regulatory Risk:** Does this control mitigate a known fintech compliance risk?
- [ ] **Duplication:** Is this control similar to an existing one? (Merge if redundant)
- [ ] **Language Clarity:** Is the narrative understandable by compliance officers (non-auditors)?

### **Control Addition Process (Phase 1 & Beyond)**

1. **Propose:** Consultant creates GitHub issue with control proposal
   ```
   Title: "Add FRAUD-08: Account Takeover Detection"
   
   Source: "PCI DSS v4, Req. 6.4.3; Fintech customer feedback (pilot week 7)"
   NIST Mapping: "SI-04 (Information System Monitoring)"
   Rationale: "Detect unauthorized account access via anomaly detection"
   Evidence: "Login attempt logs, geolocation detection logs, MFA bypass alerts"
   Feasibility: "All 3 pilot customers can provide evidence"
   ```

2. **Review:** Governance board discusses (GitHub issue comments)
   - Consultant #2: "Feasible for fintech architectures?"
   - Compliance Manager: "Regulatory risk coverage?"
   - Customer Rep (if present): "Real customer need?"

3. **Approve/Reject:** Chair (Consultant #1) makes decision
   - Approved: Merge PR, tag version
   - Rejected with feedback: Revise proposal, re-submit

4. **Document:** Add to Fintech Control Catalog v1.0 (or v1.1, etc.)

---

## TRUSTED SOURCES: DOWNLOAD LINKS & VALIDATION

### **Official OSCAL Resources**

| Resource | URL | Validation |
|----------|-----|---|
| **NIST OSCAL Homepage** | https://pages.nist.gov/OSCAL | NIST official source; check for v1.2.0+ |
| **NIST 800-53 Rev. 5.2.0** | https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/downloads | Official download; validate hash if provided |
| **OSCAL Content Repository** | https://github.com/usnistgov/oscal-content | NIST GitHub; official OSCAL artifacts |
| **FedRAMP Baselines** | https://github.com/GSA/fedramp-automation/tree/master/dist/content/rev5/baselines | US federal baselines; use as reference for profile structure |
| **OSCAL Reference** | https://pages.nist.gov/OSCAL-Reference/ | Official schema + examples |

### **Regulatory & Framework Sources**

| Framework | URL | Note |
|-----------|-----|------|
| **APRA CPS-234** | https://www.apra.gov.au/sites/default/files/2023-07/CPS%20234.pdf | Official AU fintech regulation; not in OSCAL |
| **FATF 40 Recommendations** | https://www.fatf-gafi.org/documents/high-risk-and-other-monitored-jurisdictions/documents/the-fatf-recommendations/ | International AML/CFT standard; not in OSCAL |
| **PCI DSS v4.0** | https://www.pcisecuritystandards.org/document/pci-dss-v4-0-standard/ | Payment card standard; official OSCAL coming 2026 |
| **Australian ISM** | https://www.asd.gov.au/infosec | AU national security controls; OSCAL in progress |
| **NZ ISM** | https://www.gcsb.govt.nz/publications/nz-information-security-manual/ | NZ national security controls; OSCAL status unknown |

### **Source Validation Checklist**

Before curation starts, Consultant #1 must verify:

- [ ] **Is the source official?** (APRA, NIST, FATF, not 3rd-party blog)
- [ ] **Is the version current?** (CPS-234 v2.0 or later; NIST 800-53 Rev. 5.2.0+)
- [ ] **Can we redistribute excerpts?** (Some sources have restrictive licenses)
- [ ] **Is there an OSCAL version?** (If YES, use official OSCAL; if NO, use our mapping)
- [ ] **Are there conflicts between sources?** (CPS-234 vs. NIST vs. PCI?) Document and explain

---

## SUCCESS CRITERIA (Phase 1 Catalog Completion)

| Metric | Target | Tracking |
|--------|--------|----------|
| **Control Completeness** | 150–200 controls curated | Control count + coverage by domain |
| **Source Mapping Accuracy** | 100% of controls traced to official source (APRA, NIST, FATF, PCI) | Source field in control definition |
| **NIST Mapping Coverage** | 90%+ of controls mapped to NIST 800-53 | NIST family reference per control |
| **Evidence Template Quality** | 3+ evidence types per control; templates validated in pilots | Evidence checklist per control |
| **Fintech Applicability** | 100% of controls feasible for ≥1 fintech type | Validation matrix (payment processor / neobank / fintech platform) |
| **Customer Pilot Satisfaction** | 4.5+/5 on control clarity + completeness | Pilot feedback survey |
| **Governance Board Approval** | 100% of controls reviewed + approved by board | Meeting notes + GitHub PR approvals |

---

## NEXT STEPS (After Red Hat Review)

1. [ ] Confirm Consultant #1 capacity (100% allocated Weeks 1–6)
2. [ ] Confirm Consultant #2 capacity (50% for review, 50% SSP templates)
3. [ ] Download & validate official sources (APRA, NIST, FATF, PCI)
4. [ ] Schedule Governance Board kickoff (Week 1)
5. [ ] Finalize control domain scope (8 domains confirmed? Add/remove?)
6. [ ] Begin CPS-234 → NIST 800-53 mapping (Week 1 Sprint 1)

---

**Prepared by:** Hermes Agent (Red Hat synthesis pending)  
**Version:** 1.0  
**Last Updated:** 2026-12-10  
**Status:** Ready for Approval (pending Red Hat review + final synthesis)
