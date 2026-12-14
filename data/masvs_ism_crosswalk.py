"""data/masvs_ism_crosswalk.py — analyst crosswalk mapping every OWASP MASVS
v2.1.0 mobile-app verification control (oscal/masvs.catalog.oscal.json, 24
controls) to real Australian Signals Directorate ISM controls
(oscal/ism.catalog.oscal.json).

This is an ANALYST-MAINTAINED crosswalk, NOT a regulator-endorsed mapping and
NOT a compliance equivalence claim. Each link asserts only that the referenced
ISM control *contributes to* / *overlaps with* the practical cyber-security
management the MASVS control verifies; nothing here claims an ISM control
"satisfies" a MASVS control or vice versa. MASVS (OWASP, CC BY-SA 4.0) is a
mobile-app verification standard; the ISM (ASD, CC-BY-4.0) is a government
cyber-security manual. Their subject matter overlaps only partially: ISM is
infrastructure/system-centric while MASVS is app-centric, so several MASVS
controls (pure privacy-transparency duties, anti-static/anti-dynamic analysis
techniques) have no genuine ISM counterpart and are mapped to the sentinel
'no_direct_ism_anchor' with an empty ism list.

Matching discipline: every ISM control id below was selected by READING the
actual 'parts' prose (not the generic titles) of candidate ISM controls in
oscal/ism.catalog.oscal.json and matching it to the MASVS requirement
statement (parts[].prose). Every ism id literally exists in the catalogue
(numeric ids of the form ism-XXXX, plus ism-principle-* ids); ids were never
invented and are cited as identifiers only. ISM prose is paraphrased, never
copied. Note: ISM control ism-1922 itself mandates use of the OWASP MASVS in
mobile application development, which frames this whole crosswalk as ISM-
consistent, but ism-1922 is not cited per-control because the mapping targets
substantive security controls.

Each entry: {masvs control id: {'basis': why (analyst, paraphrased),
'ism': [ids]}}. For 'no_direct_ism_anchor' entries, ism is [] and basis says
why no ISM control contributes.
"""

