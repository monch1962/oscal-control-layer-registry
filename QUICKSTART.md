# Quick Start Guide — OSCAL Control Layer Registry

## For AU/NZ Compliance Implementers

### I need to implement compliance for my Australian Government Agency

1. **Start with Australian ISM:**
   - Read: `cards/catalogs/AU-NZ/Australian-ISM.md`
   - Required: All ISM controls (mandatory)
   - Priority: ASD Essential Eight (top 8 mitigations)

2. **Map to NIST for detailed guidance:**
   - Read: `cards/catalogs/NIST/SP-800-53-rev5.2.0.md`
   - Use: Check `metadata/au-nz-compliance-map.json` for direct ISM ↔ NIST 800-53 mapping

3. **Tools:**
   - GovReady-Q (supports AU ISM + NIST 800-53)
   - RegScale (AU ISM module)
   - ServiceNow Governance Risk Compliance (GRC module)

---

### I need to implement compliance for my Australian fintech firm

1. **Start with PCI DSS (if handling card payments):**
   - Read: `cards/catalogs/Fintech/PCI-DSS-v4.0.1.md`
   - Required: All 12 PCI DSS requirements

2. **Add GLBA Safeguards (if US customers):**
   - Read: `cards/catalogs/Fintech/GLBA-Safeguards-Rule.md`
   - Required: If processing US financial data
   - Cross-ref: GLBA ≈ Australian Privacy Act in many aspects

3. **Add NYDFS (if New York customers):**
   - Use: `metadata/au-nz-compliance-map.json` → "NYDFS 23 NYCRR 500"
   - Maps to: NIST CSF 2.0 (most AU/NZ fintech use this reference)

4. **Add local requirements:**
   - Australian Privacy Act (personal data)
   - Australian ISM (if Australian Government customers)

5. **Recommended overall framework:**
   - NIST CSF 2.0 (master framework)
   - PCI DSS (payment-specific)
   - GLBA (US regulatory)
   - Australian Privacy Act (AU law)
   - ISM (optional, for AU gov contracts)

6. **Tools:**
   - Vanta (automated compliance platform; supports PCI, SOC 2, ISO 27001)
   - Drata (compliance automation)
   - RegScale (AU ISM + compliance mapping)

---

### I need to implement compliance for my New Zealand Government Agency

1. **Start with New Zealand ISM:**
   - Read: `cards/catalogs/AU-NZ/NZ-ISM.md` (placeholder; see ism.govt.nz for official)
   - Required: NZ ISM controls
   - Equivalent: Largely aligns with NIST 800-53

2. **If serving AU customers or parent:**
   - Cross-ref: Australian ISM (see `cards/catalogs/AU-NZ/Australian-ISM.md`)

3. **Tools:**
   - GovReady-Q
   - ServiceNow GRC

---

### I need to compare frameworks (e.g., ISO 27001 vs NIST vs PCI DSS)

1. **Use the compliance mapping:**
   - File: `metadata/au-nz-compliance-map.json`
   - Look up your regulatory requirement
   - See which catalogs map to it and coverage percentage

2. **Example:** "I need PCI DSS compliance + ISO 27001 certification"
   - Check: `au-nz-compliance-map.json` → "ISO/IEC 27001:2022"
   - Mapping shows: PCI DSS (100%) + ISO 27001 (90%) + NIST CSF 2.0 (85%)
   - Result: Implement ISO 27001 as base, then add PCI DSS payment-specific controls

---

## For Compliance Tool Builders

### I want to add AU/NZ catalogs to my compliance platform

1. **Get the reference cards and index:**
   - Cards (with official source URLs + honest OSCAL status): `cards/`
   - Machine-readable index (marks shipped vs planned): `metadata/catalog-index.json`

2. **Download official OSCAL catalogs from the authority (the registry is links/framing, not a mirror):**
   ```bash
   # NIST catalogs (official OSCAL)
   git clone https://github.com/usnistgov/oscal-content
   cd oscal-content/nist.gov/SP800-53/rev5/json
   # Use NIST_SP-800-53_rev5_catalog.json

   # FedRAMP baselines
   git clone https://github.com/GSA/fedramp-automation
   cd fedramp-automation/dist/content/rev5/baselines
   ```

3. **For AU ISM:**
   - Use this registry's vendored **official ASD ISM OSCAL catalog**: `oscal/ism.catalog.oscal.json` (CC-BY-4.0, ISM Release 2026.09.4, 1192 controls, `ism-####` ids)
   - Crosswalk to the Privacy Act APPs and PSPF: `data/app_ism_crosswalk.py`, `data/pspf_ism_crosswalk.py` (analyst-maintained, machine-verified against the vendored ISM, labelled contributes-to / not satisfies)
   - Refer to the reference card `cards/catalogs/AU-NZ/Australian-ISM.md` for official links

4. **Validate internal consistency (offline):**
   - `python scripts/validate-catalogs.py`
   - Checks index ↔ files ↔ source links agree; exit non-zero on breach

---

## For Auditors & Assessors

### I'm assessing an AU organization against multiple frameworks

1. **Check the compliance mapping:**
   - File: `metadata/au-nz-compliance-map.json`
   - Find the organization's regulatory requirements
   - See which cards/frameworks apply

