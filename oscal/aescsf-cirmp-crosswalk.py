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
    # CIRMP-S6  material risk definition — the impact categories a CIRMP must
    # treat as material (stoppage/slowdown, loss/manipulation of a critical
    # component, OT/ICT interference, offshore handling, remote access, and
    # impact to business-critical data). Not itself a compliance action; the
    # AESCSF controls below operationalise these impact categories so a
    # security program addresses them. Contributes-to, never satisfies.
    "CIRMP-S6": {
        "basis": (
            "Definitional (s.6). The material-risk impact categories (stoppage/"
            "major slowdown, loss or manipulation of critical components, impact "
            "to business-critical data availability/integrity/confidentiality) "
            "are what a security program must keep continuity and data "
            "protection controls focused on. AESCSF controls that sustain "
            "operation and protect critical assets against those impacts."
        ),
        "aescsf": [
            "response-4a",  # continuity plans sustain/restore operation
            "response-4d",  # continuity plans address potential impacts
            "response-4e",  # assets to sustain minimum operations identified
            "response-4f",  # IT/OT/information assets + backup availability
            "asset-2a",     # information assets important to the function inventoried
            "risk-2a",      # cyber risks identified (incl. material risks)
        ],
    },
    # CIRMP-S7  general all-hazards process — the entity must keep a process/
    # system to identify operational context and material risks, minimise/
    # eliminate them, and keep the CIRMP current (s.30AE/30AF review duties).
    "CIRMP-S7": {
        "basis": (
            "s.7 requires an established and maintained process/system that "
            "identifies material risks and minimises/eliminates them, and keeps "
            "the plan current (review duties s.30AE/30AF). AESCSF risk-"
            "management program and risk-identification controls."
        ),
        "aescsf": [
            "risk-1a",  # strategy for cyber risk management
            "risk-1c",  # program established+maintained to perform risk activities
            "risk-2a",  # cyber risks identified
            "risk-2b",  # defined method to identify risks
            "risk-2c",  # operations/business stakeholders participate
            "risk-3a",  # risks prioritised based on estimated impact
        ],
    },
    # CIRMP-S9  personnel hazards (baseline) — identify critical workers, permit
    # access to critical components only on assessed suitability, address
    # malicious/negligent employees/contractors and off-boarding.
    "CIRMP-S9": {
        "basis": (
            "s.9 requires identifying critical workers, granting them access to "
            "critical components only where suitably assessed, and addressing "
            "insider and off-boarding material risks. AESCSF workforce vetting "
            "and separation controls."
        ),
        "aescsf": [
            "workforce-1a",  # personnel vetting (background checks) at hire
            "workforce-1c",  # vetting at hire + periodically for sensitive roles
            "workforce-1b",  # personnel separation procedures address security
            "workforce-1d",  # separation/transfer procedures + supplementary vetting
        ],
    },
    # CIRMP-S9A  personnel hazards (enhanced) — unauthorised/unsupervised access
    # to critical components, credential/privileged-access compromise, access by
    # non-critical persons, and ongoing suitability monitoring.
    "CIRMP-S9A": {
        "basis": (
            "s.9A enhanced: minimise/eliminate material risks from unauthorised "
            "or unsupervised access to critical components and from credential/"
            "privileged-access compromise, and monitor ongoing suitability. "
            "AESCSF logical-access controls + workforce vetting."
        ),
        "aescsf": [
            "access-1g",     # privileged credentials limited to required processes
            "access-2e",     # logical access incorporates least privilege
            "access-2d",     # logical access implements least privilege
            "workforce-1c",  # vetting for positions with sensitive access
        ],
    },
    # CIRMP-S10  supply chain hazards (baseline) — address unauthorised access/
    # interference/exploitation of the supply chain, privileged-access misuse by
    # providers, disruption from supply-chain issues, and major suppliers.
    "CIRMP-S10": {
        "basis": (
            "s.10 requires a process/system to minimise/eliminate material risks "
            "from supply-chain unauthorised access, privileged-access misuse by "
            "providers, and disruption, and to list major suppliers. AESCSF "
            "supply-chain third-party identification + risk controls."
        ),
        "aescsf": [
            "third-parties-1c",  # defined method to identify supplier risks
            "third-parties-1e",  # escalation for suppliers with privileged access
            "third-parties-2c",  # identify requirements + implement protecting controls
            "third-parties-2a",  # selection considers cybersecurity qualifications
        ],
    },
    # CIRMP-S10A  supply chain hazards (enhanced) — additional regard to
    # dependencies on suppliers and a secure/resilient supply chain for critical
    # components.
    "CIRMP-S10A": {
        "basis": (
            "s.10A enhanced: apply supply-chain requirements with additional "
            "regard to supplier dependencies and maintaining a secure/resilient "
            "supply chain for critical components. AESCSF supplier prioritisation "
            "and more-rigorous-controls."
        ),
        "aescsf": [
            "third-parties-1e",  # escalated prioritisation of critical suppliers
            "third-parties-2e",  # more rigorous controls for higher-priority suppliers
            "third-parties-2k",  # bills-of-material evaluation for key assets
        ],
    },
    # CIRMP-S11  physical security + natural hazards (baseline) — identify
    # physical critical components, control/respond to access, and test.
    "CIRMP-S11": {
        "basis": (
            "s.11 requires identifying physical critical components, controlling "
            "access to them (critical workers or accompanied visitors), responding "
            "to unauthorised access, and testing the arrangements. AESCSF physical-"
            "access controls."
        ),
        "aescsf": [
            "access-3a",  # physical access controls implemented
            "access-3d",  # physical access requirements established+maintained
            "access-3e",  # physical access least privilege
            "access-3b",  # physical access privileges revoked when not needed
            "architecture-3a",  # logical+physical access controls protect important assets
        ],
    },
    # CIRMP-S11A  physical security + natural hazards (enhanced) — centrally
    # manage physical security, considering the physical consequences of ALL
    # hazards (cyber, credential, lateral movement, personnel, supply chain).
    "CIRMP-S11A": {
        "basis": (
            "s.11A enhanced: centrally manage physical security and natural "
            "hazards, considering the physical consequences arising from all "
            "hazards (not just physical ones). AESCSF physical-access controls "
            "plus separation-of-duties review."
        ),
        "aescsf": [
            "access-3e",  # physical access least privilege
            "access-3f",  # physical access separation of duties
            "access-3h",  # higher-risk physical privileges receive extra scrutiny
            "risk-2a",    # cyber risks (incl. physical consequences of them) identified
        ],
    },
}


def verify_crosswalk_against_catalog(catalog_control_ids):
    """Assert every AESCSF id in the crosswalk exists in the supplied catalogue.

    Returns a list of problems (empty if all resolve). Call this in the
    generator so a stale/renamed AESCSF control fails loudly instead of
    shipping a dangling link.

    IMPORTANT: pass the TARGET catalogue's id set — the AESCSF v2 catalogue
    (oscal/aescsf-v2.catalog.oscal.json, via catalog_control_ids(...)). This
    crosswalk maps CIRMP -> AESCSF, so the ids it checks are the *AESCSF* side.
    Do NOT pass the CIRMP catalogue's ids (oscal/cirmp-rules.catalog.oscal.json):
    every AESCSF id would be reported missing and you'd chase a phantom break.
    The CIRMP side is verified separately (each crosswalk key must exist in the
    CIRMP catalogue) by the caller / the CI gate.
    """
    have = set(catalog_control_ids)
    problems = []
    for cirmp, entry in AESCSF_CIRMP_CROSSWALK.items():
        missing = [cid for cid in entry["aescsf"] if cid not in have]
        if missing:
            problems.append(f"{cirmp}: aescsf ids not in catalogue: {missing}")
    return problems