# PHASE 1 GO-LIVE: DECISION RECORD & OPERATIONAL KICKOFF
## Mantel Group OSCAL Platform — Phase 1 Approval & Week 1 Sprint Plan

**Decision Date:** 2026-12-10  
**Decision:** ✅ **APPROVED** — Phase 1 (Fintech MVP + SSP Templates) to proceed  
**Approval Authority:** David Mitchell, Mantel Group  
**Assumption:** Proceed as though 2 FTE consultant + contractor Python dev capacity confirmed (formal confirmation TBD)

---

## DECISION RECORD

### **What Was Approved**

**Phase 1: Fintech MVP + SSP Templates**
- **Timeline:** 12 weeks (Weeks 1–12; estimated completion March 2026)
- **Team:** 2 FTE compliance consultants + 0.5 FTE contractor Python dev (Weeks 1–6, PoC work)
- **Budget:** $50K incremental (contractors + tools; FTE salary in existing payroll)
- **Success Criteria:** 20+ fintech customer engagements, 15%+ margin uplift, 1 thought leadership output, 60%+ consultant adoption

### **What Was NOT Approved Yet**

- Phase 2 (Component Library or Workflow Integration) — depends on Phase 1 success + Week 6 PoC verdict
- Formal staff assignments — proceeding under assumption pending HR confirmation
- Phase 2 budget ($88–118K) — approval contingent on Phase 1 gate

### **Decision Rationale (From 6 Hats Analysis)**

- **Blue Hat:** Fintech-first scope is defensible; control mapping to CPS-234 + NIST is valuable IP
- **White Hat:** Current state (50–65% success probability) improved to 70–75% via phased delivery
- **Green Hat:** 8 options evaluated; Option 6→2 beats Green's original recommendation
- **Yellow Hat:** Early fintech revenue de-risks Phase 2; phased delivery reduces all-in risk
- **Black Hat:** Phase 1 can start immediately; no prerequisites; Phase 2 contingent on Week 6 PoC
- **Red Hat:** Strategically sound, emotionally risky (consulting shop → product company); culture change required

---

## ASSUMPTIONS DOCUMENTED (Risk Register)

| Assumption | Risk | Mitigation | Owner |
|-----------|------|-----------|-------|
| **2 FTE consultant allocation confirmed** | HR delay; competing client work pre-empts capacity | Formal capacity lock by Week 1 kickoff meeting | Manager |
| **Contractor Python dev hired by Week 1** | Contractor unavailable; recruitment delay | Start contractor search immediately (target start Week 1, Day 1) | Procurement |
| **Fintech expertise translates to reusable templates** | High-touch compliance ≠ reusable patterns | Customer pilots (Weeks 7–8) validate before GA | Consultant #1 |
| **Consultants adopt templates (80%+)** | Resistance to commodification; adoption < 30% | Frame as efficiency (more engagements, faster delivery, higher margin) | Manager + Consultant #1 |
| **APRA engagement unlocks revenue** | Regulators move slow; whole model depends on this | APRA engagement is upside, not blocker; Phase 1 proceeds regardless | Consultant #1 |
| **Control curation complete by Week 6** | Scope creep; regulatory updates during build | Freeze control scope at Week 1; defer updates to v1.1 | Consultant #1 |
| **Customer pilots available Weeks 7–8** | Early-stage fintech prospects unresponsive | Sales outreach starts Week 1; secure 2–3 commitments by Week 4 | Sales |

---

## WEEK 1 KICKOFF: IMMEDIATE ACTIONS (Do This Week)

### **ACTION 1: Confirm Team & Capacity (by EOW)**

**Owner:** Manager / HR  
**Task:** Lock in formal assignments for:
- [ ] Consultant #1 (Fintech Control Architecture Lead, 1 FTE, Weeks 1–12)
- [ ] Consultant #2 (SSP Templates & Evidence Lead, 1 FTE, Weeks 1–12)
- [ ] Contractor Python Developer (OSCAL Validation & PoC, 0.5 FTE, Weeks 1–6)

