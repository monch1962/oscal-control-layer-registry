# PHASE 2 DELIVERABLE: TEAM STRUCTURE & BUILD STRATEGY
## Multi-Phase Execution Plan for Mantel OSCAL Platform Evolution

**Status:** Foundation for Phase 2–3 planning (follows Phase 1 roadmap)  
**Scope:** Team structure, skill requirements, build methodology, vendor integration strategy  
**Applies to:** All 8 options (Green Hat) but focused on recommended path (Option 6+3 → Option 2 PoC)

---

## TABLE OF CONTENTS

1. [Core Team Structure](#core-team-structure)
2. [Skill Matrix & Gap Analysis](#skill-matrix--gap-analysis)
3. [Build Methodology](#build-methodology)
4. [CI/CD & Infrastructure](#cicd--infrastructure)
5. [Vendor Integration Strategy](#vendor-integration-strategy)
6. [Knowledge Capture & Maintenance](#knowledge-capture--maintenance)
7. [Risk Mitigation & Contingencies](#risk-mitigation--contingencies)
8. [Budget & Timeline Summary](#budget--timeline-summary)

---

## CORE TEAM STRUCTURE

### **Phase 1: Fintech MVP + SSP Templates (Weeks 1–12)**

```
┌─────────────────────────────────────────────────┐
│ PHASE 1 TEAM (12 weeks, 2.25 FTE)              │
├─────────────────────────────────────────────────┤
│ 1. Compliance Consultant #1 (1 FTE)            │
│    └─ Fintech Control Architecture Lead        │
│    └─ Reports: Compliance Manager              │
│                                                 │
│ 2. Compliance Consultant #2 (1 FTE)            │
│    └─ SSP Templates & Evidence Lead            │
│    └─ Reports: Compliance Manager              │
│                                                 │
│ 3. Contract Python Developer (0.5 FTE)         │
│    └─ OSCAL Validation & PoC Engineer          │
│    └─ Reports: Compliance Manager              │
│    └─ Duration: Weeks 1–6 only (PoC phase)     │
│                                                 │
│ 4. Marketing Support (0.25 FTE)                │
│    └─ Thought Leadership & Outreach            │
│    └─ Reports: Marketing Director (shared)     │
│    └─ Duration: Weeks 9–10 only                │
└─────────────────────────────────────────────────┘
```

**Key principles:**
- Compliance consultants lead (they own control/template expertise)
- Python developer is contractor (no headcount commitment; PoC decision point at Week 6)
- Marketing is shared resource (not dedicated)
- No dedicated product manager (Consultant #1 owns prioritization + customer feedback)

---

### **Phase 2: Component Library Build (IF PoC passes, Weeks 13–26)**

```
┌──────────────────────────────────────────────────────┐
│ PHASE 2 TEAM (14 weeks, 1.75 FTE + decisions)       │
├──────────────────────────────────────────────────────┤
│ 1. Compliance Consultant #1 (0.5 FTE)               │
│    └─ Continue control curation + customer feedback │
│    └─ Oversee component architecture                │
│                                                      │
│ 2. Senior Engineer / Architect (1 FTE)              │
│    └─ OSCAL Component Design & Validation           │
│    └─ Leads Python/templating implementation        │
│    └─ HIRE (new role; $150–180K/yr)                │
│    └─ OR contract architect ($50–70K for 14 wks)    │
│                                                      │
│ 3. Junior Developer / QA (0.25 FTE)                 │
│    └─ CI/CD setup, testing, deployment              │
│    └─ Grows into Phase 3 DevOps lead                │
│    └─ HIRE (new role; $70–90K/yr)                   │
│                                                      │
│ DECISION POINT (Week 6, Phase 1):                  │
│ PoC PASS → Launch Phase 2 as above                │
│ PoC FAIL → Pivot to Option 7 (Workflow-integrated) │
│           → Depart from component build            │
│           → Focus on vendor integrations instead    │
└──────────────────────────────────────────────────────┘
```

**Key changes:**
- Shift from pure compliance to engineering-led component work
- Hire architect + junior dev (or use contractors to defer headcount)
- Compliance consultant moves to oversight role (0.5 FTE)

---

### **Phase 3: Options (Post-Phase 1 Success)**

#### **Path A: If Phase 2 (Component Library) Succeeds**

```
┌──────────────────────────────────────────────────────┐
│ PHASE 3A TEAM (8+ weeks, 2 FTE)                      │
├──────────────────────────────────────────────────────┤
│ 1. Product Manager (1 FTE, hired or promoted)       │
│    └─ Feature prioritization, customer feedback      │
│    └─ Roadmap: Assessment Automation, Composability  │
│    └─ Pricing & monetization strategy               │
│                                                      │
│ 2. Senior Engineer (continues from Phase 2)         │
│    └─ Assessment automation implementation           │
│    └─ Registry/versioning infrastructure             │
│                                                      │
│ 3. Customer Success / Sales (0.5 FTE, existing)     │
│    └─ Pilot expansion, pricing models               │
│    └─ Partner channel management                     │
└──────────────────────────────────────────────────────┘
```

#### **Path B: If Phase 2 (PoC) Fails → Option 7 (Workflow-integrated)**

```
┌──────────────────────────────────────────────────────┐
│ PHASE 3B TEAM (12 weeks, 1.5 FTE)                    │
├──────────────────────────────────────────────────────┤
│ 1. DevOps / Integration Engineer (1 FTE, hired)      │
│    └─ Vendor integrations: Git, CI/CD, GRC tools    │
│    └─ Workflow automation (GitHub Actions, etc.)     │
│                                                      │
│ 2. Compliance Consultant #1 (0.5 FTE)              │
│    └─ Workflow design, control mapping               │
│    └─ Vendor partnership management                  │
└──────────────────────────────────────────────────────┘
```

---

## SKILL MATRIX & GAP ANALYSIS

### **Phase 1 Required Skills**

| Skill | Consultant #1 | Consultant #2 | Python Dev | Availability | Priority |
|-------|---|---|---|---|---|
| **APRA CPS-234 Expertise** | ✅ HIGH (assumed) | ⭐ MEDIUM | — | On day 1 | CRITICAL |
| **AML/CFT Compliance** | ✅ HIGH (assumed) | ✅ MEDIUM | — | On day 1 | CRITICAL |
| **NIST 800-53 Mapping** | ✅ HIGH (assumed) | ✅ HIGH | — | On day 1 | CRITICAL |
| **PCI DSS Knowledge** | ⭐ MEDIUM | ✅ MEDIUM | — | Day 1–2 (trainable) | HIGH |
| **Fintech Architecture** | ✅ HIGH (assumed) | ✅ HIGH | — | On day 1 | CRITICAL |
| **OSCAL v1.2.0 Format** | ⭐ MEDIUM (new) | ⭐ MEDIUM (new) | ✅ HIGH | Weeks 1–2 (ramp-up) | HIGH |
| **GitHub/Git Workflow** | ⭐ MEDIUM (trainable) | ⭐ LOW (trainable) | ✅ HIGH | Week 1 (2h training) | MEDIUM |
| **Control Mapping** | ✅ HIGH (core skill) | ✅ HIGH | — | On day 1 | CRITICAL |
| **SSP Authoring** | ✅ HIGH | ✅ HIGH (core skill) | — | On day 1 | CRITICAL |
| **Evidence Frameworks** | ✅ HIGH | ✅ HIGH | — | On day 1 | CRITICAL |
| **Python 3.9+** | ❌ — | ❌ — | ✅ HIGH | Day 1 (contractor) | MEDIUM (Phase 1) |
| **OSCAL Validation Tools** | ⭐ MEDIUM (new) | ⭐ MEDIUM (new) | ✅ HIGH | Weeks 1–2 (ramp-up) | HIGH |
| **Writing/Documentation** | ✅ HIGH | ✅ HIGH | ⭐ MEDIUM | On day 1 | MEDIUM |
| **Customer Communication** | ✅ HIGH | ✅ HIGH | ⭐ LOW | On day 1 | MEDIUM |

**Legend:** ✅ = Strong fit (day 1 ready) | ⭐ = Trainable (ramp-up needed) | ❌ = Not required

### **Phase 2 Skill Gaps (Component Library Path)**

| Skill | Availability | Hire/Train | Priority |
|-------|---|---|---|
| **Systems Architecture** | ❌ Not on current team | HIRE architect ($50–70K contract, 14 wks) | CRITICAL |
| **Python OOP Design** | ⭐ Partial (Phase 1 contractor) | HIRE/contract senior engineer ($150–180K/yr or $50–70K 14-wk) | CRITICAL |
| **Component Testing Frameworks** | ⭐ Unknown | TRAIN (2 weeks) | HIGH |
| **OSCAL Templating (Jinja2)** | ❌ Not on team | TRAIN architect + engineer (1 week) | HIGH |
| **Semantic Versioning & Registries** | ❌ Not on team | TRAIN engineer (1 week) | MEDIUM |
| **CI/CD Pipeline (GitHub Actions, Jenkins)** | ⭐ Partial | HIRE/train junior dev ($70–90K/yr or $25K contractor 14 wks) | HIGH |

### **Phase 1 Training Plan (Weeks 1–2)**

| Topic | Duration | Owner | Audience | Outcome |
|-------|----------|-------|----------|---------|
| **OSCAL v1.2.0 Format & Tools** | 4 hours | Python dev | Both consultants | Can read/write OSCAL YAML; validate with oscal-cli |
| **Git Workflow for Compliance** | 2 hours | Python dev | Both consultants | Can commit, branch, merge; understand PR review process |
| **CPS-234 → NIST 800-53 Mapping** | 4 hours | Consultant #1 | Consultant #2 + team | Consensus on mapping rationale (CPS-234 covers 800-53 families?) |
| **Evidence Template Design** | 3 hours | Consultant #2 | Consultant #1 | Agreement on evidence types per control (logs, policies, audit reports) |
| **Fintech Components Overview** | 2 hours | Consultant #1 | Consultant #2 | Understand payment processor, neobank, fintech platform architectures |

---

## BUILD METHODOLOGY

### **Development Model: Agile (1-week sprints)**

**Sprint Structure:**
- **Monday:** Sprint planning (2 hours)
  - Review backlog: control curation, SSP templates, evidence updates
  - Assign tasks to Consultant #1 & #2
  - Identify blockers (missing CPS-234 details, fintech architecture questions)

- **Tuesday–Thursday:** Development
  - Consultant #1: Control curation, APRA mapping, thought leadership
  - Consultant #2: SSP template design, evidence templates, internal guidance
  - Python dev (Weeks 1–6 only): PoC work, schema validation, CI/CD setup

- **Friday:** Review & Demo (1 hour)
  - Review artifacts (new controls, templates, evidence)
  - Demo to stakeholders (optional customer pilot update)
  - Retrospective: What worked? What didn't?
  - Update GitHub repo (commit all artifacts)

**Artifact Versioning:**
- Phase 1 artifacts: `v1.0.0` (Weeks 1–12)
  - `v1.0.0-alpha.1` (Week 4, internal beta)
  - `v1.0.0-beta.1` (Week 8, customer pilot)
  - `v1.0.0` (Week 12, GA launch)
- Schema compliance: Validate every commit against OSCAL v1.2.0 schema (oscal-cli)

### **Quality Gates (Mandatory Before Each Release)**

| Gate | Check | Owner | Timing |
|------|-------|-------|--------|
| **Control Mapping Accuracy** | CPS-234 → NIST 800-53 mapping peer-reviewed (2 people) | Consultant #1 + #2 | Before commit |
| **OSCAL Schema Validation** | oscal-cli validation passes (no errors) | Python dev (Weeks 1–6) → manual (Weeks 7–12) | Before commit |
| **Evidence Template Completeness** | Every control has 3+ evidence types (logs, policies, audit report) | Consultant #2 | Before Week 6 |
| **Control Narrative Clarity** | Compliance officers (non-Mantel) can understand implementation guidance | Consultant #1 (peer review) | Before commit |
| **Link Validation** | Markdown links + references work (broken links = broken navigation) | Python dev or manual | Before commit |
| **Customer Feedback Integration** | Pilot feedback (Weeks 7–8) addressed before GA launch | Consultants | Before Week 12 |

### **Code/Artifact Review Process**

**Pull Request (PR) Workflow:**
1. Create feature branch: `controls/aml-cps234` or `templates/payment-processor`
2. Commit artifact (YAML, Markdown, CSV)
3. Push to GitHub; create PR
4. Automated checks: oscal-cli validation, link validation, markdown linting
5. Manual review: 1 consultant peer-reviews (20 min avg)
6. Approval & merge to `main` branch
7. Tag release (`v1.0.0-alpha.1`, etc.)

**Review SLA:** 24 hours (keep velocity high)

---

## CI/CD & INFRASTRUCTURE

### **Phase 1: Minimal CI/CD (Manual Validation)**

**Tool Stack:**
- **Git Hosting:** GitHub (Mantel's existing account; assumes `github.com/mantel/oscal-control-layer-registry`)
- **Schema Validation:** oscal-cli (command-line tool, runs locally + in CI)
- **Link Validation:** markdown-link-check (Node.js tool, runs in CI)
- **Markdown Linting:** markdownlint (style check)
- **Secret Management:** None (Phase 1 has no secrets)

**CI Pipeline (GitHub Actions):**
```yaml
name: Phase 1 Validation

on: [push, pull_request]

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Validate OSCAL Schema
        run: |
          oscal-cli catalog validate catalogs/fintech-controls-v1.0/controls.yaml
          oscal-cli profile validate profiles/fintech-baselines/*.yaml
      
      - name: Validate Markdown Links
        run: markdown-link-check **/*.md
      
      - name: Lint Markdown
        run: markdownlint **/*.md
```

**Setup Time:** 2–4 hours (Python dev, Week 1)
**Maintenance:** <1 hour/week (Python dev or Consultant #2 after Week 6)

### **Phase 2: Full CI/CD (If Component Library Build)**

**Additions:**
- **Testing Framework:** pytest (Python unit tests for components)
- **Artifact Registry:** GitHub Packages or PyPI (publish reusable components)
- **Deployment:** Artifact versioning + semantic releases
- **Monitoring:** Test coverage tracking (target: 80%+ code coverage)

**Enhanced CI Pipeline (Phase 2):**
```yaml
name: Phase 2 Build & Test

on: [push, pull_request]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      
      - name: Install Dependencies
        run: pip install -r requirements.txt
      
      - name: Run Tests
        run: pytest tests/ --cov=src --cov-report=xml
      
      - name: Upload Coverage
        uses: codecov/codecov-action@v3
      
      - name: Validate OSCAL
        run: oscal-cli catalog validate catalogs/**/*.yaml
      
      - name: Publish to Registry
        if: github.event_name == 'push' && github.ref == 'refs/heads/main'
        run: |
          python -m pip install build twine
          python -m build
          twine upload dist/*
```

**Setup Time:** 1–2 weeks (senior engineer, Phase 2 Week 1–2)
**Maintenance:** 4–6 hours/week (junior dev, Phase 2+)

---

## VENDOR INTEGRATION STRATEGY

### **Phase 1: No Vendor Integrations (Standalone)**

Fintech controls + SSP templates are GitHub-native (YAML + Markdown). No external tool dependencies.

**Why:** Keeps Phase 1 simple, fast to market, vendor-agnostic.

### **Phase 2: Conditional Vendor Integrations**

#### **Option 2 Path (Component Library):**
- **Git:** GitHub (native, no additional tool)
- **CI/CD:** GitHub Actions (native)
- **Package Registry:** PyPI (Python Package Index) or GitHub Packages
- **No external GRC tools** (components are infrastructure-as-code, not SaaS platform)

#### **Option 7 Path (Workflow-integrated, if PoC fails):**
Integration with 2–3 vendor platforms:

| Vendor | Purpose | Integration | Effort | Risk |
|--------|---------|---|---|---|
| **Workiva** | Cloud GRC platform; supports OSCAL profiles | API integration (create/update assessment plans) | 4 weeks | Medium (API stability) |
| **GitHub Actions** | OSCAL workflow automation | Native triggers (commit → validate → deploy) | 2 weeks | Low |
| **ServiceNow** (optional) | Incident/change management; link to OSCAL assessments | REST API integration | 4 weeks | Medium (ServiceNow config complexity) |

**Vendor Integration Prerequisite (Phase 2):**
- Secure API contracts + SLAs from vendors (Week 1)
- Allocate 4–6 weeks for integration development (Weeks 2–7)
- Run vendor API PoC (1 week) before full build commitment

---

## KNOWLEDGE CAPTURE & MAINTENANCE

### **Phase 1: Documentation Requirements**

| Artifact | Audience | Format | Owner | Frequency |
|----------|----------|--------|-------|-----------|
| **Control Narratives** | Consultants + customers | Markdown in GitHub | Consultant #1 | Every commit |
| **Implementation Guidance** | Consultants + customers | Markdown + code examples | Consultant #2 | Every commit |
| **Evidence Templates** | Customers + auditors | CSV + narrative examples | Consultant #2 | Bi-weekly |
| **Git Workflow Guide** | All team members | Markdown (CONTRIBUTING.md) | Python dev | Week 1 (then as-needed) |
| **Internal Wiki** | Consultants | Confluence or GitHub Wiki | Consultant #1 | Monthly |
| **Customer Case Studies** | Sales + prospects | Blog post + PDF | Consultant #1 + marketing | Every customer win |
| **Thought Leadership** | Industry + prospects | Blog post + webinar | Consultant #1 | Monthly |

**Knowledge Loss Prevention:**
- **Cross-training:** Consultant #1 & #2 shadow each other's work (2 hours/week)
- **Runbook:** "How to maintain fintech controls if Consultant #1 leaves?" (documented by Week 12)
- **Code comments:** Python dev adds docstrings + comments in validation scripts
- **Decision log:** GitHub Discussions or Slack thread recording why certain controls were/weren't included

### **Phase 2 (If Component Library):**

Additional documentation:
- **Component API Reference:** Auto-generated from Python docstrings
- **Deployment Guide:** How to integrate components into client SSPs
- **Architecture Decision Records (ADRs):** Why certain component design patterns were chosen
- **Testing Documentation:** Test cases per component, expected failure modes

---

## RISK MITIGATION & CONTINGENCIES

### **Risk 1: Consultant Adoption < 40% (Phase 1, Week 7)**

| Scenario | Trigger | Action |
|----------|---------|--------|
| Consultants say fintech controls are "too generic" or "don't match our projects" | <40% adoption in beta | Accelerate refinement sprints (Weeks 7–9); collect specific gaps; prioritize fixes; extend adoption timeline to 6 months (not 3) |
| Consultants prefer existing tools (Workiva, RegScale) over GitHub-based approach | <30% say "this is easier than current workflow" | Pivot to Option 7 (Workflow-integrated) earlier; integrate Workiva UI + keep OSCAL backend |

**Mitigation (Proactive):**
- Week 1: Consultant surveys on current control mapping workflow (what pain points?)
- Week 4: Beta pilot with 3–4 "early adopter" consultants; get weekly feedback
- Week 7: Adoption metrics clear; course-correct if <40%

---

### **Risk 2: PoC Shows Python Skills Gap Too Deep (Phase 1, Week 6)**

| Scenario | Trigger | Action |
|----------|---------|--------|
| PoC assessment reveals team has no Python experience; contractor suggests upskilling takes 8+ weeks | PoC verdict = "Python skills insufficient for Phase 2" | Pivot to Option 7 (Workflow-integrated) for Phase 2; focus on vendor integrations + workflow automation (not components) |

**Mitigation (Proactive):**
- Week 1: Python dev runs skills diagnostic (2h, team questionnaire)
- Week 2: If <50% of team comfortable with Python, plan Option 7 as contingency path
- Week 6: PoC verdict informs Phase 2 decision (Option 2 vs. Option 7)

---

### **Risk 3: APRA Unresponsive / Disengaged (Phase 1, Week 10)**

| Scenario | Trigger | Action |
|----------|---------|--------|
| APRA doesn't respond to outreach; refuses to meet | No response by Week 10 or meeting declined | Proceed with Phase 1 as planned; remove "APRA partnership" messaging; still launch GA with defensible fintech authority (Mantel expertise alone is valuable) |

**Mitigation (Proactive):**
- Week 8: Outreach via Mantel's existing APRA contacts (if any) + LinkedIn
- Week 9: Follow up with industry events, fintech forums where APRA attends
- Week 10: Accept reality; reframe launch messaging (not dependent on APRA blessing)

---

### **Risk 4: Customer Pilots Show 30% Time Reduction (not 50%)**

| Scenario | Trigger | Action |
|----------|---------|--------|
| Pilots show templates save only 1 week (vs. expected 2 wks) | Speed data shows <40% improvement | Adjust marketing claim to "30% faster" (still defensible); lower margin uplift target from 15% → 10%; still launch Phase 1 |

**Mitigation (Proactive):**
- Week 7: Run time-tracking test (baseline current SSP authoring time)
- Week 8: Measure template-based SSP authoring time (compare)
- Week 10: Be honest about uplift; adjust messaging

---

### **Risk 5: Consultant #1 Leaves Before Phase 1 Complete**

| Scenario | Trigger | Contingency |
|----------|---------|---|
| Key consultant departs Week 8 | Resignation | Consultant #2 takes control curation lead; external contractor fills template role (cost: $15K for 4 wks); delay GA launch 2 weeks (Week 12 → Week 14) |

**Mitigation (Proactive):**
- Week 1: Cross-train Consultant #2 on control mapping (2h/week shadow)
- Week 4: Document all CPS-234 → 800-53 mapping rationale (wiki + GitHub)
- Week 8: If turnover seems possible, start external contractor recruitment (3-week notice)

---

## BUDGET & TIMELINE SUMMARY

### **Phase 1: 12 Weeks (Fintech MVP + SSP Templates)**

| Item | Cost | Notes |
|------|------|-------|
| **Internal FTE** | — | 2 consultants @ existing salary (included in Mantel payroll) |
| **Contract Python Dev** | $25K | 8 weeks, $3.1K/week (market rate: $60–80/hr × 40h/wk) |
| **Marketing Support** | — | 2 weeks @ 0.25 FTE (included in marketing budget) |
| **Tools & Infrastructure** | $5K | GitHub (existing), oscal-cli (free), CI/CD setup, domain (if separate) |
| **Training & Onboarding** | $2K | External fintech compliance course, OSCAL training (optional) |
| **Customer Incentives** | $10K | Free consulting for 2–3 pilot clients (cost of customer acquisition) |
| **Travel (APRA Engagement)** | $3K | Sydney office visit (if remote not possible) |
| **Contingency** | $5K | Unexpected costs, vendor fees, etc. |
| **TOTAL PHASE 1** | **~$50K** | Incremental cost (FTE salary already in payroll) |

### **Phase 2: 14 Weeks (Component Library Build, IF PoC passes)**

| Item | Cost | Notes |
|------|------|-------|
| **Senior Engineer/Architect** | $50–70K | Contract 14 wks, OR hire + cost $150–180K/yr |
| **Junior Dev/QA** | $20–30K | Contract 14 wks, OR hire + cost $70–90K/yr |
| **Consultant #1** | — | 0.5 FTE (continuing from Phase 1) |
| **Tools & Infrastructure** | $10K | PyPI registry, CI/CD enhancement, test infrastructure |
| **Training** | $3K | Component design patterns, Python architecture |
| **Contingency** | $5K | Scope changes, vendor integrations |
| **TOTAL PHASE 2** | **$88–118K** | Assumes contract hires; lower if internal hiring delays |

### **Phase 2 (Option 7 Path, IF PoC fails)**

| Item | Cost | Notes |
|------|------|-------|
| **DevOps/Integration Engineer** | $50–60K | Contract 12 wks, OR hire + cost $120–150K/yr |
| **Consultant #1** | — | 0.5 FTE (continuing) |
| **Vendor Integration Licenses** | $10–20K | Workiva API access, ServiceNow, GitHub Enterprise (if needed) |
| **Tools & Infrastructure** | $8K | Integration test environments, monitoring |
| **Training** | $3K | Vendor API + workflow automation |
| **Contingency** | $5K | Scope changes |
| **TOTAL PHASE 2 (ALT)** | **$76–96K** | Assumes contract hires |

### **Phase 3: Post-Phase 1 Success (8+ weeks)**

| Item | Cost | Notes |
|------|------|-------|
| **Product Manager** | — | Hire full-time ($120–150K/yr) OR promote internal |
| **Senior Engineer** | — | Continue from Phase 2 (or hire) |
| **Customer Success** | — | 0.5 FTE shared from sales |
| **Tools & Infrastructure** | $5K | Monitoring, analytics, customer dashboards |
| **TOTAL PHASE 3** | **$30–50K** | Incremental (headcount costs separate) |

### **12-Month Investment Summary (Phase 1 + Phase 2)**

```
Phase 1: ~$50K (12 weeks)
Phase 2: ~$88–118K (14 weeks, Option 2) OR $76–96K (Option 7)
Phases 1+2: ~$138–168K (26 weeks, 6 months)

Headcount Addition (12 months):
- 1 architect + 1 junior dev (Phase 2+): +$220–270K/yr (or $110–135K contractor)
- 1 product manager (Phase 3): +$120–150K/yr

Est. 12-month incremental cost: $258–418K (all phases, all hires)
Est. ROI (Year 1): $1–4.5M ARR (from customer engagements)
Payback period: 1–4 months
```

---

## NEXT STEPS

### **Immediate (Before Phase 1 Kickoff)**

1. [ ] **Leadership Approval:** Get sign-off on Phase 1 roadmap + budget ($50K)
2. [ ] **Team Confirmation:** Lock in 2 FTE consultant allocation (Weeks 1–12)
3. [ ] **Contractor Hiring:** Hire Python developer (target start: Week 1)
4. [ ] **GitHub Setup:** Create/enable `github.com/mantel/oscal-control-layer-registry` with team access
5. [ ] **Calendar Blocks:** Reserve Consultant #1 & #2 for 100% allocation (no client work)
6. [ ] **Tools Access:** Ensure team has OSCAL tools (oscal-cli, GitHub Actions, Markdown validators)

### **Week 1 Kickoff**

1. [ ] Team meeting: Phase 1 roadmap walkthrough (2h)
2. [ ] Training: OSCAL v1.2.0 format + Git workflow (4h)
3. [ ] Sprint planning: Week 1 task breakdown
4. [ ] Python dev starts: Team skills assessment + PoC setup

### **Ongoing (Weeks 2–12)**

- Weekly sync (Fridays, 1h): Progress review, blockers, upcoming sprint
- Bi-weekly customer pilot updates (if running Week 7+)
- Monthly metrics dashboard (Weeks 4, 8, 12)
- Week 6: PoC verdict (Python skills sufficient for Phase 2?)
- Week 10: APRA engagement attempt (email, meetings)
- Week 12: GA launch + Phase 2 decision

---

**Prepared by:** Hermes Agent (Red Hat synthesis pending)  
**Version:** 1.0  
**Last Updated:** 2026-12-10  
**Status:** Ready for Approval (pending Red Hat review + final synthesis)
