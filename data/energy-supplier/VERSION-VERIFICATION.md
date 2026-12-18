# Energy-supplier profile source pin

The four files in this directory are the **source of truth** for the
registry's energy-supplier composite profiles. They are vendored verbatim
from the upstream authoring repo, `monch1962/oscal-cirmp-soci`, so the
registry's energy profiles are byte-reproducible offline and the CI freshness
gate can prove they track upstream.

| File | Origin (cirmp-soci path) |
|---|---|
| `energy-sp-1.profile.json` | `profile/energy-sp-1.profile.json` |
| `energy-sp-2.profile.json` | `profile/energy-sp-2.profile.json` |
| `energy-sp-1.json` | `profile-resolved/energy-sp-1.json` (flat export) |
| `energy-sp-2.json` | `profile-resolved/energy-sp-2.json` (flat export) |

**Upstream commit:** `09387b6` (cirmp-soci `main`, 2026-12-18) — the commit
that shipped the full SOCI spine and the licence-prop work; re-vendored and
re-derived same-day into this pin.

**Content contract:** `energy-sp-1` = CIRMP baseline (6) + AESCSF v2 SP1
(123) — a s.4(1) asset. `energy-sp-2` = CIRMP enhanced (13) + AESCSF v2 SP2
(275) — a s.4A(1) / SoNS asset. The composer ALSO emits `full-sp1` / `full-sp2`
(three-catalogue composites adding the scoped SOCI spine — 146 / 305
controls); those are authored in cirmp-soci and consumed from there (the
registry's `profiles/README.md` explains the energy-* vs full-* distinction).

**Update process:** re-run the cirmp-soci generators, copy the four files here,
record the new commit in this file, run
`python scripts/generate-energy-profiles.py` (regenerates the registry's
profiles + resolved catalogs from this pin), then the freshness gate
(`--check`) asserts the committed outputs match this vendored source.
