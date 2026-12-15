"""data/aws_ism_crosswalk.py — analyst crosswalk mapping every CIS Amazon Web
Services Foundations Benchmark v7.1.0 control (oscal/aws-hardening.catalog
.oscal.json, 94 controls) to real Australian Signals Directorate ISM controls
(oscal/ism.catalog.oscal.json).

This is an ANALYST-MAINTAINED crosswalk, NOT a regulator-endorsed mapping and
NOT a compliance equivalence claim. Each link asserts only that the referenced
ISM control *contributes to* / *overlaps with* the practical cyber-security
management the CIS-AWS control enforces; nothing here claims an ISM control
"satisfies" a CIS-AWS control or vice versa. CIS benchmarks (CIS, licensed
Apache-2.0 via the Prowler encoding) are vendor-neutral hardening baselines; the
ISM (ASD, CC-BY-4.0) is a government cyber-security manual. Their subject matter
overlaps broadly at the security-objective level but the two are expressed in
different vocabularies (CIS: AWS-native mechanisms; ISM: outcome statements),
so every mapping below was chosen by READING the actual ISM statement prose and
matching it to the CIS-AWS control's security objective — never by string
matching AWS terms into the ISM.

Matching discipline: every ISM control id below was selected by reading the
'parts' statement prose of candidate ISM controls and matching it to the
CIS-AWS control's objective. Every ism id literally exists in the catalogue
(numeric ids of the form ism-XXXX); ids were never invented and are cited as
identifiers only. ISM prose is paraphrased (on ISM topic match), never copied;
CIS titles are summarised. AWS-native mechanism controls whose objective has no
genuine ISM counterpart (e.g. AWS Organizations structural guardrails, CloudShell
access restriction) are mapped to the sentinel 'no_direct_ism_anchor' with an
empty ism list and a basis that says exactly why.

Each entry: {cis-aws control id: {'basis': why (analyst, paraphrased),
'ism': [ids]}}. For 'no_direct_ism_anchor' entries, ism is [] and basis says
why no ISM control contributes.
"""

