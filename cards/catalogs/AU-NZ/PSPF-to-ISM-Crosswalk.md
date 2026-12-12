# PSPF Release 2026 ↔ ISM control crosswalk

**[shipped]** — analyst-maintained crosswalk data at `data/pspf_ism_crosswalk.py`, machine-verified against the vendored official ASD ISM OSCAL catalog (`oscal/ism.catalog.oscal.json`).
**Official URL:** https://www.protectivesecurity.gov.au/pspf-annual-release (PSPF Release 2026 — source of the PSPF catalogue)
**Sources:** Protective Security Policy Framework Release 2026 (`oscal/pspf.catalog.oscal.json`, 220 in-force requirements) → ISM (`oscal/ism.catalog.oscal.json`, 1192 controls, `ism-####` ids)
**Status:** Analyst-maintained, unofficial — contributes-to, never satisfies.
**AU/NZ Relevance:** 🔴 CRITICAL (Australia), 🟡 MEDIUM (New Zealand)
**Last Verified:** 2026-12-12

## What this is

A machine-verified, analyst-authored mapping of each PSPF Release 2026 requirement to the **ISM controls that contribute to / overlap with** its intent, across all six PSPF domains (Governance, Risk, Information, Technology, Personnel, Physical). The PSPF covers protective security broadly (incl. personnel vetting and physical facilities); the ISM is the cyber/ICT security manual — so overlap is strong in Technology/Information/Risk and sparse where PSPF duties are AGSVA/personnel-vetting or physical-construction specific.

**Coverage:** 220 PSPF requirements mapped — **158 anchored** to real ISM controls, **62 declared no-anchor**.

## Domain breakdown

| PSPF domain | anchored | no-anchor |
|---|---|---|
| Governance | 34 | 2 |
| Risk | 22 | 1 |
| Information | 24 | 2 |
| Technology | 37 | 2 |
| Personnel | 28 | 46 |
| Physical | 13 | 9 |

The Personnel no-anchor cluster is dominated by AGSVA-internal vetting / adjudication / revalidation / waiver procedures and the Physical cluster by security-zone certification / construction / guard arrangements — genuinely outside ISM scope.

## Where the anchors sit

Anchored PSPF→ISM links run through: gap-free access & MFA (Essential Eight mitigations, e.g. `ism-1680`), system authorisation & the authorising-officer regime (`ism-1546/1570/1572`), IRAP / cloud-service assessment (`ism-1037/1529/1638`), AUSTEO/AGAO foreign-national restrictions (ISM foreign-access controls), cryptographic / post-quantum readiness (`ism-1917/1990/2073`), technology disposals, and personnel separation (suspension of access).

## Verification

`python scripts/verify-crosswalks.py` re-checks every referenced ISM id against the vendored ISM catalog and enforces the analyst data contract. Currently **all 151 cited ISM controls resolve** against ISM Release 2026.09.4. Run in CI.

## Notes (honesty)

Analyst-maintained, not regulator-endorsed; each link expresses that the ISM control *contributes to* PSPF intent — it is **not** a compliance or "satisfies" claim. The ~28% no-anchor rate reflects that PSPF and ISM serve overlapping-but-distinct purposes (protective security vs cyber/ICT security). The PSPF catalogue is itself an analyst paraphrase (Crown-copyright policy); for authoritative obligations read the pinned PSPF Release 2026 and the ISM.

---

**Last Verified:** 2026-12-12