# OWASP WSTG v5.0 ↔ ISM control crosswalk

**[shipped]** — analyst-maintained crosswalk data at `data/wstg_ism_crosswalk.py`, machine-verified against the vendored official ASD ISM OSCAL catalog (`oscal/ism.catalog.oscal.json`).
**Official URL:** https://wstg.owasp.org (OWASP Web Security Testing Guide v5.0)
**Sources:** WSTG v5.0 (`oscal/wstg.catalog.oscal.json`, 134 web-app security test procedures) → ISM (`oscal/ism.catalog.oscal.json`, 1192 controls, `ism-####` ids)
**Status:** Analyst-maintained, unofficial — contributes-to, never satisfies.
**AU/NZ Relevance:** 🟢 HIGH (Australia), 🟢 HIGH (New Zealand)
**Last Verified:** 2026-12-12

## What this is

A machine-verified, analyst-authored mapping of each OWASP WSTG v5.0 web-application security **test procedure** to the **ISM controls that its passing evidences / contributes to**. WSTG is a testing layer, not a compliance set — a passing test contributes to the *implementation evidence* of the mapped ISM controls; it never satisfies them on its own.

**Coverage:** 134 WSTG tests mapped — **116 anchored** to real ISM controls, **18 declared no-anchor**.

## Where the anchors sit

Anchored WSTG→ISM links run through: web application development & deployment controls (`ism-1239/1240/1241/1849/1850/1851/2063-2067`), software security testing (`ism-0402/2028`), penetration testing requirements (`ism-2118/2119`), session locking (`ism-0428`), TLS / crypto-in-transit (`ism-1139/1369/1372/1373/1453`), API authentication & authorisation (`ism-1817/1818/2013/2014`), OAuth / federation (`ism-2137-2140`), and input validation / injection families (SQL/OS/XSS/XXE-relevant ISM controls).

## What is deliberately NOT anchored (18 no-anchor tests)

Pure browser/protocol techniques with no genuine ISM counterpart: HTTP request smuggling, web cache poisoning, CORS misconfiguration, DOM clobbering, service workers, ReDoS, and business-logic timing/limits/workflow tests. Each entry's `basis` explains why no ISM control honestly maps (ISM is a high-level control manual, not a test-methodology catalogue).

## Verification

`python scripts/verify-crosswalks.py` re-checks every referenced ISM id against the vendored ISM catalog and enforces the analyst data contract. Currently **all 102 cited ISM controls resolve** against ISM Release 2026.09.4. Run in CI.

## Notes (honesty)

Analyst-maintained, not regulator-endorsed; each link expresses that the ISM control is *contributed to* by the WSTG test — it is **not** a compliance or "satisfies" claim. The WSTG catalogue itself is an unofficial analyst rendering of OWASP's CC BY-SA 4.0 checklist; for authoritative obligations read the pinned OWASP WSTG and the ISM.

---

**Last Verified:** 2026-12-12
