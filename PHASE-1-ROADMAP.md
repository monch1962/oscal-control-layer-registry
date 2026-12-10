# PHASE 1 ROADMAP: Fintech MVP + SSP Templates
## 12-Week Execution Plan (Option 6 + Option 3)

**Timeline:** Weeks 1–12 (Jan 2026 start = completion by late March 2026)  
**Effort:** 2 FTE (compliance consultants, not engineers)  
**Parallel:** Option 2 PoC (Python + OSCAL v1.2.0 validation, 0.5 FTE, Weeks 1–6)  
**Success Metrics:** 20+ fintech customer engagements, 15%+ margin uplift, 1 thought leadership output

---

## PHASE 1 WEEKLY BREAKDOWN

### **WEEKS 1–2: Scope Definition & Control Curation (Lead: Compliance Consultant #1)**

**Deliverables:**
- [ ] **Fintech Control Catalog v1.0** (AML, fraud, KYC, wire transfers)
  - Map APRA CPS-234 controls to NIST 800-53 families
  - Add fintech-specific controls not in 800-53 (e.g., "Real-time transaction monitoring," "Beneficial ownership verification")
  - Document control sources: APRA CPS-234, FATF 40 Recommendations, PCI DSS v4, internal Mantel IP
  - Format: YAML/JSON OSCAL structure (not just Markdown)
  - Approval: Fintech compliance review board (internal Mantel team)

