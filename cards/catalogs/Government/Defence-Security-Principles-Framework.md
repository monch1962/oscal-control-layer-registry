# Defence Security Principles Framework (DSPF)

**[indexed, planned]** — **structured OSCAL not yet vendorable.** This card tracks the Australian Department of Defence's protective security framework; no OSCAL catalogue is shipped for it yet (see Notes).

**Version:** Defence Security Principles Framework (current outline — see Notes)
**Authority:** Australian Government, Department of Defence
**Type:** catalog
**OSCAL Status:** Not yet OSCAL — see Notes.
**AU/NZ Relevance:** 🟢 HIGH (Australia — Defence & Defence industry), 🟢 HIGH (New Zealand)

## Overview

The **Defence Security Principles Framework (DSPF)** is the Department of Defence's principles-based protective security framework. It translates the Australian Government's **Protective Security Policy Framework (PSPF)** into Defence-specific security principles, expected outcomes and controls, so all parts of Defence — and Defence industry partners operating under the **Defence Industry Security Program (DISP)** — can manage security within their operational context. It covers people security, information security (incl. ICT assessment and authorisation), physical security and a progressive protective security culture.

Structurally the DSPF is a numbered set of **security principles** (each with expected outcomes, some with supporting **controls** under them), aligned to the PSPF domains. Examples from the public record include **Principle 16 – Defence Industry Security Program (Control 16.1)** and **Principle 23 supporting Control 23.1 ICT Certification and Accreditation** (all Defence ICT systems authorised before processing/storing/communicating official information).

## Source

- **Official URL:** https://www.defence.gov.au/business-industry/industry-governance/defence-security-principles-framework
- **Full DSPF access:** DISP Member Portal; DISP applicants / current industry suppliers may request access via business case to `disp.info@defence.gov.au`
- **OSCAL URL:** *none yet* — see Notes
- **Last Verified:** 2026-12-11

## AU/NZ Applicability

- **AU — Defence:** mandatory for Defence personnel and contractors; DISP members and Defence industry supply-chain participants (incl. cleared infrastructure/SaaS providers) must adhere as a condition of participation. High relevance wherever an MDL/security-cleared sector operates.
- **AU — non-Defence:** aligned to — not a substitute for — the PSPF (which remains the framework for non-Defence Commonwealth entities) and the ISM for ICT technical controls.
- **NZ:** limited direct applicability; reference value to NZDF-adjacent and Five Eyes interoperability work.

## Notes — why no OSCAL yet (honest)

1. **The DSPF is not a public, redistributable document.** The framework's full text (the principle/control corpus) is restricted — DISP members access it through the **DISP Member Portal**, and non-members must submit a business-case request for the full DSPF. Public pages carry only selected individual principles (e.g. Principle 16). There is **no public machine-readable/OSCAL form**, and the framework text is not freely or legally redistributable into a vendored catalogue.
2. **No community/structured encoding found.** Unlike the CIS benchmarks (Apache-2.0 Prowler encodings) or APRA/CIRMP/SOCI/Privacy instruments (freely publishable statutory or register text), no redistributable structured encoding of the DSPF control set was found at verification time.
3. **When it becomes buildable:** should Defence publish an accessible, redistributable machine form of the DSPF (or a sufficiently complete public rendering), this card will be upgraded to `[shipped]` with a generator + vendored OSCAL catalogue, using the same provenance-honest pattern as the other government catalogues. Until then it is tracked as a **known gap**, on a par with AU-Cyber-Strategy and Windows-workstation.

For now, treat the shipped **PSPF-adjacent** and **CIRMP / SOCI / ISM-aligned** catalogues as the practical AU government compliance reference, and engage Defence/DISP directly for the DSPF's restricted corpus.

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control counts are best-effort against the linked authoritative source — verify before relying on them.