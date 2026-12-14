# MITRE CAPEC — Common Attack Pattern Enumeration and Classification

**[indexed, planned]** — reference card for the network/infrastructure pen-testing layer; **no OSCAL catalogue shipped** (attack-pattern dictionary, not a control set).
**Version:** CAPEC 3.9+ (current; 559 attack patterns in the Mechanisms of Attack view)
**Authority:** The MITRE Corporation
**Licence:** Free for use; MITRE copyright, terms-of-use governed (no share-alike obligation; not CC-licensed)
**OSCAL Status:** not yet OSCAL (dictionary of attack patterns — no numbered controls to render)
**AU/NZ Relevance:** 🟡 MEDIUM (Australia), 🟡 MEDIUM (New Zealand)

## Overview

CAPEC is a dictionary of **attack patterns** — the common attributes and approaches adversaries use to exploit weaknesses in cyber-enabled capabilities — organised under views such as *Mechanisms of Attack* (CAPEC-1000), with patterns like Network Topology Mapping (CAPEC-309), SQL Injection (CAPEC-66), XSS (CAPEC-63). MITRE explicitly lists **penetration testing** as a CAPEC use case. It is the closest single-source, freely-licensed structured artefact for *non-web* pen testing, alongside the ATT&CK technique taxonomy (defense/emulation focus) and CWE weakness enumeration (which feeds both).

## Why this is a card, not a catalogue

The registry's honesty rules require a catalogue to encode *controls that can be verified against*. CAPEC patterns are a **threat/attack dictionary** — they don't form a verification control set the way MASVS controls or WSTG tests do. Rendering CAPEC as OSCAL controls would require heavy analyst interpretation (pattern → "control") that MITRE does not authorise or endorse, so it stays a reference card. PTES, OSSTMM (licence-blocked) and NIST SP 800-115 are the other non-web pen-testing cards.

## Source

- **Official URL:** https://capec.mitre.org
- **Machine sources:** CSV/XML views downloadable from https://capec.mitre.org/data (e.g. `data/csv/1000.csv.zip` for the Mechanisms of Attack view)

## AU/NZ Applicability

- **AU:** network/infrastructure pen-test engagements commonly enumerate attack patterns; ISM penetration-testing controls (`ism-2118/2119`) *require* testing but do not prescribe the technique library — CAPEC fills that "what to test against" gap as a reference.
- **NZ:** same role under NZISM testing expectations.

---

**Last Verified:** 2026-12-12
**OSCAL Status** states whether the authority ships an OSCAL publication for this framework; if it does not, that is stated plainly and no OSCAL form is fabricated-to-claim-official.
