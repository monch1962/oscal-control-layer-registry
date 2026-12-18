# Vendored OSCAL profiles

This directory vendors the **actual OSCAL profiles** curated by this registry —
the machine-readable content, not links. They are the "tailoring" layer of the
control-layer registry: a catalogue lists every obligation, a **profile**
decides which obligations a baseline actually brings into scope and how it
adapts them.

## What is here

| File | Models | Selects |
|---|---|---|
| `energy-sp-1.profile.oscal.json` | Composite baseline for an **Australian electricity supplier** (SOCI + CIRMP + AESCSF v2 SP1) — s.4(1) CIRMP asset | CIRMP baseline (6) + AESCSF v2 SP1 (123) |
| `energy-sp-2.profile.oscal.json` | **Enhanced** composite (SOCI + CIRMP + AESCSF v2 SP2) — s.4A(1) / SoNS asset | CIRMP enhanced (13) + AESCSF v2 SP2 (275) |
| `resolved/energy-sp-1.resolved-catalog.oscal.json` | The flat control set **re-exported as a valid OSCAL Catalog** (a resolved profile is canonically a resolved-profile Catalog) | 129 controls / 44 groups |
| `resolved/energy-sp-2.resolved-catalog.oscal.json` | Same, for the enhanced composite | 288 controls / 53 groups |
| `essential-energy-vuln-patch.profile.oscal.json` | **Engagement-scoped** profile for a specific assessment of Essential Energy's **vulnerability and patch management** process/capabilities — CIRMP s.8A(2)(a)-(b) only | CIRMP-S8A (in scope: (a)-(b)) + AESCSF v2 vuln/patch (4) |
| `resolved/essential-energy-vuln-patch.resolved-catalog.oscal.json` | The engagement set flattened into a valid OSCAL Catalog | 5 controls / 2 groups |
| `e4eit-<domain>.profile.oscal.json` ×8 | ASD Essentials for Enterprise IT — one **official** ASC-shipped domain profile per E4EIT domain | 37/27/37/9/35/35/20/12 actions selected |
| `resolved/e4eit-<domain>.resolved-catalog.oscal.json` ×8 | The E4EIT domain baselines flattened into OSCAL Catalog form | matches the profile above |

The `.profile.oscal.json` files are **NIST-valid OSCAL Profiles**; the
`resolved/` files are **NIST-valid OSCAL Catalogs** — both are schema-gated by
the CI (see Validation). A reference card at `cards/profiles/Energy-Supplier-Profiles.md`
describes the profile set and surfaces it in `catalog-index.json` as
`type: profile`.

## Why electricity suppliers

An Australian electricity supplier is bound by **three** instruments at once:
the SOCI Act, the CIRMP Rules, and AESCSF (AEMO's energy-sector framework).
These composite profiles show how that composes on the OSCAL model:

- they **import** the CIRMP catalogue (`oscal/cirmp-rules.catalog.oscal.json`)
  for the all-hazards / cyber / personnel / supply-chain / physical obligations, and
- they **import** the community AESCSF v2 catalogue
  (`oscal/aescsf-v2.catalog.oscal.json`, vendored from badenh/aescsf-oscal) for
  the cyber-security overlay, and
- their `alter` directives attach the **analyst crosswalk**
  (`oscal/aescsf-cirmp-crosswalk.py`) to each CIRMP cyber obligation — e.g.
  CIRMP-S8B credential-compromise / phishing-resistant MFA → `access-1h`,
  `access-1i`, `access-ap4`.

Every AESCSF control id referenced is verified to exist in the vendored
catalogue by the CI gate (`scripts/validate-profiles.py`).

## The Essential Energy engagement profile

`essential-energy-vuln-patch.profile.oscal.json` and its resolved catalog are
**client/engagement-specific** — they exist for one security assessment: an
evaluation of Essential Energy's **vulnerability and patch management process
and capabilities**. They are intentionally narrower than the supplier composites
above.

- **Scope is a sub-clause of one obligation.** OSCAL profiles select *whole*
  controls, and the CIRMP catalogue models s.8A as a single control
  `CIRMP-S8A`. So the profile imports `CIRMP-S8A` in full and declares the
  engagement boundary honestly in its `engagement-scope` prop:
  **s.8A(2)(a)-(b) in scope** (timely patching; legacy / end-of-support
  replacement or mitigation); **s.8A(2)(c)-(d)** (emerging technology) **and
  the s.8A(3) framework-compliance table are out of scope** for this effort.
  The profile does not pretend (a)+(b) is a standalone control; it scopes an
  existing one.
- **Crosswalked capability targets.** The second import pulls the four AESCSF
  v2 vulnerability / change controls the analyst crosswalk maps to CIRMP-S8A —
  `threat-1l`, `asset-1g`, `asset-3d`, `asset-4e` — as concrete targets for
  assessing the *capability* behind the obligation.
- **Status.** Unofficial, analyst-maintained, like the supplier composites;
  named for a specific engagement (see `client` prop).

## Regenerating the Essential Energy files with oscal-cli

The profile carries the full engagement scope, and the resolved catalog is
produced **directly by `oscal-cli resolve`** — re-derive, don't hand-edit:

```bash
oscal-cli resolve --profile profiles/essential-energy-vuln-patch.profile.oscal.json --format json
```

Redirection to the committed file reproduces it byte-for-byte:

```bash
oscal-cli resolve --profile profiles/essential-energy-vuln-patch.profile.oscal.json \
  --format json > profiles/resolved/essential-energy-vuln-patch.resolved-catalog.oscal.json
```

How it works (the oscal-cli resolve engine, not a registry-specific script):

1. **Selection + tailoring (the oscal-cli role).** `oscal-cli resolve` runs the
   real NIST resolution engine against the profile: it imports the source
   catalogues, applies the `modify.alters` (which attach
   `aescsf-contributes-to` + the s.8A(2)(a)-(b) `assessment-scope` props to
   `CIRMP-S8A`), and — because the profile declares a `merge.custom` — emits
   the two catalog groups in declared order.
2. **Bodies from source catalogues.** Control content (props, parts, links,
   class) is carried verbatim from `oscal/cirmp-rules.catalog.oscal.json` and
   `oscal/aescsf-v2.catalog.oscal.json` — nothing is re-typed, so prose cannot
   drift.
3. **Deterministic identity.** The profile's metadata (title, date, registry
   props including `resolved-from`) is forwarded onto the emitted catalog, and
   the uuid is profile-derived, so regeneration is byte-identical. The
   `merge.custom` uses the NIST `insert-controls` form, so the profile also
   validates against the pinned NIST profile schema.

