"""data/aescsf_cirmp_crosswalk.py — crosswalk mapping CIRMP cyber obligations to
real AESCSF v2 controls.

This is an ANALYST-MAINTAINED crosswalk, NOT a regulator-endorsed mapping. It
links each CIRMP cyber obligation to AESCSF v2 controls that *contribute to* /
*overlap with* the obligation — never a fabricated or definitive "satisfies"
claim. The regulator's mechanism is the CIRMP s.8(4)/s.8A(3) framework table:
complying with an AESCSF Security Profile *is* one way a responsible entity
discharges the s.8/s.8A obligation; this crosswalk only makes that relationship
transparent at control level, and every AESCSF control id below is verified to
exist in the vendored AESCSF v2 catalogue.

The D-sp / SP split mirrors the CIRMP Rules:
  baseline cyber        -> AESCSF Security Profile 1 (2020-21 core, s.8(4) item 5)
  enhanced cyber        -> AESCSF Security Profile 2 (2023 core,         s.8A(3) item 5)

Each entry: {cirmp: obligation id, basis: why (analyst), aescsf: [control ids]}.
Control ids were selected by keyword-searching the AESCSF v2 catalogue prose
against each obligation's requirements (matches the ISM cross-walk discipline:
grep the real statement text, never invent).
"""

AESCSF_CIRMP_CROSSWALK = {
    # CIRMP-S8  general cyber/info security (baseline) — controls selected and
    # implemented to meet cyber requirements, for all assets, more rigorously
    # for higher-priority assets, and evaluated for design effectiveness.
    "CIRMP-S8": {
        "basis": (
            "Baseline cyber/information-security requirement (s.8(1)(a)-(c)). "
            "AESCSF controls addressing selection & implementation of cyber "
            "controls across the asset base and their evaluation."
        ),
        "aescsf": [
            "architecture-1g",  # cyber controls selected+implemented to meet requirements
            "architecture-3h",  # cyber controls implemented for all assets in the function
            "architecture-3k",  # more rigorous controls for higher-priority assets
            "risk-4c",          # controls evaluated for design effectiveness
        ],
    },
    # CIRMP-S8B  credential compromise hazards (enhanced) — phishing-resistant MFA
    # and where MFA is required.
    "CIRMP-S8B": {
        "basis": (
            "s.8B requires phishing-resistant MFA on internet-connected and "
            "critical systems, privileged and unprivileged access, remote access. "
            "AESCSF access/authentication controls."
        ),
        "aescsf": [
            "access-1h",  # stronger credentials, MFA or single-use credentials
            "access-1i",  # MFA required for all access where feasible
            "access-ap4", # anti-pattern: single-factor access to non-public internet-facing assets
        ],
    },
    # CIRMP-S8C  lateral movement hazards (enhanced) — network segmentation,
    # least privilege, separation of controls.
    "CIRMP-S8C": {
        "basis": (
            "s.8C requires processes to outline systems/networks and mitigate "
            "lateral-movement material risks: segmentation, least privilege, "
            "security zones. AESCSF architecture/network controls."
        ),
        "aescsf": [
            "architecture-2b",  # IT separated from OT through segmentation
            "architecture-2h",  # assets segmented into distinct security zones
            "architecture-2e",  # network protections incorporate least privilege/function
            "access-2d",        # logical access incorporates least privilege
        ],
    },
    # CIRMP-S8A(2)(a)-(b)  enhanced cyber — timely patching / update, legacy
    # system replacement or mitigation.
    "CIRMP-S8A": {
        "basis": (
            "s.8A(2) enhanced: minimise/eliminate material risks from failure to "
            "patch or update, and from legacy/unsupported/obsolete components. "
            "AESCSF vulnerability + asset/change controls."
        ),
        "aescsf": [
            "threat-1l",   # vulnerability monitoring confirms remediation action
            "asset-3d",    # configuration baselines reviewed & updated periodically
            "asset-4e",    # changes and updates implemented in a secure manner
            "asset-1g",    # IT & OT asset inventory current
        ],
    },
}


def verify_crosswalk_against_catalog(catalog_control_ids):
    """Assert every AESCSF id in the crosswalk exists in the supplied catalogue.

    Returns a list of problems (empty if all resolve). Call this in the
    generator so a stale/renamed AESCSF control fails loudly instead of
    shipping a dangling link.
    """
    have = set(catalog_control_ids)
    problems = []
    for cirmp, entry in AESCSF_CIRMP_CROSSWALK.items():
        missing = [cid for cid in entry["aescsf"] if cid not in have]
        if missing:
            problems.append(f"{cirmp}: aescsf ids not in catalogue: {missing}")
    return problems