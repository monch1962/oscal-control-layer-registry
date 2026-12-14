"""data/wstg_ism_crosswalk.py — crosswalk mapping every OWASP Web Security
Testing Guide (WSTG) v5.0 web-application security TEST procedure
(oscal/wstg.catalog.oscal.json, 134 controls, ids like wstg-info-01,
wstg-inpv-04 is NOT used in v5.0 — this catalogue uses wstg-injt-XX for the
Injection family) to real Australian Signals Directorate Information Security
Manual (ISM) controls (oscal/ism.catalog.oscal.json, ISM 2026.09.4).

This is an ANALYST-MAINTAINED crosswalk, NOT a regulator-endorsed mapping and
NOT a claim that any ISM control "satisfies" a WSTG test procedure. Each link
asserts only that the referenced ISM control *contributes to* / *overlaps
with* the practical security control the WSTG test procedure examines. WSTG is
a testing methodology (OWASP, CC BY-SA 4.0); ISM is the Cth Government cyber
security manual (Crown copyright, CC-BY-4.0). Their subject matter overlaps
only partially, so tests whose intent is a pure web/browser protocol technique
with no genuine ISM counterpart (e.g. HTTP request smuggling, web cache
poisoning, DOM clobbering, service workers) are mapped to the sentinel
'no_direct_ism_anchor' with an empty ism list.

Matching discipline: every ISM id below was selected by READING the real
'parts' prose of candidate ISM controls in the vendored catalogue and matching
it to the WSTG test's name and 'objective' parts. Anchor clusters suggested
from older ISM revisions were re-verified and mostly replaced (e.g. in this
version ism-1122 is a cabling control and ism-1866/1867/1868 are mobile-device
controls — they are NOT cited here; the genuine penetration-testing anchors are
ism-2118/ism-2119, software security testing ism-0402/ism-2028, and the web
application development family ism-1239/1240/1241/1849/1850/1851/2063-2067).
Every ism id literally exists in oscal/ism.catalog.oscal.json; ids were never
invented.

Each entry: {wstg control id: {'basis': why (analyst, paraphrased), 'ism':
[ids]}}. For 'no_direct_ism_anchor' entries, ism is [] and basis says why no
ISM control contributes.
"""

