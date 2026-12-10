# OSCAL Components

This directory will contain OSCAL component definitions — how tools, platforms, and services implement controls.

## What is an OSCAL Component?

An OSCAL component is a **reusable description** of how a technology component (tool, platform, service) addresses security controls. Components can be combined to describe an organization's overall control implementation.

**Examples:**
- "Okta for authentication" = component implementing AC-2 (Account Management), IA-2 (Authentication)
- "AWS S3 with encryption" = component implementing SC-28 (Protection of Information at Rest)
- "Splunk for logging" = component implementing AU-6 (Audit Review and Analysis)

## Planned Components for This Registry

- **Cloud Service Provider Components:** AWS, Azure, GCP, Alibaba Cloud implementations of common controls
- **SaaS Security Components:** Okta, Datadog, CrowdStrike, Microsoft Defender, etc.
- **AU/NZ-Specific Tools:** RegScale, GovReady-Q, security tools commonly used in AU/NZ
- **Fintech Platform Components:** Stripe, Square, payment processors implementing PCI DSS controls

## Contributing Components

To propose a component:
1. Document the tool/platform/service and its version
2. List which controls it implements (and how)
3. Provide links to official documentation (security guides, whitepapers)
4. Submit a pull request to `components/`

---

**Status:** Currently a placeholder. First components expected Q2 2027.
**Last Updated:** 2026-12-10