MASVS_ISM_CROSSWALK = {
    # ---- MASVS-STORAGE ----
    "masvs-storage-1": {
        "basis": (
            "Sensitive data intentionally stored by the app must be protected "
            "regardless of storage location. Contributes: ISM requires mobile "
            "devices to encrypt internal storage and removable media using "
            "ASD-approved cryptography, requires all data stored on media to "
            "be encrypted, and requires an approved algorithm for data at rest."
        ),
        "ism": ["ism-0869", "ism-1059", "ism-1080"],
    },
    "masvs-storage-2": {
        "basis": (
            "Preventing unintentional exposure/storage of sensitive data "
            "(side-effect APIs, backups, logs, shared locations). Contributes: "
            "ISM enforces separation of classified and personal data on mobile "
            "devices, prohibits storing classified data on privately-owned "
            "devices, and blocks data transfers over USB — all of which "
            "constrain where app data can end up."
        ),
        "ism": ["ism-1482", "ism-1866", "ism-2098"],
    },

    # ---- MASVS-CRYPTO ----
    "masvs-crypto-1": {
        "basis": (
            "Current strong cryptography used per industry best practice. "
            "Contributes: ISM restricts cryptographic equipment, applications "
            "and libraries to approved algorithms, and requires an approved "
            "algorithm for encrypting data at rest."
        ),
        "ism": ["ism-0471", "ism-1080"],
    },
    "masvs-crypto-2": {
        "basis": (
            "Key management across the lifecycle (generation, storage, "
            "protection). Contributes: ISM requires cryptographic key "
            "management processes and procedures to be developed and "
            "maintained, and requires credentials/keys stored on systems to "
            "be protected (e.g. via a hardware security module or strong "
            "storage transformations)."
        ),
        "ism": ["ism-0507", "ism-1402"],
    },

    # ---- MASVS-AUTH ----
    "masvs-auth-1": {
        "basis": (
            "Secure authentication and authorization protocols toward the "
            "remote endpoint. Contributes: ISM mandates multi-factor "
            "authentication for human users of online services handling "
            "sensitive data, specifies the MFA factor types, and prescribes "
            "the password-based single-factor fallback where MFA is unsupported."
        ),
        "ism": ["ism-1504", "ism-1401", "ism-0417"],
    },
    "masvs-auth-2": {
        "basis": (
            "Local authentication (biometrics, PIN) implemented per platform "
            "best practice. Contributes: ISM requires systems to enforce a "
            "screen lock that re-authenticates with all factors and cannot be "
            "disabled, and requires mobile devices to prevent personnel from "
            "disabling or modifying security functionality once provisioned — "
            "the platform-enforcement layer local authentication depends on."
        ),
        "ism": ["ism-2012", "ism-0864"],
    },
    "masvs-auth-3": {
        "basis": (
            "Additional authentication for sensitive in-app operations. "
            "Contributes: ISM multi-factor authentication requirements add a "
            "second factor to human-user authentication, which is the same "
            "step-up mechanism MASVS verifies for sensitive operations."
        ),
        "ism": ["ism-1504", "ism-1401"],
    },

    # ---- MASVS-NETWORK ----
    "masvs-network-1": {
        "basis": (
            "All network traffic secured per current best practice (TLS, no "
            "bypasses). Contributes: ISM requires mobile applications to "
            "encrypt all sensitive or classified data communicated over "
            "public network infrastructure with approved cryptography, and "
            "requires TLS connections to use the latest TLS version and "
            "perfect forward secrecy."
        ),
        "ism": ["ism-2108", "ism-1139", "ism-1453"],
    },
    "masvs-network-2": {
        "basis": (
            "Identity pinning for remote endpoints under the developer's "
            "control. Contributes (not satisfies): ISM requires software that "
            "processes digital signatures to validate them against a "
            "certificate trust chain with revocation checking — the "
            "endpoint-certificate trust validation that pinning extends; ISM "
            "imposes no pinning requirement itself."
        ),
        "ism": ["ism-2050"],
    },

    # ---- MASVS-PLATFORM ----
    "masvs-platform-1": {
        "basis": (
            "Secure use of IPC mechanisms exposing data/functionality to "
            "other apps and the user. Contributes: ISM has no mobile-IPC "
            "control; the closest genuine anchors are device-level "
            "enforcement of separation between organisational and personal "
            "apps/data, and the API-level requirement to authenticate and "
            "authorise clients before exposing non-public data — the same "
            "authorise-before-exposing principle IPC must apply."
        ),
        "ism": ["ism-2096", "ism-1817"],
    },
    "masvs-platform-2": {
        "basis": (
            "WebViews configured securely against data leakage and exposure "
            "of native functionality (e.g. JavaScript bridges). Contributes: "
            "ISM has no WebView control; the closest anchors are web-"
            "application output encoding (mitigating injection/XSS in "
            "rendered web content) and mitigation of the OWASP API Security "
            "Top 10 in web API development (the analogue for securing "
            "bridge-exposed interfaces)."
        ),
        "ism": ["ism-1241", "ism-1851"],
    },
    "masvs-platform-3": {
        "basis": (
            "UI must not leak sensitive data (screenshots, shoulder surfing, "
            "shared devices). Contributes: ISM restricts viewing sensitive or "
            "classified data on mobile devices in public locations unless "
            "steps reduce screen observation, and requires privacy filters on "
            "the screens of high-classification mobile devices."
        ),
        "ism": ["ism-0866", "ism-1145"],
    },

    # ---- MASVS-CODE ----
    "masvs-code-1": {
        "basis": (
            "App requires an up-to-date platform version. Contributes: ISM "
            "requires security updates to be applied to mobile devices as "
            "soon as available and requires documented patch management "
            "processes and procedures — the update discipline that keeps "
            "platform versions current."
        ),
        "ism": ["ism-1366", "ism-1143"],
    },
    "masvs-code-2": {
        "basis": (
            "Mechanism for enforcing app updates in production. Contributes: "
            "ISM requires a centralised managed approach that confirms "
            "patches/updates have been applied successfully, and requires "
            "patches for applications to be applied within defined timeframes "
            "— enforcement of the update lifecycle at the application layer."
        ),
        "ism": ["ism-0298", "ism-1693"],
    },
    "masvs-code-3": {
        "basis": (
            "No software components with known vulnerabilities. Contributes: "
            "ISM requires a software bill of materials to be produced and "
            "made available, requires an available SBOM to be used to ensure "
            "imported third-party components have no known vulnerabilities, "
            "and requires vulnerability scanning with an up-to-date "
            "vulnerability database."
        ),
        "ism": ["ism-1730", "ism-2054", "ism-1808"],
    },
    "masvs-code-4": {
        "basis": (
            "All untrusted inputs validated and sanitised (UI, IPC, network, "
            "file system; injection/deserialisation). Contributes: ISM "
            "requires validation and sanitisation of all input received over "
            "the internet by software, documented and tested input validation "
            "rules, and validation of data sources and serialised inputs "
            "before deserialisation."
        ),
        "ism": ["ism-1240", "ism-2057", "ism-2058"],
    },

    # ---- MASVS-RESILIENCE ----
    "masvs-resilience-1": {
        "basis": (
            "App validates the integrity of the platform (compromised OS "
            "detection). Contributes: ISM requires integrity monitoring and "
            "centralised event logging for software-based isolation "
            "environments and requires memory integrity functionality to be "
            "enabled — platform-integrity validation at the OS layer; ISM has "
            "no jailbreak/root-detection control for apps."
        ),
        "ism": ["ism-1607", "ism-1896"],
    },
    "masvs-resilience-2": {
        "basis": (
            "Anti-tampering mechanisms preserving app integrity. "
            "Contributes: ISM requires all software artefacts to be verified "
            "by digital signature or secure hash before import and requires "
            "unauthorised modification of the authoritative source for "
            "software to be prevented — integrity-of-code discipline that "
            "anti-tampering builds on; ISM does not mandate anti-tamper/"
            "RASP techniques."
        ),
        "ism": ["ism-2027", "ism-1816"],
    },
    "masvs-resilience-3": {
        "basis": (
            "Anti-static-analysis techniques (obfuscation, hardening against "
            "code comprehension). ISM contains no control addressing "
            "obfuscation or resistance to static analysis of applications; "
            "this is an app-engineering technique outside ISM's "
            "infrastructure-centric scope. No genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "masvs-resilience-4": {
        "basis": (
            "Anti-dynamic-analysis techniques (debugger/instrumentation "
            "detection, runtime-tamper resistance). ISM contains no control "
            "addressing resistance to dynamic analysis or runtime "
            "instrumentation of applications. No genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- MASVS-PRIVACY ----
    "masvs-privacy-1": {
        "basis": (
            "Minimise access to sensitive data and resources; third-party "
            "sharing only when necessary and with user consent. Contributes: "
            "ISM requires system owners to implement and maintain data "
            "minimisation practices, requires informed and explicit consent "
            "before collected data is used for secondary purposes, and holds "
            "human users accountable for data transfers — the data-handling "
            "controls closest to minimised, consented, accountable sharing."
        ),
        "ism": ["ism-2021", "ism-2103", "ism-0661"],
    },
    "masvs-privacy-2": {
        "basis": (
            "Prevent identification of the user (anonymisation, "
            "pseudonymisation, unlinkability, fingerprint isolation). ISM "
            "governs identifying and authenticating users rather than "
            "anonymising them, and contains no de-identification or "
            "unlinkability controls. No genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "masvs-privacy-3": {
        "basis": (
            "Transparency about data collection, storage and sharing "
            "practices. Informing users how their data is handled is a "
            "privacy-law disclosure duty; ISM governs protecting data, not "
            "publicising handling practices to individuals. No genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "masvs-privacy-4": {
        "basis": (
            "User control over their data (manage, delete, modify; revoke "
            "consent; re-prompt on scope change). Contributes (deletion "
            "aspect only): ISM data-sanitisation and disposal controls govern "
            "removing data no longer needed — the organisational discipline "
            "behind user-initiated deletion; ISM does not recognise data-"
            "subject deletion or consent-revocation rights."
        ),
        "ism": ["ism-0311", "ism-0375"],
    },
}


def verify_crosswalk_against_catalog(ism_ids):
    """Return a list of problems resolving the crosswalk against a supplied
    set of ISM catalogue control ids (empty list = all clean).

    Checks that (a) every referenced ISM id literally exists in the catalogue,
    and (b) each MASVS entry is internally consistent (no-anchor entries carry
    no ISM ids; anchored entries carry at least one).
    """
    have = set(ism_ids)
    problems = []
    for masvs_control_id in sorted(MASVS_ISM_CROSSWALK):
        entry = MASVS_ISM_CROSSWALK[masvs_control_id]
        anchor = entry.get("no_direct_ism_anchor", False)
        refs = entry.get("ism", [])
        missing = [cid for cid in refs if cid not in have]
        if missing:
            problems.append(f"{masvs_control_id}: ism ids not in catalogue: {missing}")
        if anchor and refs:
            problems.append(
                f"{masvs_control_id}: flagged no_direct_ism_anchor but lists ISM ids {refs}"
            )
        if not anchor and not refs:
            problems.append(
                f"{masvs_control_id}: no ISM ids and no no_direct_ism_anchor flag"
            )
    return problems
