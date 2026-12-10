# MANTEL OSCAL PLATFORM EVOLUTION — COMPLETE DELIVERABLES INDEX
## Decision Record, Strategic Plans, and Operational Roadmaps

**Decision Date:** 2026-12-10  
**Status:** ✅ **APPROVED** — Phase 1 Kickoff Authorized  
**Assumption:** Proceed as though 2 FTE + contractor capacity confirmed (pending formal HR sign-off)

---

## EXECUTIVE SUMMARY

Mantel Group has committed to evolving the **oscal-control-layer-registry** from a control taxonomy reference into a comprehensive fintech compliance capability platform. After a **6-hat structured analysis** (Blue, White, Green, Yellow, Black, Red thinking), the recommended path is:

**Phase 1 (Weeks 1–12):** Fintech MVP + SSP Templates  
- **Success Probability:** 70–75% (vs. 50–65% baseline)
- **Expected Margin Uplift:** 18–22% (vs. 15%+ target)
- **Defensibility:** HIGH (fintech-specific OSCAL IP)

**Phase 2 (Weeks 13–26, conditional):** Component Library (IF PoC passes Week 6) OR Workflow Integration (IF PoC fails)

**Phase 3 (Weeks 27+, contingent):** Assessment Automation or Composability expansion

---

## DELIVERABLE DOCUMENTS (5 Strategic Files + This Index)