AWS_ISM_CROSSWALK = {
    # ==================== Section 2: Identity and Access Management ====================
    "cis-2.1.1": {
        "basis": (
            "Centralising root-level access in AWS Organizations is a structural "
            "hardening measure for the management plane. The most closely "
            "contributing ISM objective is restricting the exposure of privileged "
            "authentication in general: privileged user access is authenticated with "
            "multi-factor authentication and privileged accounts are prohibited from "
            "logging on to unprivileged environments."
        ),
        "ism": ["ism-1173", "ism-1689"],
    },
    "cis-2.1.2": {
        "basis": (
            "Authorization guardrails (service control policies) enforce what AWS "
            "organisational units may do. This contributes to ISM's requirement that "
            "user accounts are granted access based on a needs basis — effectively, "
            "privileged capabilities are constrained rather than broadly available."
        ),
        "ism": ["ism-0415", "ism-1173"],
    },
    "cis-2.1.3": {
        "basis": (
            "Not using the management account for everyday work mirrors the ISM "
            "account-separation discipline: privileged user accounts cannot be used "
            "to log on to unprivileged operating environments, and unprivileged "
            "accounts cannot log on to privileged ones. The management account is the "
            "AWS equivalent of a privileged environment."
        ),
        "ism": ["ism-1688", "ism-1689"],
    },
    "cis-2.1.4": {
        "basis": (
            "Structuring organisational units by environment and data sensitivity is "
            "a control-segmentation measure. ISM contributes the segregation "
            "principle for systems processing data of different sensitivities and "
            "environments at different security levels."
        ),
        "ism": ["ism-1380", "ism-1529"],
    },
    "cis-2.1.5": {
        "basis": (
            "Delegated administration of AWS Organizations policies is an AWS-native "
            "mechanism; the ISM has no direct equivalent control id for "
            "organisation-level policy administration, so this is honestly "
            "no-anchor."
        ),
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    "cis-2.1.6": {
        "basis": (
            "Delegated administration of integrated AWS services is AWS-internal "
            "governance structure. This is a no-anchor: the ISM does not speak to "
            "cloud-provider-internal delegated admin roles."
        ),
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    "cis-2.2": {
        "basis": (
            "Maintaining current AWS account contact details ensures incident "
            "notifications reach the right people. ISM contributes: service providers "
            "and system owners must be reachable for cyber security incident "
            "reporting purposes, and personnel are advised how to report suspicious "
            "contact. The contact-detail objective overlaps ISM's point-of-contact "
            "requirement."
        ),
        "ism": ["ism-0141", "ism-0817"],
    },
    "cis-2.3": {
        "basis": (
            "Registering security contact information is the AWS-native form of the "
            "same point-of-contact discipline as maintaining account contact details "
            "for incident reporting."
        ),
        "ism": ["ism-0141"],
    },
    "cis-2.4": {
        "basis": (
            "Ensuring no root user access key exists removes standing long-lived "
            "privileged credentials. ISM contributes the control banning static "
            "credentials where possible: privileged users and services are expected "
            "to use mechanisms that avoid persistent keys, and standing credentials "
            "are managed as secrets rather than deployed."
        ),
        "ism": ["ism-1685", "ism-2142"],
    },
    "cis-2.5": {
        "basis": (
            "MFA on the AWS root account protects the highest-privilege identity. ISM "
            "requires multi-factor authentication for privileged human users of "
            "systems — the root account is the privileged account par excellence."
        ),
        "ism": ["ism-1173"],
    },
    "cis-2.6": {
        "basis": (
            "Hardware MFA for root elevates the MFA assurance. ISM contributes the "
            "phishing-resistant MFA requirement for human users of online services "
            "and the general MFA obligations for privileged users."
        ),
        "ism": ["ism-1173", "ism-1872"],
    },
    "cis-2.7": {
        "basis": (
            "Eliminating day-to-day root usage enforces least-privilege account "
            "separation. ISM requires unprivileged and privileged user accounts to be "
            "separated and restricts privileged accounts from unprivileged "
            "environments; root elimination is the AWS-native expression of that "
            "separation."
        ),
        "ism": ["ism-1688", "ism-1689"],
    },
    "cis-2.8": {
        "basis": (
            "A minimum-length IAM password policy implements strong single-factor "
            "password hygiene. ISM mandates minimum password lengths for "
            "single-factor authentication systems (15+ characters for OFFICIAL: "
            "Sensitive / PROTECTED); 14+ characters is the closest AWS-policy "
            "analogue of that floor."
        ),
        "ism": ["ism-0421"],
    },
    "cis-2.9": {
        "basis": (
            "Preventing password reuse is standard password hygiene. ISM's "
            "password-construction guidance contributes the underlying discipline "
            "that reused or predictable passwords are weak; reuse-prohibition is the "
            "AWS-native implementation."
        ),
        "ism": ["ism-0421", "ism-1558"],
    },
    "cis-2.10": {
        "basis": (
            "MFA for all IAM users. ISM requires MFA to authenticate unprivileged "
            "human users, privileged users, organisational online services and data "
            "repositories — all human-user categories in AWS map onto one or more of "
            "those obligations."
        ),
        "ism": ["ism-0974", "ism-1173", "ism-1504", "ism-1505"],
    },
    "cis-2.11": {
        "basis": (
            "Disabling credentials unused for 45 days removes dormant standing "
            "access. ISM contributes the discipline of removing or disabling "
            "credentials that are no longer needed and reviewing standing access; "
            "dormant-credential retirement overlaps the no-longer-required "
            "credential control."
        ),
        "ism": ["ism-1590", "ism-2142"],
    },
    "cis-2.12": {
        "basis": (
            "Rotating access keys every 90 days or less bounds the lifetime of "
            "long-lived credentials. ISM contributes the secrets-management and "
            "credential-rotation expectations: static credentials should be "
            "centrally managed and long-lived secrets are a recognised risk; "
            "rotation is the practical mitigation."
        ),
        "ism": ["ism-2142"],
    },
    "cis-2.13": {
        "basis": (
            "IAM permissions granted only through groups enforces centralised, "
            "reviewable permission assignment. ISM contributes the principle that "
            "user access is granted on a needs basis and managed through "
            "authorisation mechanisms rather than ad-hoc grants."
        ),
        "ism": ["ism-0415"],
    },
    "cis-2.14": {
        "basis": (
            "No full '*:*' administrative-privilege policies. ISM contributes the "
            "least-privilege / needs-basis access requirement: accounts are granted "
            "only the access needed for their role, and broad administrative "
            "capability is exactly what the separation-of-privileged-access controls "
            "restrict."
        ),
        "ism": ["ism-0415", "ism-1173"],
    },
    "cis-2.15": {
        "basis": (
            "A pre-created support role lets AWS support act without shared "
            "break-glass credentials, and the role itself should carry break-glass "
            "credential hygiene. ISM contributes the requirement that break glass "
            "account credentials are long, unique, unpredictable and managed."
        ),
        "ism": ["ism-1685"],
    },
    "cis-2.16": {
        "basis": (
            "IAM instance roles replace standing keys on EC2. ISM contributes the "
            "temporary / centrally-managed credential discipline: long-lived "
            "credentials for workloads are discouraged in favour of mechanisms that "
            "avoid persistent secrets, which is exactly what instance roles achieve."
        ),
        "ism": ["ism-1685", "ism-2142"],
    },
    "cis-2.17": {
        "basis": (
            "Removing expired SSL/TLS certificates from IAM cleans stale trust "
            "material. ISM contributes strict certificate hygiene: certificates are "
            "reviewed and misconfigured or non-compliant templates are remediated, "
            "and devices and users authenticate with valid, non-expired X.509 "
            "material."
        ),
        "ism": ["ism-1323", "ism-2131"],
    },
    "cis-2.18": {
        "basis": (
            "External Access Analyzer surfaces unintended external access to "
            "resources. ISM contributes the general access-control requirement that "
            "access is restricted to authorised parties — identifying and closing "
            "unintended external reachability is the security outcome the analyzer "
            "supports."
        ),
        "ism": ["ism-0415", "ism-2112"],
    },
    "cis-2.19": {
        "basis": (
            "Centralised identity federation consolidates identity management. ISM "
            "contributes the expectation that identity and credential access "
            "activities are managed centrally, and that authentication to "
            "organisation services is centrally administered."
        ),
        "ism": ["ism-2066", "ism-2142"],
    },
    "cis-2.20": {
        "basis": (
            "Restricting AWSCloudShellFullAccess limits interactive standing "
            "capability. This is an AWS-native mechanism with no ISM counterpart id; "
            "honestly no-anchor."
        ),
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    "cis-2.21": {
        "basis": (
            "Restricting unrestricted access in AWS resource policies is the "
            "provider-level expression of deny-unnecessary-external-access. ISM "
            "contributes the requirement that access to systems and data is limited "
            "to authorised parties and that public exposure of data is "
            "controlled."
        ),
        "ism": ["ism-0415"],
    },

    # ==================== Section 3: Storage ====================
    "cis-3.1.1": {
        "basis": (
            "Denying HTTP on S3 bucket policies enforces encrypted transport for "
            "data. ISM requires data to be encrypted and authenticated in transit "
            "and communications protected by ASD-approved cryptography — HTTPS-only "
            "is the direct S3 analogue."
        ),
        "ism": ["ism-0469", "ism-1080"],
    },
    "cis-3.1.2": {
        "basis": (
            "MFA Delete on S3 buckets adds a second authentication factor for "
            "destructive bucket operations. ISM contributes the MFA obligations for "
            "privileged actions and the protection of data from unauthorised "
            "deletion (backups / immutable storage)."
        ),
        "ism": ["ism-1173", "ism-2151"],
    },
    "cis-3.1.3": {
        "basis": (
            "Discovering and classifying all S3 data supports data-classification "
            "based protection. ISM requires IT equipment (and the data within) to "
            "be treated according to the highest sensitivity of data it stores; "
            "inventory-and-classify is the enabling control."
        ),
        "ism": ["ism-0293"],
    },
    "cis-3.1.4": {
        "basis": (
            "Blocking public access on S3 prevents unintended exposure of data to "
            "the internet. ISM contributes the requirement that public access to "
            "data is controlled and that systems containing sensitive data are not "
            "directly reachable from public networks."
        ),
        "ism": ["ism-0415", "ism-1528"],
    },
    "cis-3.1.5": {
        "basis": (
            "S3 encryption at rest with approved algorithms. ISM requires all data "
            "stored on media to be encrypted using ASD-approved cryptography, and "
            "data at rest encrypted with approved algorithms — the S3 encryption "
            "settings are the direct implementation."
        ),
        "ism": ["ism-1059", "ism-1080"],
    },
    "cis-3.2.1": {
        "basis": (
            "Encryption at rest for RDS instances protects database data. ISM data-"
            "at-rest encryption obligations apply equally to databases; the media "
            "encryption and approved-algorithm controls contribute."
        ),
        "ism": ["ism-1059", "ism-1080"],
    },
    "cis-3.2.2": {
        "basis": (
            "Auto minor version upgrade keeps RDS patched. ISM requires patches and "
            "updates for vulnerabilities in online services to be applied within a "
            "defined period and a centralised patch management approach; automated "
            "minor upgrades implement that discipline at the database layer."
        ),
        "ism": ["ism-0298", "ism-1690"],
    },
    "cis-3.2.3": {
        "basis": (
            "RDS instances not publicly accessible. ISM contributes the network-"
            "exposure controls: access to systems is limited to authorised source "
            "networks, and sensitive databases are not directly exposed to public "
            "network infrastructure."
        ),
        "ism": ["ism-1528", "ism-2124"],
    },
    "cis-3.2.4": {
        "basis": (
            "Multi-AZ deployments for availability. ISM contributes the business-"
            "continuity / resilience expectations: data, applications and settings "
            "are backed up and retained per business criticality, and services "
            "retain capacity to continue operating — Multi-AZ is the availability "
            "implementation."
        ),
        "ism": ["ism-1511"],
    },
    "cis-3.2.5": {
        "basis": (
            "RDS deletion protection prevents accidental or malicious data loss. "
            "ISM contributes protection of data and backups from modification and "
            "deletion (immutable backups, protected event logs) — deletion "
            "protection is the database-layer analogue."
        ),
        "ism": ["ism-1811", "ism-2151"],
    },
    "cis-3.3.1": {
        "basis": (
            "EFS encryption protects shared-file data at rest. ISM data-at-rest "
            "encryption obligations (approved cryptography on all stored media) "
            "apply to file storage exactly as to object and database storage."
        ),
        "ism": ["ism-1059", "ism-1080"],
    },

    # ==================== Section 4: Logging ====================
    "cis-4.1": {
        "basis": (
            "CloudTrail in all regions produces the audit trail of API activity. ISM "
            "requires a centralised event logging facility and security-relevant "
            "events to be logged — CloudTrail is the AWS-native audit-log "
            "implementation."
        ),
        "ism": ["ism-1405", "ism-1989"],
    },
    "cis-4.2": {
        "basis": (
            "CloudTrail log file validation detects tampering of the audit trail. "
            "ISM requires event logs to be protected from unauthorised "
            "modification; log integrity validation is the direct implementation."
        ),
        "ism": ["ism-1815"],
    },
    "cis-4.3": {
        "basis": (
            "AWS Config in all regions records configuration state. ISM contributes "
            "the change-and-configuration-management plan discipline and the "
            "centralised capture of configuration changes as security-relevant "
            "events."
        ),
        "ism": ["ism-0912", "ism-1405"],
    },
    "cis-4.4": {
        "basis": (
            "Server access logging on the CloudTrail bucket itself records access "
            "to audit data. ISM contributes centralised logging of security-relevant "
            "events and protection of the log store; access logging on the log "
            "bucket is the defence-in-depth extension."
        ),
        "ism": ["ism-1405", "ism-1815"],
    },
    "cis-4.5": {
        "basis": (
            "Encrypting CloudTrail logs at rest with KMS CMKs. ISM requires data at "
            "rest (including logs, which are data) to be encrypted with approved "
            "cryptography — the KMS key material under customer control is the "
            "preferred form."
        ),
        "ism": ["ism-1059", "ism-1080"],
    },
    "cis-4.6": {
        "basis": (
            "Rotating customer-created symmetric CMKs bounds key lifetime. ISM "
            "contributes the cryptographic-key management expectation that keys are "
            "managed according to their lifecycle; rotation is the standard "
            "mitigation for long-lived key material."
        ),
        "ism": ["ism-2142", "ism-1080"],
    },
    "cis-4.7": {
        "basis": (
            "VPC flow logging records network traffic metadata. ISM requires "
            "security-relevant events for gateways to be centrally logged, "
            "including data flows permitted and blocked, and mandates network "
            "access controls that limit traffic to business-required flows — flow "
            "logs make that visible."
        ),
        "ism": ["ism-0634", "ism-1182"],
    },
    "cis-4.8": {
        "basis": (
            "Object-level logging for write events records data modifications. ISM "
            "requires security-relevant events, including access or modification of "
            "important content, to be centrally logged — write-event logging is the "
            "object-store implementation."
        ),
        "ism": ["ism-1537"],
    },
    "cis-4.9": {
        "basis": (
            "Object-level logging for read events records sensitive data access. "
            "ISM's centralised logging of access to particularly important content "
            "applies; read-event capture is the data-access-audit implementation."
        ),
        "ism": ["ism-1537"],
    },
    "cis-4.10": {
        "basis": (
            "Access logging for managed web front-end services records exposure of "
            "internet-facing services. ISM contributes centralised logging of "
            "security-relevant events for gateways and online services — access "
            "logs on web fronts are the gateway-log analogue."
        ),
        "ism": ["ism-0634", "ism-1405"],
    },

    # ==================== Section 5: Monitoring ====================
    "cis-5.1": {
        "basis": (
            "Monitoring unauthorised API calls detects misuse of the control plane. "
            "ISM requires continuous monitoring of systems and a security "
            "monitoring policy; API-call monitoring is the AWS-native detection "
            "implementation."
        ),
        "ism": ["ism-0580", "ism-1526"],
    },
    "cis-5.2": {
        "basis": (
            "Monitoring console sign-in without MFA flags skipped authentication "
            "guards. ISM requires MFA for human users and monitoring of "
            "authentication activity; an alarm on MFA-less sign-in operationalises "
            "the MFA obligation."
        ),
        "ism": ["ism-0974", "ism-1173"],
    },
    "cis-5.3": {
        "basis": (
            "Monitoring root account usage alerts on privileged-identity activity. "
            "ISM contributes the privileged-access boundary tracking; root usage "
            "monitoring implements detection of abnormal privileged activity."
        ),
        "ism": ["ism-1173", "ism-1689"],
    },
    "cis-5.4": {
        "basis": (
            "Monitoring IAM policy changes alerts on permission-boundary drift. ISM "
            "requires centralised capture of configuration changes to systems and "
            "monitoring; IAM-change alarms are the identity-plane configuration "
            "monitor."
        ),
        "ism": ["ism-1405", "ism-1163"],
    },
    "cis-5.5": {
        "basis": (
            "Monitoring CloudTrail configuration changes protects the audit "
            "pipeline itself. ISM requires event logs to be protected from "
            "modification and configuration changes to be captured; alerting on "
            "audit-config drift closes that loop."
        ),
        "ism": ["ism-1815", "ism-1405"],
    },
    "cis-5.6": {
        "basis": (
            "Alerting on console authentication failures feeds brute-force "
            "detection. ISM contributes continuous monitoring and incident "
            "detection; authentication-failure alerts are a standard detection "
            "control."
        ),
        "ism": ["ism-0580", "ism-1163"],
    },
    "cis-5.7": {
        "basis": (
            "Monitoring CMK deletion/disablement protects the encryption "
            "foundation. ISM requires monitoring of systems and protection of data; "
            "key-lifecycle alarms guard the availability and integrity of the "
            "encryption control set."
        ),
        "ism": ["ism-0580", "ism-1526"],
    },
    "cis-5.8": {
        "basis": (
            "Monitoring S3 bucket policy changes alerts on data-exposure drift. ISM "
            "contributes configuration-change monitoring and access-control "
            "oversight; bucket-policy alarms are the data-plane configuration "
            "monitor."
        ),
        "ism": ["ism-1405", "ism-0415"],
    },
    "cis-5.9": {
        "basis": (
            "Monitoring AWS Config changes tracks the configuration baseline. ISM "
            "contributes the change-and-configuration-management discipline; "
            "config-change alarms operationalise baseline drift detection."
        ),
        "ism": ["ism-0912", "ism-1405"],
    },
    "cis-5.10": {
        "basis": (
            "Monitoring security group changes alerts on network-boundary drift. "
            "ISM requires network access controls limiting traffic to "
            "business-required flows; security-group-change alarms detect "
            "boundary relaxation."
        ),
        "ism": ["ism-1182", "ism-1405"],
    },
    "cis-5.11": {
        "basis": (
            "Monitoring NACL changes tracks the packet-filter boundary. ISM's "
            "network-access-control and change-monitoring obligations contribute; "
            "NACL-change alarms are the filter-plane monitor."
        ),
        "ism": ["ism-1182", "ism-1405"],
    },
    "cis-5.12": {
        "basis": (
            "Monitoring network gateway changes alerts on egress-boundary drift. "
            "ISM requires gateways to be protected and their security-relevant "
            "events logged; gateway-change alarms detect boundary modification."
        ),
        "ism": ["ism-0634", "ism-1528"],
    },
    "cis-5.13": {
        "basis": (
            "Monitoring route table changes tracks where traffic can flow. ISM "
            "contributes the requirement to limit network traffic flows to "
            "business purposes; route-change alarms are the flow-path monitor."
        ),
        "ism": ["ism-1182", "ism-1405"],
    },
    "cis-5.14": {
        "basis": (
            "Monitoring VPC changes tracks the overall network container. ISM "
            "contributes network-segment and access-control monitoring; VPC-change "
            "alarms cover the umbrella network object."
        ),
        "ism": ["ism-1182", "ism-1405"],
    },
    "cis-5.15": {
        "basis": (
            "Monitoring AWS Organizations changes alerts on governance-plane drift. "
            "ISM contributes continuous monitoring and change capture; "
            "organisations-change alarms cover the governance container."
        ),
        "ism": ["ism-1526", "ism-1405"],
    },
    "cis-5.16": {
        "basis": (
            "Security Hub aggregates findings for continuous monitoring. ISM "
            "requires a continuous monitoring plan, security monitoring policy and "
            "continuous monitoring of system security; Security Hub is the "
            "AWS-native aggregator for those obligations."
        ),
        "ism": ["ism-0580", "ism-1163", "ism-1526"],
    },

    # ==================== Section 6: Networking ====================
    "cis-6.1.1": {
        "basis": (
            "EBS volume encryption at rest. ISM requires all data stored on media "
            "to be encrypted using approved cryptography and approved algorithms "
            "for data at rest — EBS encryption is the block-storage "
            "implementation."
        ),
        "ism": ["ism-1059", "ism-1080"],
    },
    "cis-6.1.2": {
        "basis": (
            "Restricting CIFS access for EC2 protects against legacy-protocol "
            "exposure. ISM contributes the requirement that network access is "
            "limited to that required for business purposes and legacy insecure "
            "protocols are not exposed; restricting SMB/445-class access is the "
            "implementation."
        ),
        "ism": ["ism-1182"],
    },
    "cis-6.2": {
        "basis": (
            "No NACL ingress from 0.0.0.0/0 to remote-management ports. ISM "
            "requires access to systems to be restricted to authorised source "
            "networks and management access controlled; blocking "
            "internet-anywhere management ports is the network-filter expression."
        ),
        "ism": ["ism-1182", "ism-2124"],
    },
    "cis-6.3": {
        "basis": (
            "No security groups allowing ingress from 0.0.0.0/0 to remote-"
            "administration ports. Same ISM objectives as the NACL control: "
            "authorised-source-only management access and restrictive network "
            "access controls."
        ),
        "ism": ["ism-1182", "ism-2124"],
    },
    "cis-6.4": {
        "basis": (
            "No security groups allowing IPv6 wildcard ingress (::/0) to "
            "management ports. The IPv6 form of the same ISM objective: network "
            "access limited to required flows and management access from "
            "authorised sources only."
        ),
        "ism": ["ism-1182", "ism-2124"],
    },
    "cis-6.5": {
        "basis": (
            "Default security group restricts all traffic. ISM requires network "
            "access controls that limit traffic to business-required flows and "
            "default-deny posture for unused network objects; a locked-down default "
            "security group is the implementation."
        ),
        "ism": ["ism-1182"],
    },
    "cis-6.6": {
        "basis": (
            "Least-access routing tables for VPC peering. ISM contributes the "
            "requirement to limit traffic flows between network segments to "
            "business purposes; least-access peering routes implement that "
            "between-VPC."
        ),
        "ism": ["ism-1182"],
    },
    "cis-6.7": {
        "basis": (
            "IMDSv2-only on EC2 prevents SSRF-style credential theft from the "
            "instance metadata service. ISM contributes protection of credentials "
            "and separation of machine credentials from user-accessible paths; "
            "disabling the weaker metadata protocol is the instance-layer "
            "implementation."
        ),
        "ism": ["ism-1402", "ism-2142"],
    },
    "cis-6.8": {
        "basis": (
            "VPC endpoints keep AWS API traffic off the public internet. ISM "
            "contributes the requirement that access to systems and data is "
            "controlled and public exposure avoided; private endpoints are the "
            "network-level implementation."
        ),
        "ism": ["ism-1528", "ism-0415"],
    },

    # ==================== Section 7: Generative AI (Bedrock) ====================
    "cis-7.1.1": {
        "basis": (
            "Least-privilege IAM for generative AI workloads. ISM requires "
            "fine-grained permissions and role-based access control for AI "
            "applications and restriction of agentic AI to the minimum set of "
            "tools and permissions — least-privilege model permissions implement "
            "those obligations."
        ),
        "ism": ["ism-2092", "ism-2093", "ism-2156"],
    },
    "cis-7.1.2": {
        "basis": (
            "Separation between AI model invocation and other platform functions. "
            "ISM contributes the requirement that agentic AI applications are "
            "restricted to the minimum tools, functions and permissions required "
            "for their purpose — function separation is the implementation."
        ),
        "ism": ["ism-2156", "ism-2157"],
    },
    "cis-7.1.3": {
        "basis": (
            "Bedrock Agent execution roles scoped to least privilege. ISM's "
            "fine-grained-permission and minimum-toolset obligations for AI "
            "applications apply directly to agent execution roles."
        ),
        "ism": ["ism-2092", "ism-2156"],
    },
    "cis-7.1.4": {
        "basis": (
            "Service control policies restricting generative AI model access. ISM "
            "requires access control policies and RBAC for AI applications; "
            "organisation-level guardrails on model access implement that at the "
            "governance layer."
        ),
        "ism": ["ism-2092", "ism-2093"],
    },
    "cis-7.1.5": {
        "basis": (
            "Bedrock service-role trust policies with aws:SourceArn / "
            "aws:SourceAccount restrict confused-deputy risk. ISM contributes the "
            "general requirement to control and monitor access to systems; "
            "constrained trust policies are the AWS-native condition control. No "
            "single ISM control id names confused-deputy, so the closest "
            "contributing identity-perimeter objective is cited."
        ),
        "ism": ["ism-2092"],
    },
    "cis-7.1.6": {
        "basis": (
            "Rotating Bedrock long-term API keys. ISM contributes the secrets-"
            "management expectation (static credentials centrally managed) and "
            "credential-rotation hygiene; API-key rotation is the AI-plane "
            "implementation."
        ),
        "ism": ["ism-2142"],
    },
    "cis-7.2.1": {
        "basis": (
            "A guardrail on every generative AI invocation. ISM requires "
            "generative AI applications to evaluate user prompts to detect and "
            "mitigate adversarial inputs — application of guardrails is the "
            "implementation."
        ),
        "ism": ["ism-1924"],
    },
    "cis-7.2.2": {
        "basis": (
            "Monitoring generative AI environments for invocation patterns. ISM "
            "requires baselines of expected behaviour and performance for AI "
            "applications to be established and monitored for unexpected "
            "deviations — invocation monitoring is the implementation."
        ),
        "ism": ["ism-2114"],
    },
    "cis-7.2.3": {
        "basis": (
            "Independent guardrail evaluation. ISM contributes the AI-application "
            "controls requiring content filtering and safeguard verification; "
            "independent evaluation is the assurance mechanism for those "
            "controls."
        ),
        "ism": ["ism-2094", "ism-2114"],
    },
    "cis-7.2.4": {
        "basis": (
            "Bedrock guardrails enforcing content and prompt-injection "
            "protection. ISM requires generative AI applications to detect and "
            "mitigate adversarial prompts and to filter sensitive-data exposure "
            "and improper output — guardrails implement exactly those."
        ),
        "ism": ["ism-1924", "ism-2094"],
    },
    "cis-7.2.5": {
        "basis": (
            "Guardrails filtering sensitive information from outputs. ISM "
            "requires content filtering by AI applications to detect and block "
            "sensitive data exposure — information-filtering guardrails are the "
            "implementation."
        ),
        "ism": ["ism-2094", "ism-2103"],
    },
    "cis-7.2.6": {
        "basis": (
            "Guardrails on retrieval-augmented workloads control what grounding "
            "content reaches the model. ISM contributes the requirement that "
            "external content retrieved by AI applications is treated as untrusted "
            "and delimited from system instructions — RAG guardrails implement "
            "that boundary."
        ),
        "ism": ["ism-2112", "ism-2158"],
    },
    "cis-7.3.1": {
        "basis": (
            "Bedrock encryption at rest with customer-managed keys. ISM requires "
            "data at rest (model artifacts and application data) to be encrypted "
            "with approved cryptography; CMK-backed encryption provides the "
            "preferred key custody."
        ),
        "ism": ["ism-1059", "ism-1080"],
    },
    "cis-7.3.2": {
        "basis": (
            "Bedrock account data retention matching workload requirements. ISM "
            "contributes the requirement that backing up and retaining data "
            "follows business criticality, and that organisational data processed "
            "by AI applications is not retained beyond its authorised purpose."
        ),
        "ism": ["ism-1511", "ism-2103"],
    },
    "cis-7.4.1": {
        "basis": (
            "CloudTrail capturing Bedrock data-plane events. ISM requires "
            "security-relevant events to be centrally logged; data-plane capture "
            "extends the audit trail to model-invocation activity."
        ),
        "ism": ["ism-1405", "ism-1989"],
    },
    "cis-7.4.2": {
        "basis": (
            "Bedrock model invocation logging. ISM requires baselines of AI "
            "behaviour to be monitored for unexpected deviations — invocation "
            "logging is the data source for that monitoring."
        ),
        "ism": ["ism-2114"],
    },
    "cis-7.4.3": {
        "basis": (
            "Protecting model invocation log destinations. ISM requires event "
            "logs to be protected from unauthorised modification and deletion "
            "and data at rest encrypted — protected log sinks implement both."
        ),
        "ism": ["ism-1059", "ism-1815"],
    },
    "cis-7.4.4": {
        "basis": (
            "Knowledge-base ingestion log delivery. ISM contributes centralised "
            "logging of security-relevant events for systems and data; ingestion "
            "logs make the data pipeline auditable."
        ),
        "ism": ["ism-1405"],
    },
    "cis-7.5.1": {
        "basis": (
            "Bedrock accessed through interface VPC endpoints keeps AI traffic off "
            "the public internet. ISM requires control of access to systems and "
            "data and avoidance of public exposure; private endpoints implement "
            "that for model services."
        ),
        "ism": ["ism-1528", "ism-0415"],
    },
    "cis-7.5.2": {
        "basis": (
            "Bedrock jobs in private VPCs without public endpoints. ISM "
            "contributes the same network-exposure controls as 7.5.1 for the "
            "compute plane; private job execution is the implementation."
        ),
        "ism": ["ism-1528", "ism-1182"],
    },
    "cis-7.5.3": {
        "basis": (
            "Vector stores backing knowledge bases are network-isolated. ISM "
            "requires network access controls limiting traffic to required flows "
            "and protection of data stores; isolated vector stores implement both."
        ),
        "ism": ["ism-1182", "ism-1059"],
    },
    "cis-7.5.4": {
        "basis": (
            "Marketplace model endpoints restricted to private networks. ISM "
            "contributes the network-exposure-control set (no public exposure of "
            "systems serving sensitive workloads); private marketplace endpoints "
            "implement it."
        ),
        "ism": ["ism-1528", "ism-0415"],
    },
}


def verify_crosswalk_against_catalog(ism_ids):
    """Return a list of problems resolving the crosswalk against a supplied
    set of ISM catalogue control ids (empty list = all clean).

    Checks that (a) every referenced ISM id literally exists in the catalogue,
    and (b) each AWS-CIS entry is internally consistent (no-anchor entries carry
    no ISM ids; anchored entries carry at least one).
    """
    have = set(ism_ids)
    problems = []
    for cis_id in sorted(AWS_ISM_CROSSWALK):
        entry = AWS_ISM_CROSSWALK[cis_id]
        anchor = entry.get("no_direct_ism_anchor", False)
        refs = entry.get("ism", [])
        missing = [cid for cid in refs if cid not in have]
        if missing:
            problems.append(f"{cis_id}: ism ids not in catalogue: {missing}")
        if anchor and refs:
            problems.append(
                f"{cis_id}: flagged no_direct_ism_anchor but lists ISM ids {refs}"
            )
        if not anchor and not refs:
            problems.append(
                f"{cis_id}: no ISM ids and no no_direct_ism_anchor flag"
            )
    return problems
