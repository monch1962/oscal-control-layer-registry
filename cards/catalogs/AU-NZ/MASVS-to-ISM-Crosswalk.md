# OWASP MASVS v2.1.0 ↔ ISM control crosswalk

**[shipped]** — analyst-maintained crosswalk data at `data/masvs_ism_crosswalk.py`, machine-verified against the vendored official ASD ISM OSCAL catalog (`oscal/ism.catalog.oscal.json`).
**Official URL:** https://mas.owasp.org/MASVS (OWASP Mobile Application Security Verification Standard v2.1.0)
**Sources:** MASVS v2.1.0 (`oscal/masvs.catalog.oscal.json`, 24 mobile-app verification controls) → ISM (`oscal/ism.catalog.oscal.json`, 1192 controls, `ism-####` ids)
**Status:** Analyst-maintained, unofficial — contributes-to, never satisfies.
**AU/NZ Relevance:** 🟢 HIGH (Australia), 🟢 HIGH (New Zealand)
**Last Verified:** 2026-12-12

## What this is

A machine-verified, analyst-authored mapping of each OWASP MASVS v2.1.0 **mobile-app verification control** to the **ISM controls that its verification evidences / contributes to**. MASVS is a verification layer, not a compliance set — a verified control contributes to the *implementation evidence* of the mapped ISM controls; it never satisfies them on its own.

**Coverage:** 24 MASVS controls mapped — **20 anchored** to real ISM controls, **4 declared no-anchor**.

## Where the anchors sit

Anchored MASVS→ISM links run through: mobile device & app security (`ism-0249/0694/1195/1866/1867/1868`), storage / data-at-rest (`ism-2008/1297/1400/1482`), cryptography (`ism-0687` + crypto family), authentication (`ism-0863/0864/0866`), network / TLS (`ism-0874/1533`), platform interaction / WebView / IPC (`ism-1082/1083/1085`), and resilience / reverse-engineering & tamper protection (`ism-2095/2096/2097/2098`).

## What is deliberately NOT anchored (4 no-anchor controls)

Pure privacy-transparency / consent-display controls (MASVS-PRIVACY group) with no genuine ISM cyber counterpart — the Privacy Act APPs crosswalk (`data/app_ism_crosswalk.py`) is the better anchor for those. Each entry's `basis` explains why.

## Verification

`python scripts/verify-crosswalks.py` re-checks every referenced ISM id against the vendored ISM catalog and enforces the analyst data contract. Currently **all 43 cited ISM controls resolve** against ISM Release 2026.09.4. Run in CI.

## Notes (honesty)

Analyst-maintained, not regulator-endorsed; each link expresses that the ISM control is *contributed to* by the MASVS control — it is **not** a compliance or "satisfies" claim. The MASVS catalogue is an unofficial analyst rendering of OWASP's CC BY-SA 4.0 standard; for authoritative obligations read the pinned OWASP MASVS and the ISM.

---

**Last Verified:** 2026-12-12