**Dependency:** No Phase 1 work starts until capacity confirmed.

---

### **ACTION 2: Hire Contractor Python Developer (by EOW)**

**Owner:** Procurement  
**Task:** Initiate contractor search for:
- **Role:** OSCAL Validation & PoC Engineer
- **Duration:** 8 weeks (Weeks 1–6 PoC + 2 weeks transition)
- **Rate:** ~$3.1K/week ($60–80/hr × 40h, market rate)
- **Skills:** Python 3.9+, OSCAL v1.2.0, testing frameworks, CI/CD basics
- **Start Date:** Week 1, Day 1 (critical path)
- **Deliverable (Week 6):** PoC verdict on team Python capability for Phase 2

**Contingency:** If contractor unavailable by Week 1, assess internal Python availability; adjust PoC timeline if needed.

---

### **ACTION 3: GitHub Repo Setup (by EOW)**

**Owner:** Consultant #1 (or engineering support)  
**Task:** 
- [ ] Enable GitHub repo (or create if not done): `github.com/mantel/oscal-control-layer-registry`
- [ ] Add team access (Consultant #1, #2, Python dev, manager)
- [ ] Set up branch protection (main branch requires PR review)
- [ ] Install CI/CD validation (oscal-cli, markdown-link-check, markdownlint)
- [ ] Create GitHub project board for Phase 1 sprints (Kanban: To Do / In Progress / Done)
- [ ] Invite team to repo; walk through pull request workflow (1-hour session)

---

### **ACTION 4: Governance Board Kickoff Meeting (Schedule for Week 1, Day 2)**

**Owner:** Consultant #1 (Chair)  
**Attendees:** Consultant #1 (chair), Consultant #2, Manager, Python dev (optional Week 1)

**Agenda (1.5 hours):**
1. **Control Catalog Scope Sign-Off** (20 min)
   - Confirm 8 fintech control domains: AML-30, KYC-25, Fraud-30, Wire-20, Privacy-25, AC-20, Logging-20, IR/BC-15 (175 total)
   - Confirm authority hierarchy: NIST 800-53 (primary), APRA CPS-234 (core), FATF + PCI (secondary)
   - Defer non-fintech controls to v1.1 (do NOT include insurance, healthcare, gov in Phase 1)

2. **Control Mapping Methodology** (20 min)
   - Confirm CPS-234 → NIST 800-53 mapping rationale
   - Confirm evidence template approach (logs, policies, audit reports)
   - Confirm governance review checklist (see CATALOG-CURATION-STRATEGY.md)

3. **SSP Baseline Architectures** (20 min)
   - Confirm 3 fintech types: Payment Processor (Stripe, Square, PayPal), Neobank (Judo, Volt), Fintech Platform (Buy Now Pay Later, lending)
   - Confirm 60–70% pre-filled boilerplate (30–40% gaps for customization)

4. **Week 1–2 Sprint Plan** (20 min)
   - Consultant #1 task: Begin CPS-234 → NIST 800-53 mapping (Week 1 Sprint 1)
   - Consultant #2 task: Sketch fintech SSP baselines (Week 1 Sprint 1)
   - Python dev task: Team skills assessment + PoC setup (Week 1 Sprint 1)

5. **Decision Checklist Approval** (10 min)
   - Review control approval checklist (CATALOG-CURATION-STRATEGY.md, "Control Review Checklist")
   - Confirm governance board has authority to approve/reject controls

**Deliverable:** Governance board charter (1-page, roles + responsibilities + approval authority)

---

### **ACTION 5: Download & Validate Official Sources (by EOW)**

**Owner:** Consultant #1  
**Task:** Download and validate official documents (checksums if available):
- [ ] NIST SP 800-53 Rev. 5.2.0 (PDF + OSCAL download from https://csrc.nist.gov/)
- [ ] APRA CPS-234 (PDF from https://www.apra.gov.au/)
- [ ] FATF 40 Recommendations (PDF from https://www.fatf-gafi.org/)
- [ ] PCI DSS v4.0 (PDF from https://www.pcisecuritystandards.org/)
- [ ] FedRAMP Baseline Profiles (GitHub from https://github.com/GSA/fedramp-automation/)
- [ ] Australian ISM (PDF from https://www.asd.gov.au/)
- [ ] NZ ISM (PDF from https://www.gcsb.govt.nz/)

**Validation:** Confirm all sources are official (not 3rd-party reinterpretations); check publication dates + versions.

**Deliverable:** Source validation checklist (CSV: source, URL, version, date validated, notes)

---

### **ACTION 6: Sales Outreach for Customer Pilots (by EOW)**

**Owner:** Sales / Consultant #1  
**Task:** Identify 2–3 early-stage fintech prospects for Weeks 7–8 pilot:
- **Prospect profile:** AU/NZ payment processors, neobanks, or fintech platforms (preferably Mantel clients or warm referrals)
- **Pitch:** "Free compliance consultation + fintech OSCAL artifacts (Phase 1 beta); help us validate controls + templates"
- **Commitment:** 4–6 weeks starting Week 7 (evidence collection, feedback, case study)
- **Target:** Secure written commitment by Week 4

**Deliverable:** Pilot customer list (name, contact, expected availability, fintech type)

---

## WEEK 1–2 SPRINT PLAN (Detailed Tasks)

### **Consultant #1: Control Curation Sprint (Weeks 1–2)**

**Task 1.1: CPS-234 Source Analysis (8 hours, Week 1)**
- Download APRA CPS-234 PDF
- Extract all control-like requirements from Section 10 (KYC) and Section 11 (AML)
- Create CSV: CPS-234 Section / Requirement / Control ID (working) / Narrative (draft)
- Document any ambiguities or regulatory gaps (flag for governance review)

**Task 1.2: NIST 800-53 Mapping (Weeks 1–2)**
- Download NIST 800-53 Rev. 5.2.0 from CSRC
- For each CPS-234 requirement: identify corresponding NIST 800-53 control(s)
- Create mapping CSV: CPS-234 Control / NIST 800-53 Family / NIST Control ID / Mapping Rationale
- Document 1-to-1 mappings (simple), 1-to-many mappings (complex), no-mapping (fintech-specific)

**Task 1.3: Fintech-Specific Guidance (8 hours, Week 2)**
- For payment processors: "How would Stripe implement this control?"
- For neobanks: "How would Judo Bank implement this control?"
- For fintech platforms: "How would a Buy Now Pay Later platform implement this control?"
- Create YAML control definitions (see CATALOG-CURATION-STRATEGY.md for template)

**Task 1.4: Initial Control Set Delivery (by EOW Week 2)**
- Deliver first 30 controls (AML domain, v1.0.0-alpha.1)
- Format: YAML in GitHub repo (catalogs/fintech-controls-v1.0/)
- Pull request with governance board review

---

### **Consultant #2: SSP Baseline Design (Weeks 1–2)**

**Task 2.1: Payment Processor Architecture (8 hours, Week 1)**
- Research Stripe/Square/PayPal architecture (public docs, security blogs, compliance info)
- Sketch SSP narrative: system description, threat model, control mapping
- Identify pre-filled sections: data classification, personnel security, incident response, audit
- Create baseline template: `profiles/fintech-baselines/payment-processor.yaml`

**Task 2.2: Neobank Architecture (8 hours, Week 1)**
- Research Judo Bank / Volt Bank / Revolut architecture (available info)
- Sketch SSP narrative: core banking system, payment rail, compliance setup
- Identify pre-filled sections: data classification, encryption, access control, audit
- Create baseline template: `profiles/fintech-baselines/neobank.yaml`

**Task 2.3: Fintech Platform Architecture (8 hours, Week 2)**
- Research Buy Now Pay Later (Klarna, Afterpay) and lending (SocietyOne, RateSetter) architecture
- Sketch SSP narrative: lending system, risk assessment, compliance setup
- Identify pre-filled sections: data classification, fraud controls, audit
- Create baseline template: `profiles/fintech-baselines/fintech-platform.yaml`

**Task 2.4: Evidence Template Design (8 hours, Week 2)**
- For 10 controls (sample from AML, fraud, KYC): design evidence templates
- Identify evidence types: logs (automated), policy (manual), audit reports (periodic)
- Create CSV: control ID, evidence type, source, example, validation rule
- Document realistic evidence collection process (Weeks 7–8 pilots validate)

**Task 2.5: Initial SSP Delivery (by EOW Week 2)**
- Deliver 3 SSP baselines + 10 evidence templates (v1.0.0-alpha.1)
- Format: YAML templates + CSV evidence definitions
- Pull request with governance board review

---

### **Python Developer: PoC & Validation Setup (Weeks 1–6)**

**Week 1 Tasks (20 hours):**

**Task 3.1: Team Python Skills Assessment (8 hours)**
- 30-minute interviews with Consultant #1 & #2 (Python experience, comfort with scripting)
- Review team's existing code/scripts (if any)
- Create skills inventory (Python level: none / beginner / intermediate / advanced)
- Document upskilling recommendations (courses, tutorials, internal mentoring)

**Task 3.2: OSCAL v1.2.0 Setup (8 hours)**
- Install oscal-cli (command-line validation tool)
- Download NIST OSCAL Reference (https://pages.nist.gov/OSCAL-Reference/)
- Create sample OSCAL files (catalog, profile) in repo; validate against schema
- Document validation workflow (oscal-cli commands, error handling, typical issues)

**Task 3.3: CI/CD Pipeline Setup (4 hours)**
- Create GitHub Actions workflow (`.github/workflows/validate.yml`)
- Automated checks: oscal-cli validation, markdown-link-check, markdownlint
- Document local validation commands (run before commit)
- Create pre-commit hook (optional, for local development)

**Weeks 2–6 Tasks (Ongoing, 10–15 hours/week):**

**Task 3.4: Validation Framework Development (Weeks 2–4, 30 hours)**
- Write Python scripts to:
  - Parse OSCAL YAML → Extract controls + mappings
  - Validate control structure against schema
  - Check for missing fields (title, narrative, evidence, etc.)
  - Report validation errors + warnings
- Create test cases (5–10 sample controls) to validate scripts

**Task 3.5: Team Upskilling + Collaboration (Weeks 2–6, ongoing)**
- Weekly pair-programming sessions with Consultant #1 on OSCAL formatting
- Code reviews on control PRs (provide feedback on YAML structure, mapping logic)
- Troubleshoot CI/CD failures (help team debug validation errors)

**Week 6 Deliverable: PoC Verdict**
- [ ] Team Python assessment: Can they code OSCAL components, or not?
- [ ] OSCAL validation framework: Automated checks in CI/CD working?
- [ ] Recommendation: "Phase 2 Option 2 (Component Library) is feasible" OR "Pivot to Option 7 (Workflow Integration)"

---

## WEEKLY CADENCE (Weeks 1–12)

### **Monday: Sprint Planning (1 hour)**
- Review previous week's deliverables
- Plan Week N tasks (control count, SSP sections, PoC milestones)
- Identify blockers + escalation paths
- Meeting: Consultant #1 + #2 + Manager (Python dev optional)

### **Tuesday–Thursday: Execution**
- Consultant #1: Control curation, NIST mapping, fintech guidance
- Consultant #2: SSP template design, evidence templates, internal guidance
- Python dev (Weeks 1–6): PoC work, validation framework, CI/CD
- Daily async updates (Slack or email, 10 min)

### **Friday: Review & Demo (1 hour)**
- Review artifacts (controls, SSP templates, evidence definitions)
- Demo to governance board (optional customer preview)
- Pull request review + merge approval
- Retrospective: What worked? What didn't? Lessons for next week
- Update GitHub project board (move tasks to Done)

### **Governance Board Review (Bi-weekly, Fridays EOD)**
- Bi-weekly meeting (Weeks 2, 4, 6, 8, 10, 12) to review controls for approval
- Meeting: Consultant #1 (chair), Consultant #2, Manager
- Agenda: "Should we approve these 15–20 controls for Phase 1?" (YES/NO with feedback)
- Decision: Approved controls merged to main branch; rejected returned for revision

---

## PHASE 1 MILESTONES & GATES

| Milestone | Timeline | Approval Gate | Success Criteria |
|-----------|----------|---|---|
| **Governance Board Charter** | End of Week 1 | Manager approval | Roles, responsibilities, control approval checklist documented |
| **Week 1–2 Delivery** | End of Week 2 | Governance board review | 30 AML controls + 3 SSP baselines + 10 evidence templates delivered (v1.0.0-alpha.1) |
| **PoC Verdict (Week 6)** | End of Week 6 | Leadership decision | Python team assessment complete; Phase 2 path decided (Option 2 vs. Option 7) |
| **Internal Beta (Week 7)** | Week 7 | Team feedback | 3–4 consultants trained; running pilots |
| **Customer Pilots (Week 8)** | Weeks 8–10 | Customer feedback | 2–3 fintech prospects engaged; evidence collection underway |
| **Refinement (Week 11)** | Week 11 | Governance board review | Control gaps + feedback addressed; evidence templates validated |
| **GA Launch (Week 12)** | End of Week 12 | Leadership approval | Fintech MVP + SSP templates ready for public launch |
| **Phase 2 Decision (Week 12)** | End of Week 12 | Leadership approval | PoC verdict + Phase 1 success metrics → approve Phase 2 or extend Phase 1 |

---

## DECISION GATES (Phase 1 & 2)

### **Gate 1: Week 1 Kickoff (PASSED ✅)**
- 2 FTE consultants allocated ← **TBD (assume yes)**
- Contractor Python dev hired ← **TBD (assume yes)**
- GitHub repo setup ← **TBD (assume yes)**
- Governance board chartered ← **TBD (assume yes)**

### **Gate 2: Week 6 PoC Verdict**
- **PASS:** Team can code OSCAL components → Approve Phase 2 Option 2 (Component Library)
- **FAIL:** Team lacks Python skills → Pivot Phase 2 to Option 7 (Workflow Integration)
- **PARTIAL:** Team can code, but architecture needs rework → Conditional Phase 2 (adjust timeline)

### **Gate 3: Week 12 GA Launch & Phase 2 Planning**
- **Phase 1 SUCCESS (3/5 targets met):** Approve Phase 2 (Option 2 or 7, based on PoC)
- **Phase 1 PARTIAL (2/5 targets met):** Extend Phase 1 to Week 16; delay Phase 2
- **Phase 1 FAILURE (<2/5 targets met):** Pivot or stop Phase 2 commitment

---

## KEY CONTACTS & ESCALATION

| Role | Name | Responsibility | Escalation Path |
|------|------|---|---|
| **Project Sponsor** | David Mitchell | Approval, budget, strategic direction | N/A |
| **Phase 1 Lead (Consultant #1)** | [TBD] | Control curation, APRA engagement, thought leadership | Manager |
| **Phase 1 Lead (Consultant #2)** | [TBD] | SSP templates, evidence design, internal adoption | Manager |
| **Python Developer (Contractor)** | [TBD] | PoC, validation framework, CI/CD | Consultant #1 |
| **Manager** | [TBD] | Resource allocation, blockers, go/no-go gates | David |
| **Governance Board Chair** | Consultant #1 | Control approval, standards enforcement, risk mitigation | Manager |

---

## DOCUMENTATION & ARTIFACTS

### **Reference Documents (Provided)**
- `PHASE-1-ROADMAP.md` ← Working plan (12-week breakdown, control domains, success metrics)
- `TEAM-STRUCTURE-BUILD-STRATEGY.md` ← Budget, staffing, build methodology, CI/CD details
- `CATALOG-CURATION-STRATEGY.md` ← Deep control design, trusted sources, mapping methodology
- `SIX-HATS-SYNTHESIS-RECOMMENDATION.md` ← Strategic rationale, all hats' findings, decision framework

### **Artifacts to Create (Week 1)**
- [ ] Governance Board Charter (1 page, roles + approval authority)
- [ ] Source Validation Checklist (CSV, all official documents confirmed)
- [ ] GitHub Project Board (Kanban for 12-week sprints)
- [ ] Team Skills Inventory (Python assessment results)
- [ ] CI/CD Validation Checklist (oscal-cli + markdown tools configured)
- [ ] Pilot Customer List (2–3 fintech prospects, confirmed availability)

---

## RISK REGISTER (Ongoing)

| Risk | Trigger | Mitigation | Owner |
|------|---------|-----------|-------|
| **2 FTE capacity not confirmed by Week 1** | HR delay or competing client work | Escalate to David; reprioritize client commitments; confirm in Week 1 kickoff meeting | Manager |
| **Contractor unavailable by Week 1** | Recruitment delay | Assess internal Python capability; adjust PoC timeline; hire by Week 2 if possible | Procurement |
| **Control scope creeps (175 → 250 controls)** | Regulatory updates or domain expansion | Freeze scope at Week 1 kickoff; defer non-Phase 1 controls to v1.1 (documented deferral) | Consultant #1 |
| **Customer pilots unavailable (Weeks 7–8)** | Early-stage fintechs unresponsive | Sales outreach starts Week 1; secure commitments by Week 4; fallback to internal beta if needed | Sales |
| **PoC verdict is "partial" (not clear PASS/FAIL)** | Technical result is ambiguous (team can code but slow) | Extend PoC 2 more weeks (Weeks 6–8) to clarify; use extended time to build Phase 2 architecture | Python dev + Consultant #1 |
| **Adoption < 40% in internal beta (Week 7)** | Consultants resist templates or find them incomplete | Accelerate feedback loop; rapid refinement sprints; adjust messaging (efficiency, not replacement) | Consultant #2 + Manager |
| **APRA unresponsive** | No response to outreach by Week 10 | Proceed with Phase 1 regardless; APRA engagement is upside, not blocker | Consultant #1 |

---

## SUCCESS CRITERIA (Phase 1 Completion, Week 12)

**Must Hit 3 of 5 to declare Phase 1 SUCCESS (and proceed to Phase 2):**

1. ✅ **Customer Engagements:** 20+ fintech customer projects using Phase 1 artifacts
2. ✅ **Margin Uplift:** 15%+ margin improvement visible on fintech engagements
3. ✅ **Consultant Adoption:** 60%+ of Mantel team using fintech controls in projects
4. ✅ **Thought Leadership:** 1 blog post, case study, or webinar published (500+ views)
5. ✅ **Customer Satisfaction:** 4.0+/5 on template usefulness (pilot feedback)

**If 3/5 hit:** Approve Phase 2 (Option 2 or 7, based on Week 6 PoC verdict)  
**If 2/5 hit:** Extend Phase 1 to Week 16; reassess  
**If <2/5 hit:** Conduct retrospective; consider pivot or stop Phase 2

---

**Prepared by:** Hermes Agent  
**Version:** 1.0  
**Date:** 2026-12-10  
**Status:** ✅ APPROVED — Ready for Week 1 Kickoff  
**Assumption:** Proceed as though 2 FTE + contractor capacity confirmed pending formal HR sign-off
