# PHASE 1.1 DECISION: SOC 2 & SERVICE ORGANIZATION CONTROLS

**Decision Date:** 2026-12-10  
**Approval:** ✅ **OPTION B** — Defer SOC 2 to v1.1.0 (Weeks 13–16, post-Phase 1 GA)  
**New Document:** `PHASE-1.1-ROADMAP.md` (committed to repo)

---

## WHAT THIS MEANS

### **Phase 1 Remains UNCHANGED**
- **Timeline:** Weeks 1–12 (fintech MVP only, v1.0.0 GA)
- **Scope:** 175 fintech controls (AML, KYC, fraud, wire transfers, privacy, access control, logging, incident response)
- **Release:** v1.0.0 GA at Week 12 (on schedule)

### **Phase 1.1 is NEW**
- **Timeline:** Weeks 13–16 (4 weeks post-GA launch, parallel to Phase 2 planning)
- **Scope:** Add ~50 SOC 2 controls (AICPA Trust Services Criteria) + ~25–30 CIRMP controls (clarified: SOCI Act program) + ~20–25 AESCSF controls
- **Release:** v1.1.0 release (non-breaking addition; SOC 2 under Fintech, CIRMP/AESCSF/SOCI under Government)
- **Cost:** $500–1K (mostly labor already budgeted)
- **Team:** 1 FTE Consultant #1 + 0.5 FTE Consultant #2

### **Phase 2 Timing UNCHANGED**
- **Start:** Week 17 (not delayed by Phase 1.1)
- **Options:** Component Library (Option 2) OR Workflow Integration (Option 7), depending on Week 6 PoC verdict
- **Parallel Work:** Phase 1.1 (Weeks 13–16) + Phase 2 planning (Weeks 13–16) → Phase 2 engineering starts Week 17

---

## PHASE 1.1 ROADMAP AT A GLANCE

| Week | Owner | Deliverable | Gate |
|------|-------|---|---|
| **Week 13** | Consultant #1 | Download AICPA SOC 2 criteria; map to NIST 800-53; research CIRMP | Mapping rationale approved |
| **Week 14** | Consultant #1 + #2 | 50 SOC 2 control YAML definitions; implementation guidance per framework; evidence templates | Governance review scheduled |
| **Week 15** | Governance Board | Bi-weekly control approval (3–4 sessions); 100% approval gate | All controls approved |
| **Week 15** | Consultant #1 | Merge SOC 2 controls into v1.1 branch; catalog integration; OSCAL validation | v1.1.0-rc.1 builds |
| **Week 16** | Consultant #2 | Internal beta testing (2–3 service org customers); refinement | 4.0+/5 feedback |
| **Week 16** | Both | v1.1.0 GA release; public announcement; documentation | Release tagged |

---

## WHY OPTION B (NOT OPTION A OR C)?

| Option | Timeline | Risk | Tradeoff |
|--------|----------|------|----------|
| **A: Add to Phase 1** | Weeks 1–16 (expand to 16 wks) | Longer time-to-market; scope creep | Broader scope but slower |
| **B: Defer to v1.1 (CHOSEN)** | Phase 1 (Weeks 1–12) + Phase 1.1 (Weeks 13–16) | Phased execution requires 2 releases | Fast Phase 1 MVP + iterative expansion |
| **C: Defer to Phase 2+** | Phase 1 (Weeks 1–12) + much later | Pushes SOC 2 far into future; customer requests delayed | Simplest execution, largest delay |

**Option B wins because:**
1. Phase 1 ships on time (Week 12 GA, v1.0.0 fintech-only)
2. Phase 1.1 ships quickly after (Week 16 GA, v1.1.0 with SOC 2)
3. Phase 2 NOT delayed (Weeks 17+ for Component Library or Workflow Integration)
4. Early fintech customers validate Phase 1 → informs Phase 1.1 design
5. Total calendar time (Weeks 1–16) is reasonable for 2 releases

---

## CRITICAL DEPENDENCY: CIRMP CLARIFICATION