WSTG_ISM_CROSSWALK = {
    # ---- Information Gathering (9) ----
    "wstg-info-01": {
        "basis": (
            "Search-engine discovery of sensitive design/configuration "
            "information exposed via third-party services. Contributes: ISM "
            "personnel are required to avoid posting work-related information "
            "on unauthorised online services, and organisations must limit "
            "what network/system details are published publicly, i.e. the "
            "same minimise-public-exposure discipline the test verifies."
        ),
        "ism": ["ism-0820", "ism-2106", "ism-1178"],
    },
    "wstg-info-02": {
        "basis": (
            "Fingerprinting the web server version to find known "
            "vulnerabilities. Contributes: ISM requires vulnerabilities in "
            "online services to be patched within defined timeframes and "
            "vendor-unsupported online services to be removed, which is the "
            "remediation posture the fingerprinting test feeds."
        ),
        "ism": ["ism-1690", "ism-1905"],
    },
    "wstg-info-03": {
        "basis": (
            "Metafiles (robots.txt, sitemaps, security.txt) revealing hidden "
            "paths and functionality. Contributes: ISM limits published "
            "information to what is necessary (network documentation only "
            "contains details required for the service) and requires a "
            "security.txt disclosure channel, reducing accidental exposure of "
            "obfuscated paths."
        ),
        "ism": ["ism-1178", "ism-1717"],
    },
    "wstg-info-04": {
        "basis": (
            "Enumerating web applications, DNS names, virtual hosts, "
            "subdomains and certificates to map the attack surface. "
            "Contributes: ISM requires systems and outsourced cloud services "
            "to be registered and inventoried, so an organisation that "
            "complies knows (and can scope) its externally reachable estate."
        ),
        "ism": ["ism-1525", "ism-1966", "ism-1637"],
    },
    "wstg-info-05": {
        "basis": (
            "Reviewing page comments, JavaScript and source maps for "
            "information leakage. Contributes: ISM's limitation of published "
            "information and data-spill containment apply to accidentally "
            "exposed front-end artefacts containing sensitive details."
        ),
        "ism": ["ism-1178", "ism-0133"],
    },
    "wstg-info-06": {
        "basis": (
            "Identifying application entry and injection points through "
            "request/response analysis. Contributes: ISM requires validation "
            "and sanitisation of all input received by software over the "
            "internet and local networks — the control pair that governs how "
            "those entry points must be hardened."
        ),
        "ism": ["ism-1240", "ism-2016"],
    },
    "wstg-info-07": {
        "basis": (
            "Mapping execution paths and principal workflows. ISM does not "
            "address application workflow mapping; no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-info-08": {
        "basis": (
            "Fingerprinting web application framework components for "
            "outdated/unsupported versions with known vulnerabilities. "
            "Contributes: ISM patch-management timeframes for applications and "
            "removal of vendor-unsupported online services address exactly the "
            "risk this test measures."
        ),
        "ism": ["ism-1693", "ism-1905"],
    },
    "wstg-info-09": {
        "basis": (
            "Mapping the application architecture and technologies in use. "
            "Contributes: ISM system-owner duties require determining system "
            "boundaries and conducting a threat and risk assessment per "
            "system, which presupposes architectural knowledge of the kind "
            "this test builds."
        ),
        "ism": ["ism-1633", "ism-1203"],
    },

    # ---- Configuration and Deployment Management (14) ----
    "wstg-conf-01": {
        "basis": (
            "Reviewing network infrastructure configuration, including cloud/"
            "container isolation, for unintended exposure. Contributes: ISM "
            "network segmentation and network access control requirements "
            "limit traffic flows within and between segments to business "
            "needs, and IT equipment is hardened to approved baselines."
        ),
        "ism": ["ism-1181", "ism-1182", "ism-1858"],
    },
    "wstg-conf-02": {
        "basis": (
            "Platform configuration: default/sample files removed, debug "
            "disabled, logging in place, hardening applied. Contributes: ISM "
            "requires unneeded components to be disabled or removed, default "
            "accounts/credentials to be changed, software usage and error "
            "messages to be centrally logged, and hardened configurations "
            "maintained."
        ),
        "ism": ["ism-0380", "ism-0383", "ism-1911"],
    },
    "wstg-conf-03": {
        "basis": (
            "Old, backup and unreferenced files, and stray cloud objects, "
            "exposing sensitive information. Contributes: ISM limits published "
            "information to what is necessary and treats exposure of data that "
            "should not be public as a data spill requiring containment."
        ),
        "ism": ["ism-1178", "ism-0133"],
    },
    "wstg-conf-04": {
        "basis": (
            "Enumerating admin interfaces and checking for default/weak "
            "credentials and over-exposure. Contributes: ISM requires "
            "networked management interfaces to not be directly exposed to the "
            "internet and to be reachable only from a dedicated segregated "
            "management network, and default credentials to be changed."
        ),
        "ism": ["ism-1863", "ism-2160", "ism-0383"],
    },
    "wstg-conf-05": {
        "basis": (
            "Enumerating supported HTTP methods and testing access-control "
            "bypass via method overriding. Pure web-protocol technique; ISM "
            "does not govern HTTP method handling in web applications. No "
            "genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-conf-06": {
        "basis": (
            "Reviewing HSTS header configuration and the HTTP-to-HTTPS path. "
            "Contributes: ISM requires web server software to specify HSTS "
            "among its security headers and all web application content to be "
            "offered exclusively using HTTPS."
        ),
        "ism": ["ism-1424", "ism-1552"],
    },
    "wstg-conf-07": {
        "basis": (
            "Rogue file permissions on hosts, container filesystems and cloud "
            "storage, and secrets with overly broad permissions. Contributes: "
            "ISM limits server-application accounts' filesystem access, "
            "restricts who may change file permissions on approved paths, and "
            "minimises server-to-server filesystem communications."
        ),
        "ism": ["ism-1250", "ism-1746", "ism-1479"],
    },
    "wstg-conf-08": {
        "basis": (
            "Subdomain takeover via forgotten or dangling DNS entries. "
            "Contributes: ISM's domain-control family (SPF/DKIM/DMARC) requires "
            "organisations to know and manage their domains and subdomains, "
            "and protective DNS blocks resolution to known malicious names — "
            "the inventory discipline that prevents dangling records."
        ),
        "ism": ["ism-0574", "ism-1540", "ism-1782"],
    },
    "wstg-conf-09": {
        "basis": (
            "Cloud storage access-control configuration, signed URLs and "
            "object lifecycle. Contributes: ISM requires outsourced cloud "
            "services to be registered with the sensitivity of data involved "
            "and to undergo security control assessments, which covers the "
            "access-control posture of cloud storage services."
        ),
        "ism": ["ism-1638", "ism-1570"],
    },
    "wstg-conf-10": {
        "basis": (
            "Reviewing Content-Security-Policy for misconfigurations. "
            "Contributes: ISM requires web server software to specify "
            "Content-Security-Policy as part of its security header "
            "configuration."
        ),
        "ism": ["ism-1424"],
    },
    "wstg-conf-11": {
        "basis": (
            "Inconsistent path normalisation across application, proxy, cache, "
            "CDN and WAF components. Path-confusion is a component-behaviour "
            "technique ISM does not address; no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-conf-12": {
        "basis": (
            "Improperly configured browser security headers and unpinned "
            "third-party scripts. Contributes: ISM mandates the core security "
            "headers on web server software and requires web browsers and "
            "extensions to be current and vendor-supported."
        ),
        "ism": ["ism-1424", "ism-1467"],
    },
    "wstg-conf-13": {
        "basis": (
            "Client-manipulable feature flags controlling security "
            "functionality, and fail-safe behaviour. Contributes: ISM change "
            "and configuration management plans govern how configuration "
            "changes are authorised, tracked and rolled back, and require "
            "development, testing, staging and production environments to be "
            "segregated so flag-driven code paths are controlled."
        ),
        "ism": ["ism-0912", "ism-0400"],
    },
    "wstg-conf-14": {
        "basis": (
            "Web cache poisoning via unkeyed request inputs. Cache-keying "
            "behaviour is a web-layer technique ISM does not address; no "
            "genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- Identity Management (5) ----
    "wstg-idnt-01": {
        "basis": (
            "Role definitions, granularity and role-switching. Contributes: "
            "ISM enforces need-to-know and minimum privileges for data "
            "access, requires privileged-access requests to be validated, and "
            "records the level of access granted to each user."
        ),
        "ism": ["ism-1268", "ism-1507", "ism-0407"],
    },
    "wstg-idnt-02": {
        "basis": (
            "User registration process and identity requirements. "
            "Contributes: ISM requires users to provide sufficient evidence to "
            "verify their identity when first requesting credentials and "
            "requires users granted access to be uniquely identifiable."
        ),
        "ism": ["ism-1593", "ism-0414"],
    },
    "wstg-idnt-03": {
        "basis": (
            "Account provisioning: which accounts may provision others. "
            "Contributes: ISM requires a secure record of who authorised each "
            "user's access and the level granted, and validation of privileged "
            "access requests — the governance wrapper around provisioning."
        ),
        "ism": ["ism-0407", "ism-1507"],
    },
    "wstg-idnt-04": {
        "basis": (
            "Account enumeration via response analysis and look-alike "
            "identifiers. ISM does not address response-based enumeration or "
            "identifier normalisation in applications; no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-idnt-05": {
        "basis": (
            "Email address verification flows and account binding. "
            "Contributes: ISM requires identity evidence before credential "
            "issuance/reset and prohibits email as an out-of-band "
            "authentication channel, both bearing directly on email-based "
            "verification and account-recovery design."
        ),
        "ism": ["ism-1593", "ism-2077"],
    },

    # ---- Authentication (13) ----
    "wstg-athn-01": {
        "basis": (
            "Default and weak/predictable account credentials. Contributes: "
            "ISM requires software to ship without default credentials (created "
            "on first install by the organisation), default OS accounts to be "
            "changed, and user-account credentials to be randomly generated."
        ),
        "ism": ["ism-2044", "ism-0383", "ism-1227"],
    },
    "wstg-athn-02": {
        "basis": (
            "Lockout mechanism resistance to brute-force guessing. "
            "Contributes: ISM requires fixed or risk-based lockout mechanisms "
            "aligned to a maximum of five failed logon attempts."
        ),
        "ism": ["ism-1403"],
    },
    "wstg-athn-03": {
        "basis": (
            "Authentication bypass: authentication applied across all "
            "services. Contributes: ISM requires MFA for online services and "
            "system users, demands that authentication protocols not "
            "supporting MFA be disabled, and defines the single-factor "
            "fallback where MFA is unsupported — the completeness of "
            "authentication coverage this test checks."
        ),
        "ism": ["ism-1504", "ism-1919", "ism-0417"],
    },
    "wstg-athn-04": {
        "basis": (
            "Remember-password/remember-me functionality and session "
            "security. Contributes: ISM requires web application sessions to "
            "be centrally managed server-side and session cookies to carry "
            "the secure cookie flags, so persisted 'remembered' sessions "
            "remain server-controlled."
        ),
        "ism": ["ism-2066", "ism-2063"],
    },
    "wstg-athn-05": {
        "basis": (
            "Sensitive information retained in browser cache and accessible "
            "without authorisation. Contributes: ISM limits client-side "
            "caching of credentials (cached credentials restricted to one "
            "previous logon), the closest control to browser-stored "
            "authentication state."
        ),
        "ism": ["ism-1749"],
    },
    "wstg-athn-06": {
        "basis": (
            "Resistance to dictionary brute force via password length, "
            "complexity, reuse and aging. Contributes: ISM mandates minimum "
            "password lengths per classification and MFA usage, forbids "
            "predictable passphrases built from categorised/public material, "
            "and requires credentials to be randomly generated."
        ),
        "ism": ["ism-0421", "ism-1558", "ism-1227"],
    },
    "wstg-athn-07": {
        "basis": (
            "Security questions as an authentication or recovery factor. "
            "Contributes: ISM explicitly prohibits security questions for "
            "authentication purposes, aligning with the test's concern about "
            "guessable, OSINT-derivable answers."
        ),
        "ism": ["ism-2076"],
    },
    "wstg-athn-08": {
        "basis": (
            "Password change/reset flows that allow account compromise. "
            "Contributes: ISM requires software to force re-authentication "
            "when credentials change and requires active sessions and tokens "
            "to be revoked when credentials are reset or re-enrolled."
        ),
        "ism": ["ism-2049", "ism-2148"],
    },
    "wstg-athn-09": {
        "basis": (
            "Weaker authentication on alternative channels. Contributes: ISM "
            "requires non-MFA authentication protocols to be disabled where "
            "MFA is in use and MFA for online services to be phishing-"
            "resistant, eliminating weaker side channels."
        ),
        "ism": ["ism-1919", "ism-1872"],
    },
    "wstg-athn-10": {
        "basis": (
            "MFA implementation robustness and bypass. Contributes: ISM "
            "requires MFA for human users of online services using distinct "
            "factor types, phishing-resistant MFA for online services, and "
            "prevents self-enrolment of MFA from untrustworthy devices."
        ),
        "ism": ["ism-1504", "ism-1401", "ism-1872"],
    },
    "wstg-athn-11": {
        "basis": (
            "SAML assertion signature validation, conditions and replay. "
            "Contributes: ISM requires digital signatures processed by "
            "software to be validated against a certificate trust chain and "
            "revocation status, and SSO-supporting web applications to equally "
            "support single logout."
        ),
        "ism": ["ism-2050", "ism-2067"],
    },
    "wstg-athn-12": {
        "basis": (
            "Passkeys/WebAuthn challenge-origin-RP ID verification and "
            "fallback paths. Contributes: ISM requires phishing-resistant MFA "
            "and authentication artefacts (tokens, credentials) to be "
            "cryptographically bound to the issuing device — the property "
            "passkey registrations are meant to provide."
        ),
        "ism": ["ism-1682", "ism-2147"],
    },
    "wstg-athn-13": {
        "basis": (
            "OpenID Connect relying-party issuer validation, identity binding "
            "and account linking. Contributes: ISM requires identity evidence "
            "when credentials are first issued and restricts consent to "
            "third-party applications to authorised administrators, covering "
            "identity-binding and authorisation-server trust decisions."
        ),
        "ism": ["ism-1593", "ism-2137"],
    },

    # ---- Authorization (5) ----
    "wstg-athz-01": {
        "basis": (
            "Directory traversal and file inclusion. Contributes: ISM input "
            "validation/sanitisation requirements cover path inputs, and "
            "server-application accounts are required to have limited "
            "filesystem access to contain traversal impact."
        ),
        "ism": ["ism-1240", "ism-1250"],
    },
    "wstg-athz-02": {
        "basis": (
            "Bypassing the authorisation schema (horizontal/vertical access). "
            "Contributes: ISM enforces need-to-know and minimum privileges "
            "for data access and maintains a secure record of the access "
            "level authorised for each user."
        ),
        "ism": ["ism-1268", "ism-0407"],
    },
    "wstg-athz-03": {
        "basis": (
            "Privilege escalation. Contributes: ISM requires privileged-access "
            "requests to be validated, restricts privileged accounts from "
            "internet/email/web services, and mandates Secure Admin "
            "Workstations for administrative activities — controls that make "
            "escalated privilege unusable."
        ),
        "ism": ["ism-1507", "ism-1175", "ism-1898"],
    },
    "wstg-athz-04": {
        "basis": (
            "Insecure direct object references. Contributes: ISM requires "
            "need-to-know enforcement for object/data access via minimum "
            "privileges, database views, roles and tokenisation, plus a "
            "recorded authorisation level per user."
        ),
        "ism": ["ism-1268", "ism-0407"],
    },
    "wstg-athz-05": {
        "basis": (
            "OAuth2 implementation weaknesses. Contributes: ISM governs "
            "third-party OAuth application consent (administrator-only "
            "granting, six-monthly consent review), logging of consent "
            "grants/token issuance/use, and disabling of the device-code flow "
            "unless required."
        ),
        "ism": ["ism-2137", "ism-2138", "ism-2140"],
    },

    # ---- Session Management (11) ----
    "wstg-sess-01": {
        "basis": (
            "Session token randomness and forgeability. Contributes: ISM "
            "requires web application session cookies to contain only "
            "digitally signed opaque bearer tokens, or non-sequential random "
            "identifiers with at least 128 bits of entropy, with sessions "
            "centrally managed server-side."
        ),
        "ism": ["ism-2064", "ism-2065", "ism-2066"],
    },
    "wstg-sess-02": {
        "basis": (
            "Cookie security attributes. Contributes: ISM requires web "
            "application session cookies to set HttpOnly, Secure and SameSite "
            "flags by default where supported."
        ),
        "ism": ["ism-2063"],
    },
    "wstg-sess-03": {
        "basis": (
            "Session fixation via forced cookies. Contributes: ISM's "
            "server-side session management and revocation of active sessions "
            "when credentials change prevent pre-authentication tokens from "
            "surviving authentication."
        ),
        "ism": ["ism-2066", "ism-2148"],
    },
    "wstg-sess-04": {
        "basis": (
            "Exposed session variables (encryption, caching, channel). "
            "Contributes: ISM requires sessions to be centrally managed "
            "server-side with client-held cookies carrying only opaque bearer "
            "tokens, so session state is not exposed or cached client-side."
        ),
        "ism": ["ism-2066", "ism-2064"],
    },
    "wstg-sess-05": {
        "basis": (
            "Cross-site request forgery. Contributes: ISM requires web "
            "application session cookies to set the SameSite flag by default, "
            "the primary browser-side CSRF defence."
        ),
        "ism": ["ism-2063"],
    },
    "wstg-sess-06": {
        "basis": (
            "Logout functionality and server-side session termination. "
            "Contributes: ISM requires sessions to be centrally managed "
            "server-side, active sessions/refresh tokens to be revoked on "
            "credential change or compromise, and SSO-supporting applications "
            "to equally support single logout."
        ),
        "ism": ["ism-2066", "ism-2148", "ism-2067"],
    },
    "wstg-sess-07": {
        "basis": (
            "Idle and absolute session timeout. Contributes: ISM requires "
            "session locks after a maximum of 15 minutes of inactivity or 12 "
            "hours of overall session time, and daily termination of "
            "interactive sessions."
        ),
        "ism": ["ism-0428", "ism-0853"],
    },
    "wstg-sess-08": {
        "basis": (
            "Session puzzling via manipulation of session variables. "
            "Contributes: ISM's requirement that sessions be centrally "
            "managed server-side with client tokens limited to opaque signed "
            "bearer tokens removes client influence over session variable "
            "flow."
        ),
        "ism": ["ism-2066", "ism-2064"],
    },
    "wstg-sess-09": {
        "basis": (
            "Session hijacking of vulnerable cookies. Contributes: ISM "
            "requires authentication tokens and session cookies to be "
            "cryptographically bound to the device of issue and web content "
            "to be served only over HTTPS."
        ),
        "ism": ["ism-2147", "ism-1552"],
    },
    "wstg-sess-10": {
        "basis": (
            "JWT exposure of sensitive information and tamperability. "
            "Contributes: ISM requires session cookies to contain only "
            "digitally signed opaque bearer tokens (or high-entropy random "
            "identifiers if unsigned), directly addressing signed-token "
            "design and data minimisation in tokens."
        ),
        "ism": ["ism-2064", "ism-2065"],
    },
    "wstg-sess-11": {
        "basis": (
            "Handling of multiple concurrent sessions per account. "
            "Contributes: ISM's server-side session management and revocation "
            "of active sessions on credential change, compliance failure or "
            "high-risk sign-in activity provide the mechanism for enforcing "
            "concurrent-session policy."
        ),
        "ism": ["ism-2066", "ism-2148"],
    },

    # ---- Injection (25) ----
    "wstg-injt-01": {
        "basis": (
            "SQL injection. Contributes: ISM requires validation and "
            "sanitisation of all internet-received input, documented and "
            "tested input-validation rules, and central logging of all "
            "database queries and resulting error messages."
        ),
        "ism": ["ism-1240", "ism-2057", "ism-1536"],
    },
    "wstg-injt-02": {
        "basis": (
            "NoSQL injection. Contributes: ISM's input validation/sanitisation "
            "requirements (including documented, tested validation rules) "
            "apply to NoSQL query operators and server-side script injection."
        ),
        "ism": ["ism-1240", "ism-2057"],
    },
    "wstg-injt-03": {
        "basis": (
            "LDAP injection. Contributes: ISM input validation/sanitisation "
            "requirements cover directory-service query inputs."
        ),
        "ism": ["ism-1240", "ism-2057"],
    },
    "wstg-injt-04": {
        "basis": (
            "XPath injection. Contributes: ISM input validation/sanitisation "
            "requirements cover XML-path query inputs."
        ),
        "ism": ["ism-1240", "ism-2057"],
    },
    "wstg-injt-05": {
        "basis": (
            "Code injection. Contributes: ISM requires validation/sanitisation "
            "of input and output encoding on all web application output, the "
            "combined controls that neutralise injected code."
        ),
        "ism": ["ism-1240", "ism-1241"],
    },
    "wstg-injt-06": {
        "basis": (
            "Command injection. Contributes: ISM input validation/sanitisation "
            "and documented, tested validation rules apply to OS-command "
            "inputs."
        ),
        "ism": ["ism-1240", "ism-2057"],
    },
    "wstg-injt-07": {
        "basis": (
            "Server-side template injection. Contributes: ISM input "
            "validation/sanitisation and web application output encoding "
            "govern template-engine input handling."
        ),
        "ism": ["ism-1240", "ism-1241"],
    },
    "wstg-injt-08": {
        "basis": (
            "SSI injection. Contributes: ISM input validation/sanitisation and "
            "output encoding requirements cover server-side include inputs."
        ),
        "ism": ["ism-1240", "ism-1241"],
    },
    "wstg-injt-09": {
        "basis": (
            "Format string injection. Contributes: ISM input "
            "validation/sanitisation requirements cover user-controlled format "
            "specifiers."
        ),
        "ism": ["ism-1240", "ism-1241"],
    },
    "wstg-injt-10": {
        "basis": (
            "XML injection. Contributes: ISM requires validation/sanitisation "
            "of input and validation of serialised inputs before "
            "deserialisation, covering XML parsing of untrusted content."
        ),
        "ism": ["ism-1240", "ism-2058"],
    },
    "wstg-injt-11": {
        "basis": (
            "JSON parser differentials across components. Contributes: ISM "
            "requires input validation rules to be documented, implemented "
            "and tested with negative cases, the discipline that surfaces "
            "parser-disagreement bypasses."
        ),
        "ism": ["ism-1240", "ism-2057"],
    },
    "wstg-injt-12": {
        "basis": (
            "CSV injection in export features. Contributes: ISM input "
            "validation/sanitisation and output encoding cover untrusted "
            "values rendered into spreadsheet exports."
        ),
        "ism": ["ism-1240", "ism-1241"],
    },
    "wstg-injt-13": {
        "basis": (
            "Insecure deserialization. Contributes: ISM explicitly requires "
            "data sources and serialised data inputs to be validated before "
            "being deserialised."
        ),
        "ism": ["ism-2058"],
    },
    "wstg-injt-14": {
        "basis": (
            "Server-side document rendering injection. Contributes: ISM input "
            "validation/sanitisation and output encoding cover user-supplied "
            "content rendered into documents/images, and file upload "
            "restrictions apply where documents are uploaded."
        ),
        "ism": ["ism-1240", "ism-1241", "ism-2059"],
    },
    "wstg-injt-15": {
        "basis": (
            "Prototype pollution via recursive merge/clone of user-controlled "
            "properties. Contributes: ISM's validation/sanitisation of "
            "internet-received input is the governing control for "
            "user-controlled object properties reaching merge routines."
        ),
        "ism": ["ism-1240", "ism-2057"],
    },
    "wstg-injt-16": {
        "basis": (
            "Mass assignment of unintended object fields. Contributes: ISM "
            "input validation/sanitisation plus need-to-know object access "
            "controls govern which client-supplied properties may modify "
            "objects."
        ),
        "ism": ["ism-1240", "ism-1268"],
    },
    "wstg-injt-17": {
        "basis": (
            "Unicode normalisation/case-mapping bypass of filters. "
            "Contributes: ISM requires input-validation rules to be "
            "documented, implemented and tested including negative cases, "
            "which covers transformation-order bypasses."
        ),
        "ism": ["ism-1240", "ism-2057"],
    },
    "wstg-injt-18": {
        "basis": (
            "HTTP parameter pollution. Contributes: ISM input "
            "validation/sanitisation and documented, tested validation rules "
            "govern duplicate-parameter handling."
        ),
        "ism": ["ism-1240", "ism-2057"],
    },
    "wstg-injt-19": {
        "basis": (
            "HTTP response splitting via CR/LF in headers. Contributes: ISM "
            "output encoding on web application output is the control that "
            "neutralises header-injection payloads."
        ),
        "ism": ["ism-1241", "ism-1240"],
    },
    "wstg-injt-20": {
        "basis": (
            "HTTP request smuggling (front/back-end desynchronisation). "
            "Protocol-layer desynchronisation is not addressed by ISM; no "
            "genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-injt-21": {
        "basis": (
            "Host header injection bypassing security controls. Host-header "
            "parsing behaviour is not addressed by ISM; no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-injt-22": {
        "basis": (
            "IMAP/SMTP injection. Contributes: ISM input "
            "validation/sanitisation requirements cover mail-protocol command "
            "injection inputs."
        ),
        "ism": ["ism-1240", "ism-2057"],
    },
    "wstg-injt-23": {
        "basis": (
            "Server-side request forgery. Contributes: ISM requires "
            "validation/sanitisation of URL inputs and network access controls "
            "that limit traffic flows within and between network segments, "
            "containing SSRF reach into internal services."
        ),
        "ism": ["ism-1240", "ism-1182"],
    },
    "wstg-injt-24": {
        "basis": (
            "Server-side URL redirect/forward. Contributes: ISM input "
            "validation/sanitisation and output encoding govern "
            "attacker-influenced redirect targets."
        ),
        "ism": ["ism-1240", "ism-1241"],
    },
    "wstg-injt-25": {
        "basis": (
            "Regular expression denial of service. ReDoS via regex "
            "complexity is not addressed by ISM (its rate-limiting controls "
            "are AI-inference specific); no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- Error Handling (1) ----
    "wstg-errh-01": {
        "basis": (
            "Improper error handling exposing sensitive information or "
            "failing open. Contributes: ISM requires software to disclose as "
            "little database-structure error information as possible and to "
            "centrally log security-relevant usage, error messages and "
            "crashes."
        ),
        "ism": ["ism-1278", "ism-1911", "ism-1536"],
    },

    # ---- Weak Cryptography (4) ----
    "wstg-cryp-01": {
        "basis": (
            "Weak TLS configuration and certificates. Contributes: ISM "
            "requires the latest TLS version only, AES-GCM for TLS encryption "
            "and perfect forward secrecy via ephemeral key exchange."
        ),
        "ism": ["ism-1139", "ism-1369", "ism-1453"],
    },
    "wstg-cryp-02": {
        "basis": (
            "Padding-oracle attacks on encrypted messages. Contributes: ISM "
            "requires authenticated-encryption ciphers (AES-GCM) for TLS and "
            "prohibits anonymous key exchange, removing the padding and "
            "oracle surfaces this test exploits."
        ),
        "ism": ["ism-1369", "ism-1373"],
    },
    "wstg-cryp-03": {
        "basis": (
            "Sensitive information sent over unencrypted channels. "
            "Contributes: ISM requires all web application content to be "
            "offered exclusively over HTTPS, database-to-web-server traffic to "
            "be encrypted with approved cryptography, and data on media to be "
            "encrypted."
        ),
        "ism": ["ism-1552", "ism-1277", "ism-1059"],
    },
    "wstg-cryp-04": {
        "basis": (
            "Weak cryptographic primitives and signature verification. "
            "Contributes: ISM mandates approved algorithms (AES-128/192/256, "
            "SHA-2 output sizes) and salted/hashed/stretched storage of "
            "credentials."
        ),
        "ism": ["ism-1769", "ism-1766", "ism-1402"],
    },

    # ---- Business Logic (11) ----
    "wstg-busl-01": {
        "basis": (
            "Business logic data validation on the backend. Contributes: ISM "
            "requires validation/sanitisation of all input and documented, "
            "tested validation rules — including re-validation server-side — "
            "and output encoding."
        ),
        "ism": ["ism-1240", "ism-2057", "ism-1241"],
    },
    "wstg-busl-02": {
        "basis": (
            "Forging requests to guessable/predictable hidden functionality. "
            "Contributes: ISM's documented, tested input-validation rules and "
            "server-side re-validation of restricted fields address "
            "workflow-bypassing forged requests."
        ),
        "ism": ["ism-1240", "ism-2057"],
    },
    "wstg-busl-03": {
        "basis": (
            "Integrity of data values handled by each component. "
            "Contributes: ISM requires digital signatures/checksums on files "
            "imported or exported via gateways to be validated, and database "
            "access or modification of important content to be centrally "
            "logged."
        ),
        "ism": ["ism-0677", "ism-1537"],
    },
    "wstg-busl-04": {
        "basis": (
            "Process timing and time-dependent business logic. ISM does not "
            "address time-of-check/time-of-use or timing-based business "
            "logic; no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-busl-05": {
        "basis": (
            "Limits on the number of times a function can be used. ISM has no "
            "general function-usage-limit control (its rate-limiting control "
            "is AI-inference specific); no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-busl-06": {
        "basis": (
            "Circumvention of intended workflow ordering. Business-workflow "
            "sequencing is outside ISM's scope; no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-busl-07": {
        "basis": (
            "Defences against application misuse. Contributes: ISM requires "
            "application control on internet-facing and other servers, "
            "restriction of file uploads with malicious-content scanning, and "
            "central logging of security-relevant software usage — the "
            "defensive stack against aggressive input."
        ),
        "ism": ["ism-1490", "ism-1656", "ism-2059"],
    },
    "wstg-busl-08": {
        "basis": (
            "Upload of unexpected file types. Contributes: ISM requires file "
            "uploads/input to be restricted to specific file types with "
            "malicious-content scanning before access, execution or storage."
        ),
        "ism": ["ism-2059"],
    },
    "wstg-busl-09": {
        "basis": (
            "Upload of malicious files. Contributes: ISM requires file-type "
            "restriction and malicious-content scanning on uploads, plus a "
            "defined response (isolation, scanning, removal) when malicious "
            "code is detected."
        ),
        "ism": ["ism-2059", "ism-0917"],
    },
    "wstg-busl-10": {
        "basis": (
            "Payment functionality robustness and concurrency. Contributes: "
            "ISM's only payment-adjacent control requires personnel handling "
            "banking details and payment requests to be advised of business "
            "email compromise, and documented/tested input-validation rules "
            "govern payment-form inputs; ISM does not govern e-commerce "
            "transaction logic itself."
        ),
        "ism": ["ism-1740", "ism-2057"],
    },
    "wstg-busl-11": {
        "basis": (
            "Denial of inventory via reservation abuse. Inventory/stock "
            "business logic is outside ISM's scope; no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },

    # ---- Client-side (20) ----
    "wstg-clnt-01": {
        "basis": (
            "Cross-site scripting (reflected, stored, DOM). Contributes: ISM "
            "requires output encoding on all web application output, "
            "validation/sanitisation of input, and mitigation of the OWASP "
            "Top 10 (which includes XSS) in web application development."
        ),
        "ism": ["ism-1241", "ism-1240", "ism-1850"],
    },
    "wstg-clnt-02": {
        "basis": (
            "JavaScript execution injection points. Contributes: ISM output "
            "encoding and input validation/sanitisation are the controls that "
            "stop attacker script reaching execution sinks."
        ),
        "ism": ["ism-1241", "ism-1240"],
    },
    "wstg-clnt-03": {
        "basis": (
            "HTML injection. Contributes: ISM output encoding on web "
            "application output neutralises injected markup."
        ),
        "ism": ["ism-1241", "ism-1240"],
    },
    "wstg-clnt-04": {
        "basis": (
            "Client-side URL redirect. Contributes: ISM output encoding and "
            "input validation/sanitisation govern URL/path values rendered "
            "into client-side redirect logic."
        ),
        "ism": ["ism-1241", "ism-1240"],
    },
    "wstg-clnt-05": {
        "basis": (
            "CSS injection. Contributes: ISM output encoding on web "
            "application output covers CSS-context output."
        ),
        "ism": ["ism-1241", "ism-1240"],
    },
    "wstg-clnt-06": {
        "basis": (
            "Client-side resource manipulation. Contributes: ISM input "
            "validation/sanitisation and output encoding cover weakly "
            "validated resource-name inputs."
        ),
        "ism": ["ism-1241", "ism-1240"],
    },
    "wstg-clnt-07": {
        "basis": (
            "CORS configuration security. Cross-origin resource sharing "
            "policy is not addressed by ISM; no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-clnt-08": {
        "basis": (
            "Clickjacking. Contributes: ISM requires web server software to "
            "specify X-Frame-Options, the direct clickjacking defence."
        ),
        "ism": ["ism-1424"],
    },
    "wstg-clnt-09": {
        "basis": (
            "WebSockets handshake/frame authentication and authorisation. "
            "Contributes: ISM's general user-identification and MFA-for-online-"
            "services requirements apply to WebSocket channels just as to "
            "HTTP."
        ),
        "ism": ["ism-0414", "ism-1504"],
    },
    "wstg-clnt-10": {
        "basis": (
            "Web messaging origin validation and input handling. Contributes: "
            "ISM input validation/sanitisation and output encoding govern "
            "postMessage payload handling."
        ),
        "ism": ["ism-1240", "ism-1241"],
    },
    "wstg-clnt-11": {
        "basis": (
            "Sensitive data in browser storage. Contributes: ISM requires web "
            "application sessions to be centrally managed server-side with "
            "client-held tokens limited to opaque bearer tokens, so "
            "sensitive session state is not placed in client-side storage."
        ),
        "ism": ["ism-2066", "ism-2064"],
    },
    "wstg-clnt-12": {
        "basis": (
            "Cross-site script inclusion leaking sensitive data. Contributes: "
            "ISM's opaque-bearer-token and server-side-session requirements "
            "keep sensitive data out of client-readable script-accessible "
            "responses."
        ),
        "ism": ["ism-2064", "ism-2066"],
    },
    "wstg-clnt-13": {
        "basis": (
            "Reverse tabnabbing via window.opener. Browser tab-opener "
            "behaviour is not addressed by ISM; no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-clnt-14": {
        "basis": (
            "Client-side template injection. Contributes: ISM output encoding "
            "and input validation/sanitisation govern user input reaching "
            "client-side template engines."
        ),
        "ism": ["ism-1241", "ism-1240"],
    },
    "wstg-clnt-15": {
        "basis": (
            "DOM clobbering of global references. Contributes: ISM output "
            "encoding and input validation/sanitisation govern user-supplied "
            "HTML attributes reaching sensitive operations."
        ),
        "ism": ["ism-1241", "ism-1240"],
    },
    "wstg-clnt-16": {
        "basis": (
            "Cross-site leaks via browser side channels. Browser side-channel "
            "behaviour is not addressed by ISM; no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-clnt-17": {
        "basis": (
            "Client-side path traversal. Contributes: ISM input "
            "validation/sanitisation and output encoding govern inputs that "
            "reach client-side request paths."
        ),
        "ism": ["ism-1240", "ism-1241"],
    },
    "wstg-clnt-18": {
        "basis": (
            "Service worker registration, scope and cache handling. Service "
            "workers are a browser-specific mechanism ISM does not address; "
            "no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-clnt-19": {
        "basis": (
            "DNS rebinding to internal services. Contributes: ISM network "
            "segmentation and network access controls limit internal-service "
            "reachability, and need-to-know authorisation protects internal "
            "resources from unauthorised browser-originated access."
        ),
        "ism": ["ism-1181", "ism-1182", "ism-1268"],
    },
    "wstg-clnt-20": {
        "basis": (
            "Server-sent events stream authentication. Contributes: ISM's "
            "user-identification and MFA-for-online-services requirements "
            "apply to streaming channels."
        ),
        "ism": ["ism-0414", "ism-1504"],
    },

    # ---- API Testing (10) ----
    "wstg-apit-01": {
        "basis": (
            "API reconnaissance to enumerate endpoints and parameters. "
            "Contributes: ISM requires the OWASP API Security Top 10 to be "
            "mitigated in web API development and internet-accessible "
            "data-modifying API calls to be centrally logged — the "
            "visibility/design posture that shapes what a reconnaissance test "
            "finds."
        ),
        "ism": ["ism-1851", "ism-1910"],
    },
    "wstg-apit-02": {
        "basis": (
            "API broken object-level authorization. Contributes: ISM requires "
            "authentication and authorisation of clients for "
            "internet-accessible APIs accessing non-public data or modifying "
            "data, and need-to-know/minimum-privilege enforcement for data "
            "objects."
        ),
        "ism": ["ism-1817", "ism-1818", "ism-1268"],
    },
    "wstg-apit-03": {
        "basis": (
            "Excessive data exposure in API responses. Contributes: ISM "
            "requires internet-accessible APIs returning non-public data to "
            "authenticate/authorise clients, need-to-know data minimisation "
            "(views, roles, tokenisation) for stored data, and central logging "
            "of such API calls."
        ),
        "ism": ["ism-1817", "ism-1268", "ism-1910"],
    },
    "wstg-apit-04": {
        "basis": (
            "API broken function-level authorization. Contributes: ISM "
            "requires authentication and authorisation of clients for "
            "data-modifying APIs (internet-facing and otherwise) and "
            "validation of privileged-access requests."
        ),
        "ism": ["ism-1818", "ism-2013", "ism-1507"],
    },
    "wstg-apit-05": {
        "basis": (
            "API authentication mechanisms: key scope/rotation, token "
            "revocation, OAuth scope enforcement, CSRF and rate limiting. "
            "Contributes: ISM requires API client authentication/authorisation, "
            "revocation of tokens on credential change or compromise, and "
            "account lockout against automated abuse."
        ),
        "ism": ["ism-1818", "ism-2148", "ism-1403"],
    },
    "wstg-apit-06": {
        "basis": (
            "API rate limiting and resource consumption bounds. Contributes: "
            "ISM's closest control is the user-account lockout requirement "
            "against automated attempts; ISM has no general API rate-limiting "
            "control (its explicit rate-limiting control is AI-inference "
            "specific)."
        ),
        "ism": ["ism-1403"],
    },
    "wstg-apit-07": {
        "basis": (
            "API mass assignment of privileged/internal properties. "
            "Contributes: ISM input validation/sanitisation, documented/tested "
            "validation rules and need-to-know object access control govern "
            "client-supplied object properties."
        ),
        "ism": ["ism-1240", "ism-1268", "ism-2057"],
    },
    "wstg-apit-08": {
        "basis": (
            "GraphQL configuration, input validation and access control. "
            "Contributes: ISM requires the OWASP API Security Top 10 to be "
            "mitigated in web API development, input validation/sanitisation, "
            "and client authentication/authorisation for internet-accessible "
            "APIs."
        ),
        "ism": ["ism-1851", "ism-1240", "ism-1818"],
    },
    "wstg-apit-09": {
        "basis": (
            "Inbound webhook sender authentication, tenant binding and replay "
            "handling. Contributes: ISM requires authentication/authorisation "
            "of API clients and validation of digital signatures processed by "
            "software against a certificate trust chain and revocation status."
        ),
        "ism": ["ism-1817", "ism-2050"],
    },
    "wstg-apit-10": {
        "basis": (
            "gRPC endpoint discovery, reflection exposure and per-method "
            "authorisation. Contributes: ISM requires the OWASP API Security "
            "Top 10 to be mitigated in web API development, input "
            "validation/sanitisation, and client authentication/authorisation "
            "for internet-accessible data-modifying APIs."
        ),
        "ism": ["ism-1851", "ism-1818", "ism-1240"],
    },

    # ---- WebAssembly Testing (6) ----
    "wstg-wasm-01": {
        "basis": (
            "WebAssembly reconnaissance (modules, toolchains, debug "
            "artefacts). Client-side module discovery is outside ISM's scope; "
            "no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
    "wstg-wasm-02": {
        "basis": (
            "Static analysis of WebAssembly modules. Contributes: ISM "
            "requires comprehensive vulnerability testing of software and "
            "testing of software artefacts with SAST/DAST/SCA, the discipline "
            "of inspecting compiled code for weaknesses."
        ),
        "ism": ["ism-0402", "ism-2028"],
    },
    "wstg-wasm-03": {
        "basis": (
            "Dynamic analysis of WebAssembly at runtime. Contributes: ISM "
            "requires DAST-style vulnerability testing of software and unit/"
            "integration testing covering negative use cases."
        ),
        "ism": ["ism-0402", "ism-2062"],
    },
    "wstg-wasm-04": {
        "basis": (
            "WebAssembly memory corruption (overflows, UAF, format strings). "
            "Contributes: ISM requires comprehensive vulnerability testing "
            "(SAST/DAST/SCA) of software and use of robust web application "
            "frameworks, the practical controls that surface and mitigate "
            "memory-safety defects."
        ),
        "ism": ["ism-0402", "ism-2028", "ism-1239"],
    },
    "wstg-wasm-05": {
        "basis": (
            "WASI host-boundary misconfigurations, CSP, least-privilege "
            "mounts and SSRF. Contributes: ISM requires web server software "
            "to specify CSP, input validation/sanitisation across the "
            "JS/Wasm boundary, and network access controls limiting outbound "
            "flow for server-side deployments."
        ),
        "ism": ["ism-1424", "ism-1240", "ism-1182"],
    },
    "wstg-wasm-06": {
        "basis": (
            "WebAssembly resource exhaustion and concurrency. ISM does not "
            "address Wasm runtime metering, memory growth bounds or shared-"
            "memory concurrency; no genuine anchor."
        ),
        "no_direct_ism_anchor": True,
        "ism": [],
    },
}


def verify_crosswalk_against_catalog(ism_ids):
    """Assert every ISM id referenced in the crosswalk exists in the supplied
    catalogue.

    ism_ids is an iterable of real ISM control ids from
    oscal/ism.catalog.oscal.json (numeric ids of the form ism-XXXX and
    principle ids of the form ism-principle-XX-XX). Call this in a
    generator/runner so a stale or typo'd ISM control fails loudly instead of
    shipping a dangling link.

    Also checks internal consistency: no-anchor entries carry no ISM ids and
    anchored entries carry at least one.

    Returns a list of problems (empty if all resolve).
    """
    have = set(ism_ids)
    problems = []
    for wstg_id, entry in WSTG_ISM_CROSSWALK.items():
        anchor = entry.get("no_direct_ism_anchor", False)
        refs = entry.get("ism", [])
        missing = [cid for cid in refs if cid not in have]
        if missing:
            problems.append(f"{wstg_id}: ism ids not in catalogue: {missing}")
        if anchor and refs:
            problems.append(f"{wstg_id}: flagged no_direct_ism_anchor but lists ISM ids {refs}")
        if not anchor and not refs:
            problems.append(f"{wstg_id}: no ISM ids and no no_direct_ism_anchor flag")
    return problems
