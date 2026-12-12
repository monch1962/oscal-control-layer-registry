"""data/app_ism_crosswalk.py — crosswalk mapping Australian Privacy Act 1988
Australian Privacy Principles (APPs) to real ISM (Information Security Manual,
Australian Signals Directorate) controls.

This is an ANALYST-MAINTAINED crosswalk, NOT a regulator-endorsed mapping. Under
no circumstances does it claim that an APP obligation "satisfies" an ISM control
or vice versa. Each link asserts only that the referenced ISM control *contributes
to* / *overlaps with* the practical management the APP requires. The ISM is a Cth
Government cyber-security manual (Crown copyright, CC-BY-4.0); the APP catalogue
is a statutory rights framework. Their subject matter overlaps only partially,
so many APP clauses (anonymity, direct marketing, government identifiers, data-
subject access/correction procedures) have no genuine ISM counterpart and are
mapped to the sentinel 'no_direct_ism_anchor' with an empty ism list.

Matching discipline: each ISM control id below was selected by GREPPING the real
ISM catalogue control titles (and group paths) for keywords that mirror the APP
intent. Every ism id literally exists in data/ism-oscal/ISM_catalog.json
(numeric ids of the form ism-XXXX); ism ids were never invented.

Each entry: {app: APP control id, basis: why (analyst, paraphrased), ism: [ids]}.
For 'no_direct_ism_anchor' entries, ism is [] and basis says why no ISM control
contributes.
"""