- [ ] **Define "Fintech MVP" boundary**
  - IN SCOPE: Payment processors, neobanks, fintechs (AU/NZ primary)
  - OUT OF SCOPE: Cryptocurrency, derivatives trading, insurance tech (Phase 2+)
  - Control depth: 150–200 controls (vs. NIST 800-53's 1,000+)

- [ ] **Control Source Mapping** (CSV)
  - Control ID, Source Framework (CPS-234 / PCI / FATF), NIST 800-53 mapping, Fintech-specific rationale

**Parallel (Weeks 1–6): Option 2 PoC**
- [ ] **Python Skills Assessment** (0.5 FTE)
  - Hire contract Python dev (Part 1 of PoC)
  - Assess team's existing Python knowledge; design upskilling path
  - Validate OSCAL v1.2.0 compatibility with existing tools (oscal-cli, Capordino)

---

### **WEEKS 3–4: SSP Template Design (Lead: Compliance Consultant #2)**

**Deliverables:**
- [ ] **3 Domain-Specific SSP Baselines**
  1. **Payment Processor SSP** (Stripe, Square, PayPal patterns)
  2. **Neobank SSP** (Core banking + fintech compliance)
  3. **Fintech Platform SSP** (Multi-tenant SaaS + API integrations)

- [ ] **SSP Template Structure** (per baseline)
  - Sections: Organization, System Characteristics, System Security Plan (control mappings)
  - Pre-filled: 60–70% common boilerplate
  - Gaps for client customization: 30–40% (architecture, specific risks, evidence locations)
  - Format: OSCAL System Security Plan (JSON/YAML) + Markdown narrative

- [ ] **Control-to-Implementation Mapping** (CSV)
  - For each fintech control: implementation guidance for payment processors / neobanks / platforms
  - Example: "AML-01 (Real-time transaction monitoring)" → Implementation for Stripe: "Use Stripe Radar + custom webhook to flag transactions >$10K"

- [ ] **Evidence Template Library**
  - For each control: list of typical evidence artifacts (logs, policies, audit reports)
  - Example: "AML-01 evidence" → Radar alert logs, monitoring dashboard screenshot, policy doc

---

### **WEEKS 5–6: Integration & Artifact Assembly (Lead: Both Consultants)**

**Deliverables:**
- [ ] **GitHub Repo Structure** (Phase 1 artifacts)
  ```
  oscal-control-layer-registry/
  ├── catalogs/
  │   └── fintech-controls-v1.0/
  │       ├── controls.yaml (AML, fraud, KYC, wire transfers)
  │       ├── control-sources.csv (mapping to CPS-234, PCI, FATF)
  │       └── README.md
  ├── profiles/
  │   └── fintech-baselines/
  │       ├── payment-processor.yaml
  │       ├── neobank.yaml
  │       └── fintech-platform.yaml
  ├── templates/
  │   ├── ssp-payment-processor.yaml
  │   ├── ssp-neobank.yaml
  │   ├── ssp-fintech-platform.yaml
  │   └── evidence-templates.csv
  ├── PHASE-1-ROADMAP.md (this file)
  ├── FINTECH-CONTROLS-REFERENCE.md (control narratives + guidance)
  └── GETTING-STARTED-FINTECH.md (how to use templates + controls)
  ```

- [ ] **Internal Adoption Guidance**
  - Consultant quick-start: "Use these controls for your next fintech engagement"
  - 30-min onboarding video (recorded)
  - Slack template bot (auto-suggest fintech controls for new projects)

- [ ] **Git + CI/CD Validation** (manual for Phase 1; automate in Phase 2)
  - OSCAL schema validation (using oscal-cli)
  - Markdown link validation (broken links in control narratives?)
  - Control mapping consistency (CPS-234 → 800-53 → Implementation)

---

### **WEEKS 7–8: Beta Testing & Refinement (Both Consultants)**

**Deliverables:**
- [ ] **Internal Beta Launch**
  - Deploy to 3–4 Mantel consultants (non-core fintech team)
  - Assign: "Use fintech controls + SSP template for your next engagement"
  - Collect feedback: usability, completeness, accuracy of control mappings

- [ ] **Customer Pilot** (2–3 early-stage fintech clients)
  - Offer: "Free compliance consultation + fintech OSCAL artifacts (Phase 1 beta)"
  - Measure: Time to SSP v1 (target: 50% faster than manual)
  - Feedback: control gaps, evidence template usefulness, missing implementations

- [ ] **Refinement Sprints** (1-week cycles)
  - Fix broken control mappings, missing evidence templates, unclear guidance
  - Add missing controls based on pilot feedback (e.g., "Crypto transaction monitoring," if applicable)
  - Revalidate OSCAL schema

---

### **WEEKS 9–10: Thought Leadership & Market Positioning (Both Consultants + Marketing)**

**Deliverables:**
- [ ] **Thought Leadership Output #1** (required for momentum target)
  - Format: Blog post, whitepaper, or webinar
  - Topic: "OSCAL for Fintech: Mapping APRA CPS-234 to NIST Controls"
  - Audience: AU fintech CEOs, compliance officers, board members
  - Distribution: Mantel website, LinkedIn, fintech newsletters, APRA mailing lists
  - Goal: 500+ views, 50+ qualified leads

- [ ] **Case Study (from customer pilot)**
  - Customer anonymized: "How [Fintech Client] built OSCAL-based compliance in 3 weeks"
  - Metrics: time saved, control coverage, audit-ready artifacts
  - Publish: Mantel website + fintech analyst reports (e.g., Forrester, Gartner GRC reports)

- [ ] **APRA Engagement Outreach**
  - Contact: APRA fintech team (via LinkedIn, industry events, direct email)
  - Pitch: "Mantel is building OSCAL-based compliance tools for CPS-234; we'd value your feedback"
  - Goal: Permission to reference APRA in marketing; potential partnership discussion

---

### **WEEKS 11–12: GA Launch & Post-Launch Prep (Both Consultants)**

**Deliverables:**
- [ ] **Phase 1 General Availability Launch**
  - Announcement: Mantel website, LinkedIn, fintech community Slack channels
  - Messaging: "Fintech OSCAL Controls & SSP Templates now available for Mantel clients"
  - Target: 20–30 fintech engagements in first 3 months (Weeks 13–24)

- [ ] **Operational Runbook**
  - How to maintain fintech controls as regulations evolve (CPS-234 updates, PCI v4.1, etc.)
  - Monthly control review cadence (1st FTE = 4 hours/month ongoing)
  - Escalation path for control questions, evidence requests, audit challenges

- [ ] **Phase 1.1 Planning (v1.1 Release: Weeks 13–16)**
  - Review Phase 1 success metrics (Weeks 7–12)
  - Plan v1.1 roadmap: Add SOC 2 / Service Organization Controls (see PHASE-1.1-ROADMAP.md)
  - Effort: 1 FTE (Consultant #1) + 0.5 FTE (Consultant #2), 4 weeks post-GA
  - Target: v1.1.0 by Week 16 (~50 SOC 2 controls added to existing fintech catalog)

- [ ] **Phase 2 Planning**
  - Review Option 2 PoC results (Weeks 1–6, now completed)
  - If PoC passes: Create Phase 2 roadmap for Component Library (Weeks 17–30)
  - If PoC fails: Pivot to Option 7 (Workflow-integrated, Weeks 17–28)
  - Approval: Leadership sign-off on Phase 2 commitment

- [ ] **Success Metrics Dashboard** (Month 1–3)
  - Customer engagements using fintech controls: target 20
  - Average SSP authoring time reduction: target 50% (from 4 wks → 2 wks)
  - Consultant adoption: target 60%+ of Mantel team
  - Thought leadership impressions: target 500+ (blog, webinar)
  - Margin uplift: target 15%+ on fintech engagements

---

## TEAM STRUCTURE & ROLES

### **Lead: Compliance Consultant #1 (1 FTE)**
- **Title:** Fintech Control Architecture Lead
- **Responsibilities:**
  - Define fintech control catalog (CPS-234, PCI, FATF mapping)
  - Review SSP template design; ensure control-implementation alignment
  - Run internal beta; collect feedback
  - Write thought leadership (blog, whitepaper)
  - Engage APRA (Weeks 8–10)
- **Skills needed:** APRA CPS-234, AML/CFT expertise, control mapping, writing
- **Skills unknown:** Python (outsourced to contract dev during PoC)

### **Lead: Compliance Consultant #2 (1 FTE)**
- **Title:** SSP Templates & Evidence Lead
- **Responsibilities:**
  - Design 3 fintech SSP baselines (payment processor, neobank, fintech platform)
  - Build evidence template library (logs, policies, audit artifacts)
  - Internal adoption guidance (quick-start, videos, Slack bot)
  - Customer pilot coordination (2–3 early-stage clients)
  - Refinement sprints (Weeks 7–8)
- **Skills needed:** SSP authoring, fintech architecture, evidence collection
- **Skills unknown:** GitHub/Git workflow (trainable in Week 1, 2 hours)

### **Support: Contract Python Developer (0.5 FTE, Weeks 1–6)**
- **Title:** OSCAL Validation & PoC Engineer
- **Responsibilities:**
  - Run Option 2 PoC (team Python skills assessment + OSCAL v1.2.0 validation)
  - Validate fintech controls against OSCAL schema
  - Set up CI/CD validation framework (oscal-cli, Capordino integration)
  - Recommendation: "Phase 2 full component build feasible?" (YES/NO)
- **Cost:** ~$25K (8 weeks)
- **Decision point (Week 6):** PoC verdict informs Phase 2 path (Option 2 full build vs. Option 7 pivot)

### **Support: Marketing (0.25 FTE, Weeks 9–10)**
- **Title:** Thought Leadership & Outreach
- **Responsibilities:**
  - Blog post editing & publishing
  - LinkedIn campaign (fintech community outreach)
  - Case study preparation
  - APRA engagement coordination
- **Cost:** Included in existing Mantel marketing budget

---

## FINTECH CONTROL CURATION: Detailed Scope

### **Control Categories (In Phase 1)**

1. **Anti-Money Laundering (AML) Controls** (~30 controls)
   - Customer Due Diligence (CDD): identity verification, beneficial ownership
   - Suspicious Activity Reporting (SAR): real-time transaction monitoring, threshold-based alerts
   - Record Keeping: transaction logs, audit trails
   - **Sources:** APRA CPS-234 (Sect. 11), FATF 40 Recommendations (1–10), FinCEN guidance

2. **Know Your Customer (KYC) Controls** (~25 controls)
   - Identity verification (automated, real-time, source validation)
   - Risk classification (customer risk segmentation)
   - Ongoing monitoring (periodic re-verification)
   - **Sources:** APRA CPS-234 (Sect. 10), PCI DSS v4 (Requirement 8)

3. **Fraud Prevention Controls** (~30 controls)
   - Transaction monitoring (real-time, rule-based, ML-based)
   - Velocity checks (transaction frequency, amount thresholds)
   - Device fingerprinting & biometric authentication
   - **Sources:** PCI DSS v4 (Req. 6, 7), internal Mantel IP, fintech industry standards

4. **Wire Transfer Controls** (~20 controls)
   - Originating account verification (source of funds)
   - Beneficiary bank validation
   - Cross-border sanctions screening
   - **Sources:** FATF Recommendation 7, APRA CPS-234 (Sect. 13)

5. **Data Privacy & Confidentiality** (~25 controls)
   - Personal data handling, consent, retention, deletion
   - Encryption in transit & at rest
   - Third-party data processing agreements
   - **Sources:** Australian Privacy Act 1988, NZ Privacy Act 2020, NIST 800-53 (SC-28, CP-02)

6. **Access Control & Authentication** (~20 controls)
   - Multi-factor authentication (MFA), passwordless auth
   - Role-based access control (RBAC) for sensitive operations
   - Privileged access management (PAM)
   - **Sources:** NIST 800-53 (AC-02, IA-02), PCI DSS v4 (Req. 2, 3, 8)

7. **Audit Logging & Monitoring** (~20 controls)
   - User activity logging (who, what, when, where)
   - System event logging (API calls, database queries)
   - Centralized log aggregation & retention
   - **Sources:** NIST 800-53 (AU-02, AU-12), APRA CPS-234 (Sect. 7)

8. **Incident Response & Business Continuity** (~15 controls)
   - Incident detection & escalation procedures
   - Data breach notification protocols
   - Disaster recovery & backup strategies
   - **Sources:** NIST 800-53 (IR-01 to IR-08), APRA CPS-234 (Sect. 9)

**Total: ~175 controls for fintech MVP**

---

## OFFICIAL OSCAL SOURCES & REFERENCES

| Framework | Source | OSCAL Status | Phase 1 Use |
|-----------|--------|--------------|------------|
| **NIST SP 800-53 Rev. 5.2.0** | https://csrc.nist.gov/Projects/risk-management/sp800-53-controls/downloads | ✅ Official OSCAL v1.2.0 | Base catalog; map fintech controls to 800-53 families |
| **APRA CPS-234** | https://www.apra.gov.au/ | ❌ No official OSCAL | Custom Mantel mapping (Phase 1 IP) |
| **PCI DSS v4.0** | https://www.pcisecuritystandards.org/ | ⚠️ Unofficial PoC | Reference only; official OSCAL TBD (2026) |
| **FATF 40 Recommendations** | https://www.fatf-gafi.org/ | ❌ No OSCAL | Custom mapping (Phase 1 IP) |
| **FedRAMP Baselines** | https://github.com/GSA/fedramp-automation | ✅ Official OSCAL | Reference for profile structure |
| **Australian ISM** | https://www.asd.gov.au/infosec | ⚠️ OSCAL in progress | Reference for AU compliance context |
| **NZ ISM** | https://www.gcsb.govt.nz/publications/nz-information-security-manual/ | ⚠️ OSCAL in progress | Reference for NZ compliance context |

---

## SUCCESS CRITERIA (Month 1–3 Post-Launch)

| Metric | Target | Tracking Method |
|--------|--------|-----------------|
| **Consultant Adoption** | 60%+ of Mantel team using fintech controls in engagements | Project intake form: "Used fintech OSCAL controls?" |
| **Customer Engagements** | 20+ fintech clients using Phase 1 artifacts | Sales CRM + project tracking |
| **SSP Authoring Speed** | 50% reduction (4 wks → 2 wks) | Before/after time tracking on pilot projects |
| **Margin Uplift** | 15%+ on fintech engagements | Pricing model adjustment; cost tracking |
| **Thought Leadership** | 1 blog post + 500+ impressions | Analytics on Mantel website + LinkedIn |
| **Regulator Engagement** | APRA introduction / feedback session | Calendar; email trail from Week 9–10 outreach |
| **Customer Satisfaction** | 4.5+/5 on template usability survey | Post-engagement surveys (Weeks 8–12 pilots) |

---

## RISK MITIGATION & DECISION GATES

| Risk | Mitigation | Go/No-Go Gate |
|------|-----------|---|
| **Consultant adoption < 40%** | (Week 7) Pilot feedback shows controls/templates miss key gaps → Accelerate refinement sprints; extend adoption timeline to 6 months | YES if 40%+ in beta; NO if <30% |
| **APRA unresponsive** | Proceed with Phase 1 as planned; APRA engagement is upside, not blocker | Proceed regardless; check for interest Week 10 |
| **Customer pilots show 30% time reduction (not 50%)** | Adjust efficiency claims; still launch Phase 1 (smaller value prop, but non-zero) | YES (30% is still defensible); adjust messaging |
| **PoC shows Python skills gap too deep for Phase 2** | Pivot to Option 7 (Workflow-integrated) instead of Option 2 (Component Library) | Decision at Week 6; commit to Phase 2 path |

---

## DELIVERABLES CHECKLIST

### **GitHub Repository** (by Week 6)
- [ ] Fintech Control Catalog v1.0 (YAML/JSON OSCAL format)
- [ ] 3 SSP Baselines (payment processor, neobank, fintech platform)
- [ ] Evidence Template Library (CSV)
- [ ] Control Source Mapping (CSV)
- [ ] README.md, GETTING-STARTED-FINTECH.md, FINTECH-CONTROLS-REFERENCE.md
- [ ] Git history (3+ commits showing incremental development)

### **Internal Adoption** (by Week 8)
- [ ] 30-min onboarding video (recorded)
- [ ] Slack template bot (auto-suggest fintech controls)
- [ ] 3–4 consultants trained + running pilots

### **Customer Pilots** (by Week 10)
- [ ] 2–3 early-stage fintech clients onboarded
- [ ] Feedback collected + refinements merged
- [ ] Case study drafted

### **Thought Leadership** (by Week 10)
- [ ] 1 blog post published ("OSCAL for Fintech: Mapping CPS-234 to NIST Controls")
- [ ] LinkedIn campaign launched
- [ ] APRA outreach completed (email + LinkedIn)

### **Go-Live** (Week 12)
- [ ] Public announcement (Mantel website, LinkedIn, fintech newsletters)
- [ ] Operational runbook documented
- [ ] Success metrics dashboard live
- [ ] Phase 2 roadmap approved (Option 2 or Option 7, based on PoC)

---

## NEXT STEPS (After Red Hat Review)

1. **Immediate (This Week):**
   - [ ] Confirm 2 FTE allocation (Consultant #1 + Consultant #2)
   - [ ] Hire contract Python developer (start Week 1)
   - [ ] Reserve APRA engagement slot (Weeks 8–10)
   - [ ] Set up GitHub repo (if not already done)

2. **Week 1 Kickoff:**
   - [ ] Consultant #1: Begin CPS-234 → 800-53 mapping (Week 1 Sprint 1)
   - [ ] Consultant #2: Design fintech SSP baselines (Week 1 Sprint 1)
   - [ ] Python dev: Start team skills assessment & PoC setup

3. **Ongoing:**
   - [ ] Weekly sync (both consultants + manager, 1 hour)
   - [ ] Bi-weekly PoC check-in (Python dev + Consultant #1, 30 min)
   - [ ] Monthly metrics review (dashboard update, Weeks 4, 8, 12)

---

**Prepared by:** Hermes Agent (Red Hat + Synthesis pending)  
**Version:** 1.0  
**Last Updated:** 2026-12-10  
**Status:** Ready for Approval (pending Red Hat intuition check)