`validate-oscal.py` and `validate-profiles.py` confirm both files satisfy the
NIST schema. Because the Essential Energy files are engagement/client-specific
and kept local-only, this regeneration is a documented manual step rather than
a remote-CI drift gate.

## Provenance / honesty

- **E4EIT domain profiles are official ASD/ACSC OSCAL**, vendored as-shipped (v2026.10.15). Their only modification is the import `href`, rewritten from ASD's `#uuid` fragment to the in-repo catalog path (`../oscal/e4eit.catalog.oscal.json`) by `scripts/remap-e4eit-profiles.py` so the CI gate resolves them here. Re-derive with that script; don't hand-edit.
- **The energy-supplier profiles are unofficial and analyst-maintained.** No Australian government body (ASD,
  ACSC, Home Affairs, AEMO) has reviewed, published or endorsed these profiles
  or the crosswalk. `status: unofficial` / `maintainer: analyst-maintained` is
  set on every profile's metadata.
- **Not legal advice.** The profiles select and tailor catalogue controls; they
  never assert that any system *satisfies* them. The underlying CIRMP/SOCI
  catalogues carry their own provenance use-gate (see `oscal/README.md`).
- **AESCSF catalogue is community-generated.** `oscal/aescsf-v2.catalog.oscal.json`
  is a community conversion of AEMO's v2 Core workbook (badenh/aescsf-oscal),
  not an AEMO publication.
- **The crosswalk is analyst judgement, not a regulator claim.** It maps each
  CIRMP cyber obligation to AESCSF controls that *contribute to / overlap with*
  the obligation — never a fabricated "satisfies". Every AESCSF id is checked
  against the vendored catalogue.

## Filename convention

A NIST-valid OSCAL document ends in `.oscal.json`, with the artifact type as
the segment immediately before it: `.profile.oscal.json` for a profile,
`.resolved-catalog.oscal.json` for a resolved-profile Catalog. A bare `*.json`
in this tree is *not* OSCAL and should not be relied on as such.

## Single source of truth: the cirmp-soci source pin

The energy-supplier profiles are authored upstream in `monch1962/oscal-cirmp-soci`.
This repo vendors the upstream outputs verbatim under
`data/energy-supplier/` (profiles + flat resolved exports, plus a
`VERSION-VERIFICATION.md` recording the pinned upstream commit and a
`SOURCES.sha256` manifest) — so "the registry tracks upstream" is a
byte-checkable fact, not a promise.

`scripts/generate-energy-profiles.py` is the single-source-of-truth bridge:
it re-derives `profiles/energy-sp-{1,2}.profile.oscal.json` (re-pointing the
import hrefs to this repo's `oscal/` layout and carrying the licence prop) and
`profiles/resolved/energy-sp-{1,2}.resolved-catalog.oscal.json` (delegating to
`build-resolved-catalogs.convert` so the uuid seed, group slugs and mapping
are ONE derivation). Run it with `--check` to prove the committed outputs
match the pin; the CI gate (`registry-ci.yml`) runs it every build. The
crosswalk `rlinks` resolve against this repo's `oscal/` layout.

Update process: re-run the upstream generators, copy the four output files
into `data/energy-supplier/`, record the new upstream commit in
`VERSION-VERIFICATION.md`, run `scripts/generate-energy-profiles.py` (no
`--check`) to re-derive, then verify the full chain is green.

## Regenerating the resolved catalogs

`scripts/build-resolved-catalogs.py` turns the flat, consumable control set
(the sensor-facing export) into a NIST-valid resolved-profile Catalog
(E4EIT resolved catalogs are vendored official remaps, not converted here);
`scripts/validate-oscal.py` then checks the result against the pinned schema.
Both are deterministic — re-derive, don't hand-edit.

## Validation

```bash
pip install jsonschema regex
python scripts/validate-oscal.py     # catalogues + resolved catalogs
python scripts/validate-profiles.py  # profiles
```

Both gates are wired into `registry-ci.yml`.

**Status:** shipped — two energy-supplier composite profiles and one
engagement-scoped Essential Energy vulnerability & patch profile (2026-12).
**Last Updated:** 2026-12-15