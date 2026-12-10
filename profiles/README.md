# OSCAL Profiles

This directory will contain OSCAL profiles — tailored selections of controls from catalogs.

## What is an OSCAL Profile?

An OSCAL profile is a **tailored subset of controls** from a catalog, often organized for a specific use case, industry, or risk level.

**Examples:**
- FedRAMP baselines (Low, Moderate, High, Tailored for LI-SaaS) are profiles of NIST SP 800-53
- PCI DSS is a profile of NIST 800-53 (payment card-specific subset)
- AU Essential Eight is a profile of ISM + 800-53 (top mitigations)

## Planned Profiles for This Registry

- **Fintech Baseline (AU/NZ):** Selected controls for fintech firms complying with PCI DSS + GLBA + NYDFS + local privacy laws
- **Government Baseline (AU):** ISM-aligned profile for AU government agencies
- **Government Baseline (NZ):** NZ ISM profile for NZ government agencies
- **Defense Contractor Baseline:** SP 800-171 + Essential Eight for AU/NZ defense contractors
- **Cloud Service Provider Baseline:** FedRAMP-aligned profile for AU/NZ cloud services

## Contributing Profiles

To propose a profile:
1. Document the use case (industry, risk level, regulatory requirements)
2. List the selected controls from the parent catalog
3. Explain the tailoring rationale
4. Submit a pull request to `profiles/`

---

**Status:** Currently a placeholder. First profile expected Q1 2027.
**Last Updated:** 2026-12-10
