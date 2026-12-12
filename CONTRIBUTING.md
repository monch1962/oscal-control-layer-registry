# Contributing to oscal-control-layer-registry

This repository is a curated, vendor-neutral registry of NIST OSCAL catalogs and frameworks relevant to Australia and New Zealand compliance contexts. We welcome contributions that:

- Add new catalogs or frameworks
- Improve AU/NZ applicability mappings
- Update catalog versions and source links
- Propose new OSCAL artifact types (profiles, components, assessments, SSPs)
- Fix errors or clarify documentation

## Contribution Guidelines

### Adding a New Catalog

1. **Create a markdown file (the reference card)** under the correct
   `cards/<artifact>/` directory, with the sector nested inside:
   - `cards/catalogs/NIST/` for official NIST catalogs
   - `cards/catalogs/AU-NZ/` for Australian/NZ frameworks
   - `cards/catalogs/Fintech/` for fintech-specific frameworks
   - `cards/catalogs/Government/` for government/regulatory frameworks
   - `cards/catalogs/Community/` for community or international standards
   - `cards/profiles/` for OSCAL profile cards (add a sector subdir if the set
     groups that way, e.g. `cards/profiles/Government/`); future artifact types
     (components, control-mappings, …) get their own top-level card dir.
   - `cards/` is the home for **every** reference card, whatever artifact it
     describes (catalogue, profile, component, …), split by artifact type first,
     then sector. OSCAL *content* lives in its own typed dir (`oscal/`,
     `profiles/`); the describing card lives here. Give the card a `**Type:**`
     field (`catalog`, `profile`, …) so the index distinguishes it (default
     `catalog`).

2. **Follow the template:**
   ```markdown
   # [Catalog Name]

   **Type:** [catalog | profile | component]
   **Version:** [version]
   **Published:** [YYYY-MM-DD]
   **Authority:** [official source]
   **OSCAL Status:** [official OSCAL | control-index rendering | official-text / analyst rendering | vendor mappings | not yet OSCAL]
   **AU/NZ Relevance:** [High | Medium | Low]

   ## Overview
   [2-3 sentence description]

   ## Source
   - **Official URL:** [link]
   - **OSCAL XML/JSON:** [GitHub or repo link]
   - **Last Verified:** [YYYY-MM-DD]

   ## Coverage
   [Control families, counts, domains]

   ## AU/NZ Applicability

   ### Australia
   - **Regulatory:** [which AU laws/standards?]
   - **Industry Relevance:** [which sectors?]
   - **Compliance Context:** [how do AU orgs use this?]

   ### New Zealand
   - **Regulatory:** [which NZ laws/standards?]
   - **Industry Relevance:** [which sectors?]
   - **Compliance Context:** [how do NZ orgs use this?]

   ## Cross-References
   [Links to related catalogs]

   ## Notes
   [Implementation guidance, caveats, special considerations]
   ```

3. **Update metadata:**
   - Add an entry to `metadata/catalog-index.json` with catalog ID, version, source, AU/NZ relevance, and `status` — `shipped` (a card file exists today) or `planned` (intent only; no file). Do not mark an entry `shipped` unless the markdown card is actually in the tree.
   - If the catalog maps to regulatory requirements, add an entry to `metadata/au-nz-compliance-map.json`, marking any coverage percentage as `[illustrative]` (a planning estimate, never a regulator-verified figure).

4. **Filename convention for OSCAL content (standards, going forward):**
   - A NIST-valid OSCAL document ends in `.oscal.json` with the artifact type as
     the segment immediately before it: `.catalog.oscal.json`, `.profile.oscal.json`,
     `.resolved-catalog.oscal.json`. A bare `*.json` is not OSCAL. Name any new
     vendored OSCAL content this way so the CI schema gates pick it up.

5. **Keep it honest (mandatory):**
   - A reference card describes the framework/artifact and links to official sources. It never asserts an OSCAL publication exists for a framework whose authority has not published one.
   - State the real `OSCAL Status` for the source — `official OSCAL` (authority ships OSCAL), `control-index rendering` (unofficial, control ids/titles only of a sold standard — e.g. the ISO index catalogs), `official-text / analyst rendering` (unofficial OSCAL carrying verbatim statutory text or an analyst paraphrase — e.g. Privacy Act APPs, PSPF), `vendor mapping` (no official OSCAL) or `not yet OSCAL`. Do not fabricate a control list or an OSCAL form for a framework that lacks one.
   - Cite the official URL; do not hand-write a control inventory from memory.
   - After adding the card, run `python scripts/generate-index.py`, `python scripts/validate-catalogs.py`, and (if you vendored OSCAL content) `python scripts/validate-oscal.py` and `python scripts/validate-profiles.py` so the files, index and source links stay consistent.