### **1. PHASE-1-GO-LIVE-KICKOFF.md** ← **START HERE**
**Purpose:** Operational kickoff document for Week 1  
**Use:** Give to team on Day 1; reference throughout Phase 1  
**Key Sections:**
- Decision record (approval documented)
- 6 immediate actions (confirm team, hire contractor, setup GitHub, governance board, sources, customer pilots)
- Week 1–2 sprint plan (detailed task breakdown for Consultant #1, #2, Python dev)
- Weekly cadence (Monday planning, Tue–Thu execution, Friday review)
- Phase 1 milestones + gates
- Risk register + escalation paths
- Success criteria (must hit 3 of 5 to proceed to Phase 2)

**Audience:** Mantel leadership, project manager, Phase 1 team

---

### **2. SIX-HATS-SYNTHESIS-RECOMMENDATION.md**
**Purpose:** Strategic synthesis of all 6 hat perspectives + decision framework  
**Use:** Rationale document; reference for why this path was chosen  
**Key Sections:**
- Executive summary (recommendation, success probability, confidence level)
- 6 hats findings consolidated (Blue, White, Green, Yellow, Black, Red)
- Consolidated risk matrix (top 5 risks, mitigations)
- 4 decision gates (Gate 1 passed ✅; Gates 2–4 scheduled)
- Final recommendation memo (leadership approval template)

**Audience:** Mantel leadership, board-level stakeholders, decision-makers

---

### **3. PHASE-1-ROADMAP.md**
**Purpose:** Detailed 12-week execution plan with control scope + team roles  
**Use:** Working reference for phases & deliverables  
**Key Sections:**
- Weekly breakdown (Weeks 1–12: scope definition, curation, integration, testing, thought leadership, GA)
- Fintech control curation (8 domains, 175 controls, trusted sources)
- Control categories (AML-30, KYC-25, Fraud-30, Wire-20, Privacy-25, AC-20, Logging-20, IR/BC-15)
- Official sources & references (NIST, APRA, FATF, PCI, AU/NZ ISM)
- Success metrics dashboard

**Audience:** Consultant #1 (control lead), Consultant #2 (template lead), compliance team

---

### **4. TEAM-STRUCTURE-BUILD-STRATEGY.md**
**Purpose:** Organizational design, skill gaps, build methodology, budget  
**Use:** Staffing plan + engineering roadmap  
**Key Sections:**
- Phase 1–3 team structures (org chart, roles, FTE allocation)
- Skill matrix + gap analysis (what team has, what's missing, training plan)
- Build methodology (1-week agile sprints, quality gates, PR review)
- CI/CD strategy (GitHub Actions, oscal-cli validation, test coverage)
- Budget summary ($50K Phase 1, $88–118K Phase 2, $30–50K Phase 3)
- Vendor integration strategy (Phase 1 standalone, Phase 2 conditional)
- Knowledge capture & runbooks (documentation, cross-training)

**Audience:** Mantel engineering, manager, finance (budget approval)

---

### **5. CATALOG-CURATION-STRATEGY.md**
**Purpose:** Deep control design, source authority, mapping methodology, governance  
**Use:** Reference for Consultant #1 during curation work  
**Key Sections:**
- Control catalog overview (scope, why it matters)
- Trusted sources hierarchy (NIST 800-53 primary, APRA CPS-234 core)
- 8 fintech control domains (detailed per domain)
- CPS-234 → NIST 800-53 mapping methodology + rationale
- Evidence templates (logs, policies, audit reports)
- Versioning + update cadence (semantic versioning, quarterly reviews)
- Governance board structure + control review checklist

**Audience:** Consultant #1 (control architect), governance board, compliance team

---

### **6. THIS FILE: DELIVERABLES INDEX**
**Purpose:** Navigation guide + summary of all deliverables  
**Use:** Point people to the right document for their role

---

## HOW TO USE THESE DOCUMENTS

### **If You're the Project Sponsor (David)**
1. Read: **PHASE-1-GO-LIVE-KICKOFF.md** (decision record + Week 1 actions)
2. Review: **SIX-HATS-SYNTHESIS-RECOMMENDATION.md** (why this path)
3. Delegate: Give Week 1 kickoff doc to manager + team

### **If You're the Project Manager**
1. Read: **PHASE-1-GO-LIVE-KICKOFF.md** (full document; this is your playbook)
2. Create: Governance board charter + team access
3. Schedule: Week 1 kickoff meeting + governance board
4. Monitor: Weekly cadence (Monday planning, Friday review)
5. Track: Risk register + success metrics dashboard

### **If You're Consultant #1 (Control Lead)**
1. Read: **CATALOG-CURATION-STRATEGY.md** (deep control design reference)
2. Reference: **PHASE-1-ROADMAP.md** (weekly control targets)
3. Download: Official sources (NIST, APRA, FATF, PCI, au/NZ ISM)
4. Week 1: Governance board kickoff + scope sign-off
5. Weeks 1–2: Begin CPS-234 → NIST 800-53 mapping (30 AML controls v1.0.0-alpha.1)
6. Weeks 3–6: Continue curation + control approval reviews (bi-weekly governance meetings)
7. Weeks 7–10: Customer pilot coordination + evidence template validation
8. Weeks 11–12: Refinement + thought leadership (blog, case study, APRA outreach)

### **If You're Consultant #2 (SSP & Evidence Lead)**
1. Read: **PHASE-1-ROADMAP.md** (SSP template design section)
2. Reference: **TEAM-STRUCTURE-BUILD-STRATEGY.md** (team roles + skill matrix)
3. Week 1: Governance board kickoff + architecture scope sign-off
4. Weeks 1–2: Sketch 3 fintech SSP baselines (payment processor, neobank, fintech platform)
5. Weeks 3–6: Finalize SSP templates + design evidence template library
6. Weeks 7–8: Beta launch with internal consultants (3–4 pilot users)
7. Weeks 8–10: Customer pilot coordination (help fintech customers collect evidence)
8. Week 11–12: Refinement + internal adoption guidance (quick-start, videos, Slack bot)

### **If You're the Contractor Python Developer**
1. Read: **TEAM-STRUCTURE-BUILD-STRATEGY.md** (CI/CD section)
2. Reference: **PHASE-1-ROADMAP.md** (technical validation requirements)
3. Week 1: Team Python assessment + OSCAL v1.2.0 setup + CI/CD pipeline
4. Weeks 2–4: Validation framework development (Python scripts for OSCAL checking)
5. Weeks 2–6: Team upskilling (pair programming, code reviews, CI/CD troubleshooting)
6. Week 6: **PoC VERDICT** — Can team code OSCAL components, or not?
   - If YES → Recommend Phase 2 Option 2 (Component Library)
   - If NO → Recommend Phase 2 Option 7 (Workflow Integration)

### **If You're Leadership (Budget, Approval)**
1. Read: **PHASE-1-GO-LIVE-KICKOFF.md** (decision record + success criteria)
2. Review: **SIX-HATS-SYNTHESIS-RECOMMENDATION.md** (strategic rationale)
3. Approve: 2 FTE allocation + $50K Phase 1 budget (pending formal HR confirmation)
4. Monitor: 4 decision gates (Approval ✅, Week 1, Week 6 PoC, Week 12 GA)
5. Gate 2 (Week 6): Decide Phase 2 path based on PoC verdict
6. Gate 3 (Week 12): Decide Phase 2 approval based on Phase 1 success (3 of 5 targets)

---

## KEY ASSUMPTIONS (Risk Register)

| Assumption | Risk | Mitigation |
|-----------|------|-----------|
| **2 FTE + contractor capacity confirmed** | HR delay, competing client work | Confirm in Week 1 kickoff; non-negotiable |
| **Fintech expertise → reusable templates** | High-touch compliance ≠ reusable patterns | Customer pilots (Weeks 7–8) validate |
| **Consultants adopt templates (80%+ target)** | Resistance to commodification; adoption < 30% | Frame as efficiency (more engagements, faster delivery, margin uplift) |
| **APRA engagement unlocks revenue** | Regulators move slow; model depends on this | APRA is upside, not blocker; Phase 1 proceeds regardless |
| **Week 6 PoC gives clear verdict** | Technical result is ambiguous (partial success) | Extend PoC 2 weeks if needed; clarify before Phase 2 commitment |
| **Phase 1 success funds Phase 2** | Early fintech revenue is lower than projected | Adjust Phase 2 scope/timing based on actual Phase 1 ARR |

---

## PHASE 1 SUCCESS CRITERIA (Week 12 Gate)

**Hit 3 of 5 to declare SUCCESS and proceed to Phase 2:**

1. ✅ **Customer Engagements:** 20+ fintech projects using Phase 1 artifacts
2. ✅ **Margin Uplift:** 15%+ margin improvement on fintech engagements
3. ✅ **Consultant Adoption:** 60%+ of Mantel team using fintech controls
4. ✅ **Thought Leadership:** 1 blog post, case study, or webinar (500+ views)
5. ✅ **Customer Satisfaction:** 4.0+/5 on template usefulness (pilot feedback)

**If Phase 1 SUCCESS:** Approve Phase 2 (Option 2 or 7, based on Week 6 PoC verdict)  
**If Phase 1 PARTIAL (2/5):** Extend Phase 1 to Week 16; reassess  
**If Phase 1 FAILURE (<2/5):** Conduct retrospective; consider pivot or stop

---

## GITHUB REPO STRUCTURE (Expected After Phase 1)

```
oscal-control-layer-registry/
├── catalogs/
│   └── fintech-controls-v1.0/
│       ├── controls.yaml (AML, KYC, fraud, wire, privacy, AC, logging, IR/BC)
│       ├── control-sources.csv (CPS-234 → NIST mapping)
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
├── .github/
│   └── workflows/
│       └── validate.yml (oscal-cli + markdown validation)
├── PHASE-1-GO-LIVE-KICKOFF.md ← Operational plan
├── PHASE-1-ROADMAP.md ← Strategic plan
├── TEAM-STRUCTURE-BUILD-STRATEGY.md ← Staffing + build plan
├── CATALOG-CURATION-STRATEGY.md ← Deep control reference
├── SIX-HATS-SYNTHESIS-RECOMMENDATION.md ← Decision rationale
├── README.md ← Public overview
├── QUICKSTART.md ← User guide
└── GETTING-STARTED-FINTECH.md ← Fintech-specific onboarding

Git history (expected by Week 12):
  - 50+ commits (control additions, template refinement, evidence design)
  - 20+ pull requests (governance board reviews, customer feedback iterations)
  - Semantic versioning: v1.0.0-alpha.1 (Week 2) → v1.0.0-beta.1 (Week 8) → v1.0.0 (Week 12)
```

---

## PHASE 1.1 (POST-GA, WEEKS 13–16): SOC 2 & SERVICE ORGANIZATION CONTROLS

**Approved via Option B: Defer SOC 2 to v1.1.0 release**

**New Document:** `PHASE-1.1-ROADMAP.md` (in repo root)
- **Scope:** Add ~50 SOC 2 controls (AICPA Trust Services Criteria) under Fintech/; add CIRMP, AESCSF & SOCI Act controls under Government/ (critical-infrastructure & energy frameworks, NOT fintech)
- **Timeline:** Weeks 13–16 (4 weeks post-Phase 1 GA launch)
- **Effort:** 1 FTE (Consultant #1) + 0.5 FTE (Consultant #2)
- **Cost:** $500–1K (mostly labor already budgeted)
- **Target Release:** v1.1.0 (semantic versioning: non-breaking addition)

**Phase 1.1 Execution:**
1. **Week 13:** Download AICPA SOC 2 Trust Services Criteria; map to NIST 800-53
2. **Week 13:** CIRMP clarified (SOCI Act program); download + map to NIST 800-53 (cross-sector)
3. **Week 14:** Create 50 SOC 2 control YAML definitions + implementation guidance per framework (SOC 2 → service orgs; CIRMP → cross-sector critical infrastructure; AESCSF → energy sector)
4. **Week 14:** Design evidence templates (logs, policies, audit reports)
5. **Week 15:** Governance board bi-weekly review + approval of all controls
6. **Week 15:** Merge SOC 2 controls into v1.1 branch; integrate into catalog (SOC 2 under Fintech; CIRMP/AESCSF/SOCI under Government)
7. **Week 16:** Internal beta testing (2–3 service org customers); refinement
8. **Week 16:** v1.1.0 GA release + public announcement

**CIRMP — RESOLVED ✅:** CIRMP = Critical Infrastructure Risk Management Program (Australia's SOCI Act). Cross-sector applicability (responsible entities across all covered critical-infrastructure sectors); scope set by the SOCI Act, not by industry. Official source: Australian Cyber Security Centre (ACSC). ~25–30 controls mapped to NIST 800-53 (CA, RA, IR, CP, CM).

**Timeline Impact:** Phase 1.1 (Weeks 13–16) runs PARALLEL to Phase 2 planning, NOT sequential.
- Phase 1.1 and Phase 2 START together (Week 13 = end of Phase 1 GA + start of Phase 1.1 + Phase 2 planning)
- No delay to Phase 2 (Week 17 start for Component Library or Workflow Integration)

---

## NEXT STEPS (This Week)

**Immediate Actions (Do This Week):**

1. [ ] **Confirm Team & Capacity**
   - Lock in 2 FTE consultant assignments (Manager)
   - Approve 0.5 FTE contractor Python dev (Procurement)
   - Expected: Week 1 kickoff meeting confirmed

2. [ ] **Hire Contractor Python Developer**
   - Initiate search ($3.1K/week, 8 weeks, Python + OSCAL skills)
   - Target start: Week 1, Day 1
   - Expected: Contractor offer extended

3. [ ] **GitHub Repo Setup**
   - Enable repo access + branch protection (Engineering)
   - Install CI/CD validation (oscal-cli, markdown tools)
   - Create GitHub project board (Kanban)
   - Expected: Repo ready for Week 1 commit

4. [ ] **Governance Board Charter**
   - Schedule kickoff meeting (Week 1, Day 2)
   - Confirm Consultant #1 as chair, Consultant #2 + Manager as members
   - Expected: Charter drafted, meeting scheduled

5. [ ] **Official Sources Download**
   - Download NIST, APRA, FATF, PCI, AU/NZ ISM documents (Consultant #1)
   - Validate versions + confirm official (not 3rd-party)
   - Expected: Source validation checklist completed

6. [ ] **Customer Pilot Outreach**
   - Identify 2–3 early-stage fintech prospects (Sales)
   - Secure written commitment for Weeks 7–8 participation
   - Expected: Pilot customer list confirmed

---

## DOCUMENT USAGE QUICK-START

```
START HERE:
  └─ PHASE-1-GO-LIVE-KICKOFF.md (Week 1 operational plan)
     ├─ For project sponsor: Read decision record + Week 1 actions
     ├─ For project manager: Read full document; it's your playbook
     ├─ For compliance teams: Read Weeks 1–2 sprint plan + milestones

THEN READ (by role):
  ├─ Leadership: SIX-HATS-SYNTHESIS-RECOMMENDATION.md (why this path)
  ├─ Consultant #1: CATALOG-CURATION-STRATEGY.md (control design deep-dive)
  ├─ Consultant #2: PHASE-1-ROADMAP.md (SSP template targets)
  ├─ Python Dev: TEAM-STRUCTURE-BUILD-STRATEGY.md (CI/CD + build methodology)
  └─ Engineer: TEAM-STRUCTURE-BUILD-STRATEGY.md (full engineering section)

REFERENCE (Ongoing):
  └─ All 5 documents + This Index (keep in repo root)
```

---

## CONTACTS & ESCALATION

| Role | Responsibility | Escalation |
|------|---|---|
| **David Mitchell (Sponsor)** | Strategic approval, budget, blockers | N/A |
| **Manager** | Resource allocation, weekly cadence, gates | David |
| **Consultant #1** | Phase 1 delivery lead (controls) | Manager |
| **Consultant #2** | Phase 1 delivery lead (templates) | Manager |
| **Python Dev (Contractor)** | PoC delivery, CI/CD, team upskilling | Consultant #1 |
| **Governance Board** | Control approval, standards enforcement | Manager |

---

**Prepared by:** Hermes Agent  
**Decision Date:** 2026-12-10  
**Status:** ✅ **APPROVED** — Phase 1 Kickoff Ready  
**Assumption:** Proceed as though 2 FTE + contractor capacity confirmed pending formal HR sign-off  
**Next Meeting:** Week 1 Governance Board Kickoff (TBD date/time)