**CLARIFIED:** ✅ CIRMP = Critical Infrastructure Risk Management Program (Australia's SOCI Act)

**What is CIRMP?**
- Australia's Security of Critical Infrastructure (SOCI) Act mandates that "responsible entities" managing critical infrastructure assets must adopt, maintain, and comply with a written risk management program
- Applies to critical infrastructure protection, risk assessment, incident response, and resilience
- Scope is set by the SOCI Act across all covered critical-infrastructure sectors (energy, communications, transport, health, financial markets, etc.) — it is not sector- or fintech-specific; any organisation meeting the "responsible entity" definition falls under it regardless of industry

**Applicability:**
- Cross-sector: applies to responsible entities across all covered critical-infrastructure sectors, not any single industry
- Complementary to the ISM and sector baseline frameworks
- Risk management component (RA, CP, IR, CM families in NIST 800-53)

**Phase 1.1 Scope:**
- ~50 SOC 2 controls (AICPA Trust Services Criteria, service organization controls)
- ~25–30 CIRMP controls (Australia's Critical Infrastructure Risk Management Program, SOCI Act)
- ~20–25 AESCSF controls (Australian Energy Sector Cyber Security Framework, energy operational resilience)
- **Total Phase 1.1 Controls:** ~95–105 (mapped to NIST 800-53 families)

**Official Sources:**
- Australian Cyber Security Centre (ACSC): https://www.cyber.gov.au/
- SOCI Act documentation + CIRMP framework guidance
- Map to NIST 800-53 families (CA, RA, IR, CP, CM)

---

## REPO STRUCTURE (UPDATED)

```
oscal-control-layer-registry/
├── PHASE-1-ROADMAP.md (Weeks 1–12, fintech MVP, v1.0.0)
├── PHASE-1.1-ROADMAP.md (Weeks 13–16, SOC 2 + CIRMP, v1.1.0) ← NEW
├── PHASE-1-GO-LIVE-KICKOFF.md (operational plan, Week 1)
├── PHASE-2-ROADMAP.md (Weeks 17+, components or workflow) ← TBD
├── ...
└── catalogs/
    ├── Fintech/fintech-controls-v1.0/        (Phase 1)
    ├── Fintech/fintech-controls-v1.1/        (Phase 1.1: SOC 2 service-org overlay)
    └── Government/                            (CIRMP, SOCI Act, AESCSF — NOT fintech)
```

---

## TIMELINE VISUALIZATION

```
Phase 1 (Fintech MVP)        Phase 1.1 (SOC 2)         Phase 2 (Components/Workflow)
Weeks 1–12 ✅               Weeks 13–16 ✅            Weeks 17–30+ ⏳
v1.0.0 GA                   v1.1.0 GA                v2.0.0 OR Phase 2 artifact

|---12 weeks---|---4 weeks---|---14 weeks---|
Fintech         SOC 2 +      Components or
(Phase 1)       CIRMP        Workflow
                (Phase 1.1)  (Phase 2)
```

---

## SUCCESS CRITERIA (PHASE 1.1 COMPLETION)

Hit **ALL 5** to declare Phase 1.1 SUCCESS:

1. ✅ **50 SOC 2 controls curated** (AICPA Trust Services Criteria mapped to NIST 800-53)
2. ✅ **Evidence templates validated** (logs, policies, audit reports designed + tested)
3. ✅ **Governance board approval** (100% of controls approved by Week 15)
4. ✅ **OSCAL schema validation** (v1.1.0-rc.1 builds without errors)
5. ✅ **v1.1.0 public release** (tagged on GitHub; public announcement Week 16)

**If Phase 1.1 SUCCESS:** Catalog now covers fintech + service organization controls, plus AU critical-infrastructure & energy frameworks (CIRMP, SOCI, AESCSF)  
**If Phase 1.1 PARTIAL:** Identify gaps; resolve in v1.1.1 patch or v1.2.0 minor release  
**If Phase 1.1 FAILURE:** Conduct retrospective; defer CIRMP to later release if applicable

---

## NEXT STEPS

**Before Phase 1 Kickoff (This Week):**
1. [ ] Confirm Phase 1 approval (you just did ✅)
2. [ ] Add Phase 1.1 roadmap to execution planning (you just did ✅)
3. ✅ **CIRMP clarified** (Definition: Critical Infrastructure Risk Management Program under Australia's SOCI Act — see "CRITICAL DEPENDENCY" above); no further clarification outstanding before Week 13

**After Phase 1 GA (Week 13):**
1. [ ] Consultant #1 kicks off Phase 1.1 work (source analysis, mapping)
2. [ ] Phase 2 planning begins (parallel, based on Week 6 PoC verdict)
3. [ ] Phase 1.1 progresses Weeks 13–16; Phase 2 engineering starts Week 17

---

**Prepared by:** Hermes Agent  
**Decision Date:** 2026-12-10  
**Status:** ✅ **APPROVED** — Option B (defer SOC 2 to v1.1.0 release)  
**Next Meeting:** Phase 1 Week 1 Kickoff (TBD date/time)  
**Question for David:** RESOLVED ✅ — CIRMP was clarified and confirmed for Phase 1.1 scope (see "CRITICAL DEPENDENCY" above).