6. **Submit a pull request** with:
   - Description of the catalog (what is it, why it matters)
   - Links to official sources (verified, not dead links)
   - AU/NZ applicability assessment
   - Any known limitations or caveats

### Adding a Generated / Vendored Control Catalogue (e.g. CIS Kubernetes Benchmark)

Some catalogs have no official OSCAL but exist as a well-defined benchmark with
a machine-readable encoding. For these, the registry **re-derives** rather than
hand-writes, so the catalog and its provenance are reproducible:

1. **Vendor the source data** under `data/<key>/` (e.g.
   `data/k8s-hardening/cis-2.0/`) with a `SOURCES.sha256` pin, and record the
   authority + licence in `metadata/sources.json`.
2. **Write a deterministic generator** `scripts/generate-<key>-catalog.py` that
   renders the source into a valid OSCAL catalog, and a `--check` freshness mode
   (byte-identical vs committed output) so CI can gate staleness.
3. **Follow the provenance discipline** (see `oscal/kubernetes-hardening`): two
   clocks (`published` = the source's release date, `last-modified` = render day,
   never conflated), in-artifact `provenance`/`status`/`maintainer` props,
   back-matter `rlinks` (not `links`), and source-hash-derived deterministic
   uuids. Prefer RFC-4122-valid uuids (version/variant nibbles forced) or the
   schema gate will reject them.
4. **OSCAL ids must start with a letter/underscore** — numerical source ids
   (e.g. CIS `1.1.1`) need a prefix (`cis-1.1.1`) or the schema's token regex
   rejects them.
5. **Be honest about provenance in the card**: if the authority does not publish
   OSCAL and you have rendered it yourself, mark it `unofficial` /
   `analyst-maintained`, keep the source's copyright note, and state it is for
   planning/scoping — never present a derived catalog as the authority's OSCAL.
6. Run `validate-catalogs.py`, the generator `--check`, and `validate-oscal.py`
   before committing; wire the `--check` into `.github/workflows/registry-ci.yml`.

### Updating Catalog Versions

If a catalog has been updated (new version released):

1. **Update the markdown file:**
   - Change version number and published date
   - Update source links if URLs changed
   - Update coverage numbers if controls changed
   - Add a "What's New" section summarizing changes from prior version

2. **Update `catalog-index.json`:**
   - Update `version`, `published`, `verifiedDate`
   - Update `controls` count if changed

3. **Submit a pull request** with:
   - Description of version changes (security fixes, new controls, clarifications)
   - Links to official release notes (if available)

### Proposing AU/NZ Compliance Mappings

If you discover a new regulatory requirement or mapping that should be tracked:

1. **Update `metadata/au-nz-compliance-map.json`:**
   - Add a new entry under `auNzComplianceMappings`
   - Specify jurisdiction (Australia, New Zealand, or both)
   - List which catalogs map to this requirement
   - Describe the applicability and coverage percentage

2. **Example:**
   ```json
   {
     "regulatory": "Queensland Government ICT Governance",
     "jurisdiction": "Australia",
     "applicableTo": ["Queensland Government Agencies"],
     "mappedCatalogs": [
       {
         "catalogId": "nist-800-53-rev5.2.0",
         "relationship": "primary-mapping",
         "coverage": "85%",
         "notes": "..."
       }
     ]
   }
   ```

3. **Submit a pull request** with:
   - Explanation of the regulatory requirement and its scope
   - Which organizations must comply
   - How it maps to existing catalogs
   - Links to official regulatory sources

### Adding New OSCAL Artifact Types

Currently this registry focuses on **catalogs**. Future expansion to profiles, components, assessments, and SSPs is planned. If you'd like to contribute in these areas:

1. **Create a directory** (e.g., `profiles/`, `components/`, `assessments/`)
2. **Create a README.md** documenting structure and submission process
3. **Submit a pull request** proposing the structure

## Code of Conduct

- Be respectful and inclusive
- Assume good intent
- Provide constructive feedback
- Cite sources for claims
- No spam or promotional content

## Questions?

- **For catalog accuracy:** Check `metadata/sources.json` for source verification
- **For AU/NZ applicability:** Refer to official ACSC, NZIST, or Privacy Commissioner guidance
- **For OSCAL technical details:** See https://pages.nist.gov/OSCAL/

---

**Thank you for contributing!**

**Last Updated:** 2026-12-12