2. **Map audit findings to multiple frameworks simultaneously:**
   - Example: "Network segmentation" audit finding
   - Check: Does it apply to ISM? NIST 800-53? PCI DSS? ISO 27001?
   - File: `cards/catalogs/NIST/SP-800-53-rev5.2.0.md` (SC family controls)
   - Use cross-references to cite same finding against multiple frameworks

3. **Recommended approach:**
   - Audit against NIST 800-53 (most comprehensive)
   - Map findings to other frameworks (ISM, PCI DSS, ISO 27001) as needed
   - Provide organization with unified finding matrix

---

## Directory Structure

The status of each entry (shipped vs planned) is the source of truth; see
`README.md` for the full labelled tree.

```
oscal-control-layer-registry/
├── cards/
│   ├── catalogs/              ← reference cards for OSCAL *catalogues*, by sector
│   │   ├── NIST/              ← NIST official catalogues [shipped]
│   │   ├── AU-NZ/             ← Australian & NZ frameworks [shipped]
│   │   ├── Fintech/           ← PCI DSS, GLBA, ISO [shipped]
│   │   ├── Government/        ← FedRAMP, CIRMP, SOCI, AESCSF [shipped]; AU-Cyber-Strategy [planned]
│   │   └── Community/         ← CIS Controls, CIS Kubernetes, Grundschutz++ [shipped]
│   └── profiles/              ← reference cards for OSCAL *profiles* (Energy-Supplier-Profiles [shipped])
├── metadata/
│   ├── catalog-index.json     ← Machine-readable index (shipped cards only)
│   ├── au-nz-compliance-map.json  ← Regulatory → catalog mapping [illustrative]
│   └── sources.json           ← Source URLs (for validation)
├── profiles/                  ← shipped: energy-supplier profiles + E4EIT domain profiles (+ resolved/)
├── oscal/                     ← shipped: vendored/generated catalogs (e4eit, ism, cirmp, soci, aescsf,
│                              ←   privacy-act, pspf, cps-234, cps-230, iso-27017, iso-27701,
│                              ←   k8s/linux/windows/cloud/gcp/azure/m365-hardening)
├── data/                      ← vendored source data for generated catalogs (k8s-hardening/, linux-hardening/,
│                              ←   cloud-hardening/ incl. GCP+Azure+M365 Prowler, windows-server-hardening/,
│                              ←   apra-hardening/, privacy-act/, pspf/, ism-oscal/, iso/, crosswalks)
├── components/                ← Future: tool implementations
├── assessments/               ← Future: assessment plans/results
├── scripts/                   ← validate-catalogs.py + generate-index.py (offline); + generators
└── README.md                  ← Full documentation
```

> **Reading the index honestly:** `catalog-index.json` contains only
> `[shipped]` cards — everything it lists is readable today. Intended-but-not-
> yet-curated catalogs appear as `[indexed, planned]` in the README, never in
> the index, so a tool cannot mistake intent for content.

---

## Key Files to Read First

| Use Case | Read This First |
|----------|---|
| AU Government compliance | `cards/catalogs/AU-NZ/Australian-ISM.md` |
| AU Fintech compliance | `metadata/au-nz-compliance-map.json` (lookup "PCI DSS") |
| NZ Government compliance | `cards/catalogs/AU-NZ/NZ-ISM.md` |
| Multi-framework mapping | `metadata/au-nz-compliance-map.json` |
| Tool integration | `metadata/catalog-index.json` |
| Catalog accuracy check | `metadata/sources.json` |

---

## Common Questions

**Q: Where is the official ISM OSCAL catalog?**
A: ASD/ACSC publishes the ISM in OSCAL (CC-BY-4.0). This registry vendors it at `oscal/ism.catalog.oscal.json` (ISM Release 2026.09.4, OSCAL v1.1.2, 1192 controls, `ism-####` ids); the canonical source is https://github.com/AustralianCyberSecurityCentre/ism-oscal. Proprietary vendor mappings (GovReady-Q, RegScale) are maintained by those vendors, not by ASD.

**Q: Can I use NIST 800-53 alone for Australian compliance?**
A: NIST 800-53 is excellent for detailed guidance, but Australian Government agencies must use **ISM** (which is mandatory). Use NIST 800-53 as a supplement for detailed control implementation.

**Q: How do I integrate this registry into my compliance tool?**
A: Use `metadata/catalog-index.json` for programmatic access to all catalogs and sources. Download OSCAL XML/JSON from official GitHub repos (links provided).

**Q: Is this registry maintained?**
A: The reference cards are on a quarterly review cadence; the `[shipped]` status in the index reflects what actually exists today, and `scripts/validate-catalogs.py` keeps the files, index and source links consistent on every run. AU/NZ mappings are reviewed whenever regulations change.

**Q: Can I contribute new catalogs?**
A: Yes — new *reference cards* (not fabricated OSCAL catalogs). See `CONTRIBUTING.md` for submission guidelines. Cards follow the honesty rules: state the real OSCAL status of the source, cite the official URL, and never invent a control list for a framework that has no OSCAL publication.

---

**Last Updated:** 2026-12-12
**Repository:** https://github.com/monch1962/oscal-control-layer-registry
**License:** CC0 (public domain)