APP_ISM_CROSSWALK = {
    # ---- APP 1  Open and transparent management of personal information ----
    "app-1-1": {
        "basis": (
            "Overarching principle of open and transparent management of personal "
            "information. Contributes: ISM strategic/executive governance (security "
            "strategy and system security plan) which establishes documented, "
            "visible management of information handling."
        ),
        "ism": ["ism-0039", "ism-0041"],
    },
    "app-1-2": {
        "basis": (
            "Duty to implement practices, procedures and systems governing how the "
            "entity manages personal information. Contributes: ISM strategy and "
            "system-administration processes define documented procedures and "
            "systems for secure information handling."
        ),
        "ism": ["ism-0039", "ism-0042"],
    },
    "app-1-3": {
        "basis": (
            "Duty to maintain a clearly expressed, up-to-date APP privacy policy. "
            "Contributes (not satisfies): ISM requires security documentation to be "
            "approved, communicated and kept current, i.e. the discipline of "
            "maintaining an approved, current documented policy."
        ),
        "ism": ["ism-0047", "ism-0888"],
    },
    "app-1-4": {
        "basis": (
            "Content requirements for the privacy policy (what the policy must "
            "state). Content is privacy-law specific; no ISM control specifies "
            "policy content of this kind. No genuine cyber-security anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-1-5": {
        "basis": (
            "Duty to make the privacy policy reasonably available. Publication and "
            "onward availability to individuals is outside ISM scope (ISM governs "
            "protecting, not publicising, information). No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-1-6": {
        "basis": (
            "Duty to provide the privacy policy in a requested form. Media/format "
            "provision to requesters is not an ISM concern. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-1-7": {
        "basis": (
            "Disclosure in the privacy policy where a computer program makes, or "
            "substantially and directly facilitates, a decision significantly "
            "affecting an individual. Contributes: ISM governance of automated/"
            "artificial-intelligence decision systems (AI usage policy, AI "
            "applications, AI agent identification) governs such program-driven "
            "decision functions."
        ),
        "ism": ["ism-2074", "ism-2112", "ism-2133"],
    },
    "app-1-8": {
        "basis": (
            "Types of decisions made solely by the computer program to be disclosed "
            "in the privacy policy. Contributes: ISM controls on AI applications and "
            "AI agent identification address the operation and traceability of "
            "automated decision functions."
        ),
        "ism": ["ism-2112", "ism-2113"],
    },
    "app-1-9": {
        "basis": (
            "Definitional provision (what counts as making a decision). Interpretive "
            "definition; no operational ISM counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- APP 2  Anonymity and pseudonymity ----
    "app-2-1": {
        "basis": (
            "Individual's option to deal with the entity anonymously or via "
            "pseudonym. A privacy-rights provision; ISM controls access to "
            "protected systems through identified, authorised users and does not "
            "require preserving anonymity. No genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-2-2": {
        "basis": (
            "Exception circumstances where anonymity/pseudonymity need not be "
            "offered. Exemption provision; no ISM counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- APP 3  Collection of solicited personal information ----
    "app-3-1": {
        "basis": (
            "Agency may collect personal information only where reasonably "
            "necessary for, or directly related to, its functions/activities. "
            "Contributes: ISM data collection, retention and use control limits "
            "collection to what a function actually needs, supporting a necessary-"
            "only discipline."
        ),
        "ism": ["ism-2103"],
    },
    "app-3-2": {
        "basis": (
            "Organisation may collect personal information only where reasonably "
            "necessary for its functions/activities. Contributes: ISM data "
            "collection, retention and use controls support limiting collection to "
            "what a function requires."
        ),
        "ism": ["ism-2103", "ism-2123"],
    },
    "app-3-3": {
        "basis": (
            "Restrictions on collecting sensitive (special-category) information "
            "(except with consent or other grounds). Consent/necessity grounds for "
            "special data are a privacy-law concept; ISM has no sensitive-data-"
            "collection restriction. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-3-4": {
        "basis": (
            "Application of the sensitive-information collection rules. "
            "Procedural/carve-out; ISM has no counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-3-5": {
        "basis": (
            "Collection only by lawful and fair means. Lawfulness/fairness of "
            "collection is a legal standard; ISM governs securing data, not its "
            "lawful acquisition. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-3-6": {
        "basis": (
            "Collection only from the individual concerned (unless exceptions). "
            "Source-of-collection rule; no ISM counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-3-7": {
        "basis": (
            "Scope: principle applies to solicited collection. Applicability "
            "provision; no ISM counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- APP 4  Dealing with unsolicited personal information ----
    "app-4-1": {
        "basis": (
            "If an entity receives unsolicited personal information it must "
            "determine whether it could have collected it under APP 3. Contributes: "
            "ISM handling and containment of data spills addresses acting on "
            "information received that the entity did not solicit."
        ),
        "ism": ["ism-0133"],
    },
    "app-4-2": {
        "basis": (
            "Allows use/disclosure of the unsolicited information for the purposes "
            "of that APP 3 determination. Narrowly-scoped enabling provision; no "
            "ISM counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-4-3": {
        "basis": (
            "If the information could not lawfully have been collected it must be "
            "destroyed or de-identified as soon as practicable. Contributes: ISM "
            "data-spill containment plus IT-equipment and media sanitisation "
            "control the destruction/removal of information that should not be kept."
        ),
        "ism": ["ism-0133", "ism-0311", "ism-0375"],
    },
    "app-4-4": {
        "basis": (
            "Consequence: if APP 3 would not apply, APPs 5-13 otherwise govern the "
            "information. Cross-reference provision; no independent ISM "
            "counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- APP 5  Notification of the collection of personal information ----
    "app-5-1": {
        "basis": (
            "Duty to notify the individual, at or before collection, of specified "
            "matters about the collection. Individual notification/transparency is "
            "not an ISM function. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-5-2": {
        "basis": (
            "The matters to be notified (identity, purposes, consequences, overseas "
            "disclosure, etc.). Notification content is privacy-specific; no ISM "
            "counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- APP 6  Use or disclosure of personal information ----
    "app-6-1": {
        "basis": (
            "Use/disclosure only for the primary purpose or a permitted secondary "
            "purpose. Contributes: ISM accountability for, and process governing, "
            "data transfers controls how information is made available to others."
        ),
        "ism": ["ism-0661", "ism-0663"],
    },
    "app-6-2": {
        "basis": (
            "Permitted secondary purposes (consent, related purpose, threat to "
            "life/health, etc.). Statutory purposes/carve-outs; not ISM. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-6-3": {
        "basis": (
            "Agency-specific permitted disclosures. Statutory agency disclosures; "
            "no ISM counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-6-4": {
        "basis": (
            "Further permitted-use/disclosure cases. Statutory exceptions; no ISM "
            "counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-6-5": {
        "basis": (
            "Duty to make a written note of certain permitted uses/disclosures. "
            "Contributes: ISM data-transfer process and import/export monitoring "
            "record keeping supports documenting when data is shared."
        ),
        "ism": ["ism-0660", "ism-0663"],
    },
    "app-6-6": {
        "basis": (
            "Permitted secondary uses/disclosures under this clause. Statutory "
            "permissions; no ISM counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-6-7": {
        "basis": (
            "Scope exclusion (matters to which the principle does not apply). "
            "Applicability provision; no ISM counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- APP 7  Direct marketing ----
    "app-7-1": {
        "basis": (
            "No use/disclosure for direct marketing absent an exception. Direct "
            "marketing is a wholly privacy-law concept with no ISM counterpart "
            "(ISM is silent on commercial marketing uses of information). No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-7-2": {
        "basis": "Direct-marketing exception conditions. No ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-7-3": {
        "basis": "Further direct-marketing exception conditions. No ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-7-4": {
        "basis": "Direct marketing using sensitive information with consent. No ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-7-5": {
        "basis": "Direct-marketing exception (e.g. not-for-profits). No ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-7-6": {
        "basis": "Duty to provide an easy opt-out / no-direct-marketing request. No ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-7-7": {
        "basis": "No charge for opt-out request and time limits to comply. No ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-7-8": {
        "basis": "Scope exclusion (e.g. government-related matters). No ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- APP 8  Cross-border disclosure of personal information ----
    "app-8-1": {
        "basis": (
            "Before disclosing personal information to an overseas recipient, take "
            "reasonable steps to ensure the APP applies to the recipient. "
            "Contributes: ISM data-transfer controls (accountability, transfer "
            "process, authorised export) govern disclosure of information to "
            "external/overseas parties."
        ),
        "ism": ["ism-0661", "ism-0663", "ism-0664"],
    },
    "app-8-2": {
        "basis": (
            "Exceptions where the APP 8.1 accountability step does not apply "
            "(consent, enforcement bodies, etc.). Statutory exceptions; no ISM "
            "counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-8-3": {
        "basis": (
            "Application of the principle to relevant personal information. "
            "Applicability provision; no ISM counterpart. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- APP 9  Adoption, use or disclosure of government related identifiers ----
    "app-9-1": {
        "basis": (
            "Adoption of a government related identifier as the entity's own "
            "identifier restricted. Government-identifier handling is a privacy-law "
            "concept; ISM does not regulate adopting official identifiers. No anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-9-2": {
        "basis": "Restrictions on use/disclosure of government related identifiers. No ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-9-3": {
        "basis": "Application of the identifier rules. Applicability provision; no ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- APP 10  Quality of personal information ----
    "app-10-1": {
        "basis": (
            "Duty on collection to take reasonable steps to keep personal "
            "information accurate, up-to-date and complete. Contributes: ISM "
            "integrity mechanisms (integrity algorithms, validating file integrity) "
            "support the accuracy/validity of data held."
        ),
        "ism": ["ism-0998", "ism-0677"],
    },
    "app-10-2": {
        "basis": (
            "Duty on use/disclosure to ensure personal information is accurate, "
            "up-to-date, complete and relevant. Contributes: ISM data-integrity "
            "controls support maintaining correct/valid information in use."
        ),
        "ism": ["ism-0998", "ism-0677"],
    },

    # ---- APP 11  Security of personal information ----
    "app-11-1": {
        "basis": (
            "Duty to take reasonable steps to protect personal information from "
            "misuse, interference, loss, and unauthorised access, modification or "
            "disclosure. Core match: ISM system-owner duty to protect systems and "
            "their resources, plus access control, directly serve this."
        ),
        "ism": ["ism-0009", "ism-0027", "ism-0408"],
    },
    "app-11-2": {
        "basis": (
            "Duty to destroy or de-identify personal information no longer needed. "
            "Genuine match: ISM IT-equipment/media sanitisation and disposal "
            "controls govern removing/destroying information no longer required."
        ),
        "ism": ["ism-0311", "ism-0316", "ism-0375"],
    },
    "app-11-3": {
        "basis": (
            "Security steps expressly include technical and organisational measures. "
            "Genuine match: ISM protection of systems/resources, user identification "
            "and system access requirements are the technical+organisational "
            "measures that protect held information."
        ),
        "ism": ["ism-0009", "ism-0027", "ism-0414"],
    },

    # ---- APP 12  Access to personal information ----
    "app-12-1": {
        "basis": (
            "Duty to give an individual access to their personal information on "
            "request. A data-subject access right; ISM access controls regulate who "
            "within an organisation may access protected systems, not individual "
            "rights to their own records. No genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-12-2": {
        "basis": "Applicability of the access obligation. Procedural; no ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-12-3": {
        "basis": "Grounds on which access may be refused. Legal refusal grounds; no ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-12-4": {
        "basis": "Obligations when refusing access (inform, provide reasons). Procedural; no ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-12-5": {
        "basis": "Content of notice of refusal. Procedural/notice; no ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-12-6": {
        "basis": "Access may be given via a mutually agreed intermediary. Delivery mechanism; no ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-12-7": {
        "basis": "Agency must not charge for access. Charging prohibition; no ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-12-8": {
        "basis": "Charges/conditions around providing access. Procedural; no ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-12-9": {
        "basis": "Written notice requirements on refusal. Procedural/notice; no ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-12-10": {
        "basis": "Reasons may include commercially sensitive decision explanations. Procedural; no ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- APP 13  Correction of personal information ----
    "app-13-1": {
        "basis": (
            "Duty to correct personal information that is inaccurate, out-of-date, "
            "incomplete, irrelevant or misleading (on individual request or "
            "otherwise). Contributes: ISM data-integrity mechanisms support keeping "
            "held/used records accurate and valid."
        ),
        "ism": ["ism-0998", "ism-0677"],
    },
    "app-13-2": {
        "basis": "Correction duty in respect of unsolicited information. Contributes: ISM data-integrity controls support correctness of held information.",
        "ism": ["ism-0998", "ism-0677"],
    },
    "app-13-3": {
        "basis": "Written notice of refusal to correct. Procedural/notice; no ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-13-4": {
        "basis": "Correction obligations where the entity refuses or cannot correct. Procedural; no ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "app-13-5": {
        "basis": "Obligations on request under 13.1/13.4 (correction, notification to recipients). Procedural; no ISM counterpart. No anchor.",
        "no_direct_ism_anchor": True,
        "ism": [],
    },
}


def verify_crosswalk_against_catalog(ism_ids):
    """Assert every ISM id referenced in the crosswalk exists in the supplied
    catalogue.

    ism_ids is an iterable of real ISM control ids from
    data/ism-oscal/ISM_catalog.json (numeric ids of the form ism-XXXX). Call this
    in a generator/runner so a stale or typo'd ISM control fails loudly instead of
    shipping a dangling link.

    Returns a list of problems (empty if all resolve).
    """
    have = set(ism_ids)
    problems = []
    for app, entry in APP_ISM_CROSSWALK.items():
        missing = [cid for cid in entry["ism"] if cid not in have]
        if missing:
            problems.append(f"{app}: ism ids not in catalogue: {missing}")
    return problems
