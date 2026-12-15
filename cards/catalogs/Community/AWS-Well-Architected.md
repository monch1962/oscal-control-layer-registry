# AWS Well-Architected Framework

**[shipped]** — vendor-mapping OSCAL catalogue at `oscal/aws-well-architected.catalog.oscal.json`, generated deterministically from AWS's own custom-lens JSON.
**Version:** AWS Well-Architected Framework (latest; lens schema 2021-11-01, commit `4278cb3b`) — OSCAL catalogue v1.0.0
**Published:** lens committed 11 Nov 2026; catalog rendered 14 Dec 2026
**Authority:** AWS (Amazon Web Services) — licence **MIT-0** (Amazon.com, Inc.; no attribution required)
**OSCAL Status:** **vendor mapping** — AWS-authoritative content rendered to OSCAL by this registry under the MIT-0 terms; NOT an AWS-published OSCAL document and not an analyst paraphrase
**AU/NZ Relevance:** 🟡 MEDIUM (architecture-quality complement to the ISM compliance spine)

## Overview

The **AWS Well-Architected Framework** is AWS's review-and-improvement framework for cloud architectures: six pillars (Operational Excellence, Security, Reliability, Performance Efficiency, Cost Optimization, Sustainability), 50 foundational questions, and 266 best-practice choices. This catalogue encodes the **Machine-readable custom-lens JSON AWS itself publishes** (the same schema the Well-Architected Tool consumes), so every question's statement, best-practice prose, improvement plans, helpful-resource URLs and risk rules survive into OSCAL — no analyst paraphrase, no scraping of the whitepaper PDF.

| Pillar | Questions | Best practices |
|---|---|---|
| Operational Excellence | 7 | 35 |
| Security | 11 | 63 |
| Reliability | 13 | 76 |
| Performance Efficiency | 5 | 31 |
| Cost Optimization | 10 | 43 |
| Sustainability | 4 | 18 |

## Source

- **Official URL:** https://aws.amazon.com/architecture/well-architected/
- **OSCAL URL:** `oscal/aws-well-architected.catalog.oscal.json` (generated from `data/well-architected/waf-lens.json`, checksum-pinned)
- **Source data:** `data/well-architected/` — `well-architected-framework/well-architected-framework.json` @ aws-samples/sample-well-architected-custom-lens (SHA `e79b1226…`, lens schema 2021-11-01, committed 2026-11-11)
- **Last Verified:** 2026-12-14

## AU/NZ Applicability

- **AU:** the WAF is the common language AWS-run AU workloads are reviewed against (IRAP assessments, ISM-aligned cloud builds, Essential Eight leverage of cloud controls). It is an *architecture-quality* layer: contributes-to the ISM spine at most, never satisfies.
- **NZ:** equally relevant for AWS workloads under NZISM-oriented cloud architectures.

## Notes (honesty)

- **Vendor mapping, not official-text:** AWS publishes the lens under MIT-0 (no attribution required); this catalogue carries the same licence. AWS retains its ownership; the catalogue does NOT imply AWS endorsement, and the provenance prop says so.
- **It is a review framework, not a compliance obligation:** you cannot "fail" the WAF the way you fail ISM. It is framed as architecture-*improvement*; the compliance map records it as contributes-to only.
- **No ISM anchors:** the WAF ships no references into the ASD ISM, so every control honestly carries `no ISM anchors` rather than a fabricated crosswalk (the registry's anti-fabrication discipline).
- **Framework lens only:** the industry lenses (Generative AI, Machine Learning, SaaS, Financial Services…) and Cloud Foundations lens are deliberately excluded — the registry catalogue is the *framework*, not the lens catalog.
- AWS updates the framework continuously with no fixed cadence; the pin is the 2026-11-11 commit and the freshness gate (`generate-waf-catalog.py --check`) fails loudly when the vendored copy drifts.

**Regenerate:** `python scripts/generate-waf-catalog.py` (deterministic; `--check` is the CI freshness gate).

---

**Last Verified:** 2026-12-14
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official.
