# CIS Kubernetes Benchmark v2.0.0 — Kubernetes Hardening Controls

**[shipped]** — reference card + vendored OSCAL catalog at `oscal/kubernetes-hardening.catalog.oscal.json`.
**Version:** CIS Kubernetes Benchmark v2.0.0 (OSCAL catalog v1.0.0)
**Published:** 12 July 2026 (CIS); rendered 11 Dec 2026
**Authority:** Center for Internet Security (CIS)
**Type:** catalog
**OSCAL Status:** Vendor/community OSCAL rendering — this catalog is a derived, unofficial rendering of the CIS benchmark (CIS has not published OSCAL; see Notes).
**AU/NZ Relevance:** 🟡 MEDIUM (Australia), 🟡 MEDIUM (New Zealand)

## Overview

A reference OSCAL catalog encoding the full **CIS Kubernetes Benchmark v2.0.0** (targets Kubernetes v1.34 / v1.35) as a machine-readable control catalogue, suitable for hardening planning, gap analysis and assessment scoping. It is generated deterministically from kube-bench's `cis-2.0` configuration (Aqua Security, Apache-2.0) vendored under `data/k8s-hardening/cis-2.0/`.

**131 controls across 5 major sections / 21 OSCAL groups:**

| Section | Title | Controls |
|---|---|---|
| 1 | Control Plane Security Configuration | 60 |
| 1.1 | Control Plane Node Configuration Files | 21 |
| 1.2 | API Server | 30 |
| 1.3 | Controller Manager | 7 |
| 1.4 | Scheduler | 2 |
| 2 | Etcd Node Configuration | 7 |
| 3 | Control Plane Configuration | 5 |
| 3.1 | Authentication and Authorization | 3 |
| 3.2 | Logging | 2 |
| 4 | Worker Node Security Configuration | 25 |
| 4.1 | Worker Node Configuration Files | 10 |
| 4.2 | Kubelet | 14 |
| 4.3 | kube-proxy | 1 |
| 5 | Kubernetes Policies | 34 |
| 5.1 | RBAC and Service Accounts | 13 |
| 5.2 | Pod Security Standards | 12 |
| 5.3 | Network Policies and CNI | 2 |
| 5.4 | Secrets Management | 2 |
| 5.5 | Extensible Admission Control | 1 |
| 5.6 | General Policies | 4 |

Each control carries its CIS statement and (where the benchmark supplies it) a **guidance** part with the remediation, plus a `scored` prop where the benchmark scores the check.

## Source

- **Official URL:** https://www.cisecurity.org/benchmark/kubernetes
- **OSCAL URL:** `oscal/kubernetes-hardening.catalog.oscal.json` (vendored, generated)
- **Source data:** `data/k8s-hardening/cis-2.0/` — kube-bench `cis-2.0` config (https://github.com/aquasecurity/kube-bench/tree/main/cfg/cis-2.0)
- **Last Verified:** 2026-12-11

## AU/NZ Applicability

### Australia
- **Regulatory:** not an AU regulation; aligns with ISM hardening guidance for containerised workloads
- **Industry Relevance:** organisations running Kubernetes (including AU government cloud providers, energy-sector OT/IT estates)
- **Compliance Context:** a common hardening baseline paired with the ISM; useful input to CIRMP/AESCSF control mapping for container platforms

### New Zealand
- **Regulatory:** reference
- **Industry Relevance:** NZ organisations operating managed or self-hosted Kubernetes
- **Compliance Context:** Optional hardening baseline per NZISM container guidance.

## Cross-References

- CIS Kubernetes Benchmark v2.0.0, NIST SP 800-53 (AC/CM/SC/IA families), ISM container guidance, E4EIT (identity, privileged environments)

## Notes

**Licence / provenance honesty (important):** CIS retains copyright over the benchmark control text. This catalog is an **unofficial, analyst-maintained rendering** for hardening planning and assessment scoping — CIS has not reviewed it and it does not certify compliance. The control text mirrors the benchmark; the audit/remediation labelling follows kube-bench (Apache-2.0). Verify each remediation against the current benchmark edition before acting. The catalog's metadata `provenance` prop states the same use-gate, so it survives into any consumer.

Regenerate with `python scripts/generate-k8s-hardening-catalog.py` (deterministic; `--check` is a CI freshness gate). The available CIS benchmark PDFs require a CIS account (access.cis.org); the vendored YAML is the machine-readable encoding used here.

---

**Last Verified:** 2026-12-11
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official. Version and control-count figures here are best-effort from the linked official source — verify them against the publication before relying on them.