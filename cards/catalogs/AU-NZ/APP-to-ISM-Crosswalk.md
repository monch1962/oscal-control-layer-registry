# Australian Privacy Act (APP) ↔ ISM control crosswalk

**[shipped]** — analyst-maintained crosswalk data at `data/app_ism_crosswalk.py`, machine-verified against the vendored official ASD ISM OSCAL catalog (`oscal/ism.catalog.oscal.json`).
**Official URL:** https://www.legislation.gov.au/C2026C00227 (Privacy Act compilation — source of the APP catalogue)
**Sources:** Australian Privacy Act 1988 Schedule 1 APPs (`oscal/privacy-act.catalog.oscal.json`, 65 controls) → ISM (`oscal/ism.catalog.oscal.json`, 1192 controls, `ism-####` ids)
**Status:** Analyst-maintained, unofficial — contributes-to, never satisfies.
**AU/NZ Relevance:** 🔴 CRITICAL (Australia), 🟡 MEDIUM (New Zealand)
**Last Verified:** 2026-12-12

## What this is

A machine-verified, analyst-authored mapping of each Australian Privacy Act **APP control** to the **ISM controls that contribute to / overlap with** its practical management. The APP set is a privacy-rights framework; the ISM is the AU Government's cyber-security manual — so the overlap is partial and honest: many APP obligations (anonymity, notification, direct-marketing opt-outs, subject-access rights, correction) have **no genuine ISM counterpart** and are recorded as declared no-anchor rather than forced onto a false control.

**Coverage:** 65 APP controls mapped — **19 anchored** to real ISM controls, **46 declared no-anchor**.

## Where the anchors sit

The 19 anchored APP controls cluster where APP intent genuinely meets a security control:
- **APP 1 (open/transparent, documented governance)** → ISM security-governance/risk controls (`ism-0039/0041/0042/0047/0888`)
- **APP 1.7–1.9 (automated / AI decision-making disclosure)** → ISM AI and data-decisioning controls (`ism-2074/2112/2113/2133`)
- **APP 6 / 8 (purpose-limited use + cross-border disclosure)** → ISM data-handling / international-exposure controls (`ism-0660/0661/0663/0664`)
- **APP 11 (security of personal information)** → ISM core information-security controls (`ism-0009/0027/0408/0414`)
- **APP 13 (data-quality / integrity)** → ISM data-integrity controls (`ism-0677/0998`)

## Verification

`python scripts/verify-crosswalks.py` re-checks every referenced ISM id literally exists in the vendored ISM catalog and enforces the analyst data contract (anchored entries carry ≥1 ISM id; no-anchor entries carry none). Run in CI. Currently **all 25 cited ISM controls resolve** against ISM Release 2026.09.4.

## Notes (honesty)

Analyst-maintained, not regulator-endorsed; each link expresses that the ISM control *contributes to* the practical management APP requires — it is **not** a compliance or "satisfies" claim. Because the APP and ISM serve different purposes, ~71% of APP controls are declared no-anchor rather than shoe-horned onto unrelated security controls. For authoritative obligations read the Privacy Act compilation (packaged with the APPs catalog) and the ISM.

---

**Last Verified:** 2026-12-12