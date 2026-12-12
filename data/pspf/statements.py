#!/usr/bin/env python3
"""Analyst paraphrase statements for the PSPF Release 2026 requirements.

Each entry is an analyst plain-language restatement of the intent of one
numbered PSPF requirement. The framework text is Australian Government
Crown-copyright material, so this catalogue does NOT reproduce it; these
statements are original analyst prose grounded in the pinned PSPF Release 2026
requirement text. Cite the PSPF requirement number, not this paraphrase, as the
authoritative obligation.

Keyed by requirement number (1..223; in-force set excludes retired 91, 92 and
the un-rendered numbering gap 113).
"""
import io
import json
import os

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PSPF_DIR = os.path.join(REPO, "data", "pspf")

# Analyst paraphrase per requirement number.
PARAPHRASE = {
    1: "The lead Department of State for each portfolio provides support, advice and guidance so portfolio entities reach and keep an acceptable standard of protective security.",
    2: "The Accountable Authority complies with all Protective Security Directions issued under the PSPF.",
    3: "The Technical Authority Entity gives technical advice and guidance so entities reach and keep an acceptable standard of protective security.",
    4: "The Shared Service Provider Entity delivers security services that help relevant entities reach and keep an acceptable standard of security.",
    5: "The Shared Service Provider Entity documents, implements and maintains its responsibilities and accountabilities for security service arrangements and partnerships with other entities.",
    6: "The Accountable Authority is answerable to their Minister for the entity's protective security.",
    7: "The Accountable Authority is responsible for managing the entity's security risks.",
    8: "A Chief Security Officer is appointed and empowered to oversee the entity's protective security arrangements.",
    9: "The Chief Security Officer is a Senior Executive Service officer holding at least a Negative Vetting 1 clearance. For entities with fewer than 100 employees the Accountable Authority may instead appoint an Executive Level 2 officer, provided they report directly to the Accountable Authority on security matters and have the authority and capability to perform the role.",
    10: "The Chief Security Officer is accountable to the Accountable Authority for protective security matters.",
    11: "A Chief Information Security Officer is appointed to oversee the entity's cyber security program and the cyber security of its most critical technology resources.",
    12: "The Chief Information Security Officer has the necessary capability and experience and holds at least a Negative Vetting 1 clearance.",
    13: "The Chief Information Security Officer is accountable to the Accountable Authority for cyber security risks and how the entity's cyber security program manages them.",
    14: "Where appointed, security practitioners are appropriately skilled, empowered and resourced to perform their functions.",
    15: "Where appointed, security practitioners can access whole-of-government training to maintain and expand their skills on new and emerging security issues.",
    16: "The Accountable Authority approves security governance arrangements that are tailored to the entity's size, complexity and risk environment.",
    17: "A dedicated, monitored security email address is established as the central channel for distributing protective security information across the entity.",
    18: "A security plan covering the mandatory elements is developed, implemented and maintained.",
    19: "The Accountable Authority approves the entity's security plan.",
    20: "The security plan is considered annually and reviewed at least every two years to confirm its adequacy and its ability to adapt to changes in risk, threat or the operating environment.",
    21: "Procedures are developed, implemented and maintained to achieve all elements of the entity's security plan.",
    22: "Security monitoring arrangements are developed, established and implemented to assess the effectiveness of the security plan and drive continuous improvement.",
    23: "The Accountable Authority and Chief Security Officer develop, implement and maintain a program that fosters a positive security culture and supports the secure delivery of government business.",
    24: "Security awareness training is given to personnel, including contractors, on engagement and annually afterwards.",
    25: "Targeted security training is given to personnel, including contractors, in specialist or high-risk positions.",
    26: "Procedures are developed, implemented and maintained so security incidents are responded to and managed.",
    27: "Security incident management and response plans are incorporated into the entity's business continuity arrangements.",
    28: "Significant or externally reportable security incidents and referral obligations are reported to the relevant authority or authorities within the applicable timeframe.",
    29: "Procedures are developed, implemented and maintained to investigate security incidents in line with the Australian Government Investigations Standard.",
    30: "The principles of procedural fairness apply to all security investigations, with due regard to national security considerations.",
    31: "The annual protective security report is provided to the entity's Minister.",
    32: "The annual protective security report is submitted to the Department of Home Affairs.",
    33: "The Accountable Authority approves the annual protective security report and confirms the content has been verified.",
    34: "Entities cooperate with the Department of Home Affairs' assurance activities to review annual protective security reports.",
    35: "The annual Cyber Security Survey is submitted to the Australian Signals Directorate.",
    36: "The Accountable Authority sets the entity's tolerance for security risks and records it in the security plan.",
    37: "A risk steward (or manager) is identified for each security risk or risk category, including shared risks.",
    38: "The Accountable Authority considers how its security risk management decisions could affect other entities and shares information on risks where appropriate.",
    39: "The entity is accountable for managing security risks arising from procuring goods and services, and ensures procurement and contract decisions do not expose it or the Australian Government to an unacceptable level of risk.",
    40: "Procurement, contracts and third-party outsourced arrangements contain proportionate security terms and conditions so service providers, contractors and subcontractors comply with relevant PSPF Requirements and do not expose the entity or the Australian Government to an unacceptable level of risk.",
    41: "The entity ensures service providers, contractors and subcontractors comply with the relevant PSPF Requirements it has specified.",
    42: "Contractual security terms and conditions require service providers to report any actual or suspected security incidents to the entity and to follow reasonable direction from the entity arising from incident investigations.",
    43: "Government entities providing outsourced services give IRAP assessment reports to the government entities consuming, or looking to consume, those services.",
    44: "Contract security terms and conditions are monitored and reviewed so the specified security controls and terms are implemented, operated and maintained by the contracted provider over the life of the contract, including any subcontractors.",
    45: "Contractual terms and conditions include appropriate security arrangements for completion or termination of the contract.",
    46: "Procurement and contract decisions consider security risks before engaging providers operating under foreign ownership, control or influence, and in response to anything that arises during the contract that could give rise to such risks.",
    47: "Security risks arising from contractual arrangements for goods and services are managed, reassessed and adjusted over the life of the contract.",
    48: "Secure and verifiable third-party vendors, providers, partners and associated services are used unless business operations require otherwise, in which case the residual risks are managed and approved by the Chief Information Security Officer.",
    49: "The entity manages the security risks of engaging with foreign partners.",
    50: "Personnel do not publicise their security clearance information on online platforms.",
    51: "Entities that manage Baseline to Positive Vetting clearance holders implement an insider threat program to manage the risk of insider threat.",
    52: "Where exceptional circumstances prevent or affect an entity's ability to implement a PSPF requirement or standard, the Accountable Authority may vary its application for a limited period consistent with the entity's risk tolerance.",
    53: "Decisions to vary implementation of a PSPF requirement or standard due to exceptional circumstances are documented in the entity's security plan.",
    54: "Decisions to implement an alternative mitigation measure that meets or exceeds a PSPF requirement or standard are reviewed and reported annually.",
    55: "A business continuity plan is developed, implemented and maintained to respond effectively to significant disruptions and minimise their impact on critical services and assets, and other assets when a threat and security risk assessment warrants it.",
    56: "Plans for managing a broad range of emergencies are integrated within the business continuity plan.",
    57: "Personnel likely to be affected are notified if there is a heightened risk of an emergency.",
    58: "The originator stays responsible for controlling the sanitisation, reclassification or declassification of official and security classified information, and approves any changes to its security classification.",
    59: "The originator assesses the value, importance or sensitivity of official information intended for use as an official record by considering the potential damage to the government, the national interest, organisations or individuals if its confidentiality were compromised.",
    60: "The security classification is set at the lowest reasonable level.",
    61: "Security classified information is clearly marked with the applicable security classification and, where relevant, security caveat, using text-based markings unless impractical for operational reasons.",
    62: "The minimum protections and handling requirements are applied to protect OFFICIAL and security classified information.",
    63: "The Australian Government Security Caveat Standard and any special handling requirements imposed by the controlling authority are applied to protect security caveated information.",
    64: "Security caveats are clearly marked as text and appear only in conjunction with a security classification.",
    65: "Accountable material has page and reference numbering.",
    66: "Accountable material is handled in accordance with any special handling requirements imposed by the originator and caveat owner as detailed in the Australian Government Security Caveat Standard.",
    67: "The Australian Government Email Protective Marking Standard is applied to protect OFFICIAL and security classified information exchanged by email in and between Australian Government entities, including other authorised parties.",
    68: "The Australian Government Recordkeeping Metadata Standard's 'Security Classification' sub-property (and, where relevant, its 'Security Caveat' sub-property) is applied to protectively mark information on technology systems that store, process or communicate security classified information.",
    69: "The Australian Government Recordkeeping Metadata Standard's 'Rights' property is applied where the entity wants to categorise information content by the type of access restriction.",
    70: "Security classified discussions and dissemination of security classified information take place only in approved locations.",
    71: "The entity implements operational controls for its information holdings that are proportional to their value, importance and sensitivity.",
    72: "An auditable register is maintained for TOP SECRET information and accountable material.",
    73: "OFFICIAL and security classified information is disposed of securely in accordance with the Minimum Protections and Handling Requirements, the Information Security Manual, the Records Authorities, normal administrative practice and the Archives Act 1983.",
    74: "Security classified information is appropriately destroyed in accordance with the Minimum Protections and Handling Requirements once it has passed minimum retention requirements or reached authorised destruction dates.",
    75: "Access to security classified information or resources is given to people outside the entity only with the appropriate security clearance (where required) and a need-to-know, and the information is transferred in accordance with the Minimum Protections and Handling Requirements.",
    76: "The Memorandum of Understanding between the Commonwealth, States and Territories is applied when sharing information with state and territory government agencies.",
    77: "An agreement or arrangement, such as a contract or deed, establishing handling requirements and protections is in place before security classified information or resources are disclosed or shared with a person or organisation outside government, unless the entity is returning or responding to information provided by such a party which the entity subsequently classified as OFFICIAL: Sensitive.",
    78: "Provisions concerning the security of people, information and resources in international agreements and arrangements to which Australia is a party are met.",
    79: "Australian Government security classified information or resources shared with a foreign entity are protected by an explicit legislative provision, international agreement or international arrangement.",
    80: "Australian Government security classified information or resources bearing the Australian Eyes Only (AUSTEO) caveat are never shared with a non-Australian citizen, even where an international agreement or arrangement is in place, unless an exemption is granted.",
    81: "Australian Government security classified information or resources bearing the Australian Government Access Only (AGAO) caveat are not shared with a non-Australian citizen even where an international agreement or arrangement is in place, unless that person is working for, or seconded to, a National Intelligence Community entity, the Department of Defence, the Department of Foreign Affairs and Trade, or the Australian Submarine Agency.",
    82: "Where an international agreement or arrangement is in place, security classified foreign entity information or resources are safeguarded in accordance with its provisions.",
    83: "Australian Government security classified information or resources shared with a foreign non-government stakeholder are protected by an explicit legislative provision, international agreement or international arrangement.",
    84: "The Australian Signals Directorate's Information Security Manual cyber security principles are applied during every stage of each system's lifecycle.",
    85: "The Australian Signals Directorate's Information Security Manual controls and cyber security guidelines are applied on a risk-based approach.",
    86: "The Authorising Officer authorises each technology system to operate, accepting the residual security risks, before the system processes, stores or communicates government information or data.",
    87: "Decisions to authorise (or reauthorise) a new technology system, or make changes to an existing one, are based on the Information Security Manual's risk-based approach to cyber security.",
    88: "The technology system is authorised to at least the highest security classification of the information and data it will process, store or communicate.",
    89: "A register of the entity's authorised technology systems is developed, implemented and maintained, recording the Authorising Officer's name and position, system owner, date of authorisation, and any decisions accepting residual security risks.",
    90: "Each technology system's suitability for authorisation to operate is reassessed on significant functional or architectural change, or where the system's security environment has materially changed.",
    93: "The Australian Signals Directorate's temporary mitigations for legacy IT are applied to manage legacy information technology that cannot yet be replaced.",
    94: "Technology assets and components classified SECRET or below are stored in the appropriate Security Zone based on their aggregated security classification or business impact level.",
    95: "Technology assets and components classified TOP SECRET are stored in suitable SCEC-endorsed racks or compartments within an accredited Security Zone Five area meeting ASIO Technical Note 5/12 (Compartments within Zone Five).",
    96: "Outsourced facilities housing technology assets and components with a catastrophic business impact level are certified by ASIO-T4 physical security and accredited by ASD before operational use.",
    97: "Technology assets are disposed of securely in accordance with the Information Security Manual.",
    98: "A cyber security strategy and uplift plan is developed, implemented and maintained to manage the entity's cyber security risks in accordance with the Information Security Manual and the Guiding Principles to Embed a Zero Trust Culture.",
    99: "The patch applications mitigation strategy is implemented to Maturity Level Two under ASD's Essential Eight Maturity Model.",
    100: "The patch operating systems mitigation strategy is implemented to Maturity Level Two under ASD's Essential Eight Maturity Model.",
    101: "Multi-factor authentication is implemented as a mitigation strategy to Maturity Level Two under ASD's Essential Eight Maturity Model.",
    102: "The restrict administrative privileges mitigation strategy is implemented to Maturity Level Two under ASD's Essential Eight Maturity Model.",
    103: "Application control is implemented as a mitigation strategy to Maturity Level Two under ASD's Essential Eight Maturity Model.",
    104: "The restrict Microsoft Office macros mitigation strategy is implemented to Maturity Level Two under ASD's Essential Eight Maturity Model.",
    105: "The user application hardening mitigation strategy is implemented to Maturity Level Two under ASD's Essential Eight Maturity Model.",
    106: "The regular back-ups mitigation strategy is implemented to Maturity Level Two under ASD's Essential Eight Maturity Model.",
    107: "The remaining mitigation strategies from ASD's Strategies to Mitigate Cyber Security Incidents are considered and, where required, implemented to achieve an acceptable level of residual risk.",
    108: "A Protective Domain Name System service or other security mechanism is used to prevent connections to and from known malicious endpoints.",
    109: "Cloud Service Providers that have completed an IRAP assessment against the latest Information Security Manual within the previous 24 months are used.",
    110: "Entities consider IRAP assessment recommendations and findings and implement them on a risk-based approach.",
    111: "Security classified or systems of government significance information is securely hosted using a Cloud Service or Data Centre Service certified against the Australian Government Hosting Certification Framework or its successor.",
    112: "The Data Centre Facilities Supplies Panel is used when procuring data centre space and services.",
    114: "Gateway capabilities that have completed an IRAP assessment (or an ASD assessment for TOP SECRET gateways) against the latest Information Security Manual within the previous 24 months are used.",
    115: "A vulnerability disclosure program with supporting processes and procedures is established to receive, verify, resolve and report on vulnerabilities disclosed by internal and external sources.",
    116: "The eligibility and suitability of personnel who access Australian Government people and resources is ensured.",
    117: "The pre-employment screening identity check is conducted for all personnel, verifying identity to at least Level 3 (High) assurance of the National Identity Proofing Guidelines.",
    118: "Biographic information in identity documents is verified to confirm it matches the original record.",
    119: "The pre-employment screening eligibility check is conducted for all personnel to confirm their eligibility to work in Australia and for the Australian Government.",
    120: "Before access is granted, the entity obtains assurance of each person's suitability to access Australian Government resources, including their agreement to comply with the government's policies, standards, protocols and guidelines that safeguard resources from harm.",
    121: "Before granting temporary access to security classified information or resources, pre-employment checks are completed, and an existing Negative Vetting 1 clearance is confirmed before granting temporary access to TOP SECRET information, data or resources.",
    122: "A risk assessment determines whether a person is granted temporary access to security classified information or resources.",
    123: "Temporary access to security classified information, resources and activities is supervised.",
    124: "Short-term temporary access to security classified information, resources and activities is limited to the period while a security clearance application is being processed for the person, or up to a total combined maximum of three months in any 12-month period across all entities.",
    125: "The Authorised Vetting Agency confirms the completed security clearance pack has been received and that no initial concerns have been identified before short-term temporary access becomes provisional temporary access.",
    126: "Temporary access to classified caveated information, resources or activities is not granted other than in exceptional circumstances, and only with the approval of the caveat controlling authority.",
    127: "Before granting temporary access, the entity obtains an undertaking from the person to protect the security classified information, resources and activities they will access.",
    128: "Before granting temporary access, the entity obtains agreement from any other entity or third party whose security classified information, resources and activities the person will access.",
    129: "Access to official information is facilitated for entity personnel and other relevant stakeholders.",
    130: "Appropriate access to official information is enabled, including controlling access (including remote access) to supporting technology systems, networks, infrastructure, devices and applications.",
    131: "Access to security classified information or resources is given only to entity personnel with a need-to-know.",
    132: "Personnel who require ongoing access to security classified information or resources are security cleared to the appropriate level.",
    133: "Personnel who require access to caveated information meet any clearance and suitability requirements imposed by the originator and caveat controlling authority.",
    134: "A unique user identification, authentication and authorisation practice is implemented whenever system access is granted, to manage access to systems holding security classified information.",
    135: "A security risk assessment of the proposed location and work environment informs decisions to allow personnel to work in another government entity's facilities in Australia.",
    136: "An agreement is in place to manage the security risks of personnel working in another government entity's facilities in Australia.",
    137: "Remote access to TOP SECRET information, data or systems in international locations outside facilities meeting PSPF requirements is approved only by the Australian Signals Directorate.",
    138: "A security risk assessment of the proposed location and work environment informs decisions to allow personnel to work remotely in international locations.",
    139: "Personnel are not approved to work remotely where Australian Government information or resources would be exposed to extrajudicial directions from a foreign government that conflict with Australian law, unless operationally required and the residual risks are managed and approved by the Chief Security Officer.",
    140: "Security vetting is conducted by the Australian Government Security Vetting Agency (AGSVA) or the TOP SECRET-Privileged Access Vetting Authority, or where authorised, by the entity consistently with the Personnel Security Vetting Process and the Australian Government Personnel Security Adjudicative Standard.",
    141: "All vetting personnel attain and maintain the skills and competencies required for their role.",
    142: "The gaining sponsoring entity establishes new clearance conditions before assuming sponsorship of an existing security clearance that is subject to clearance conditions.",
    143: "The gaining sponsoring entity completes the exceptional business requirement and risk assessment provisions before requesting transfer of sponsorship of an existing security clearance subject to an eligibility waiver.",
    144: "The Authorised Vetting Agency issues a security clearance only where it is sponsored by an Australian Government entity or otherwise authorised by the Australian Government.",
    145: "Positions that require a security clearance are identified and the required clearance level is documented.",
    146: "Each person working in an identified position holds a valid security clearance issued by the relevant Authorised Vetting Agency.",
    147: "Australian citizenship is confirmed and pre-employment screening completed before the entity seeks a security clearance for a person in a position that requires one.",
    148: "The Sponsoring Entity establishes an exceptional business need and conducts a risk assessment in accordance with the Australian Government Personnel Security Adjudicative Standard and its annexes before a citizenship eligibility waiver is considered for a non-Australian citizen with a valid visa and work rights in an identified position.",
    149: "The Accountable Authority (or the Chief Security Officer if delegated) approves a citizenship eligibility waiver after accepting the residual risk, confirming no checkable background eligibility waiver is in place (unless exempted), and keeps a record of all citizenship eligibility waivers approved.",
    150: "The Sponsoring Entity establishes an exceptional business need and conducts a risk assessment in accordance with the Australian Government Personnel Security Adjudicative Standard and its annexes (including seeking advice from the Authorised Vetting Agency) before a checkable background eligibility waiver is considered for a clearance subject with an uncheckable background.",
    151: "The Sponsoring Entity's Accountable Authority (or the Chief Security Officer if delegated) approves checkable background eligibility waivers after accepting the residual risk, confirming no citizenship eligibility waiver is in place (unless an exemption has been established), and maintains a record of all approvals.",
    152: "The Authorised Vetting Agency gives the Sponsoring Entity information to inform a risk assessment where a clearance subject has an uncheckable background, and issues a clearance only if the Accountable Authority waives the requirement and provides a copy of the waiver.",
    153: "The clearance subject gives informed consent to the collection, use and disclosure of their personal information to assess and manage their eligibility and suitability for a security clearance.",
    154: "The clearance subject's eligibility and suitability for a Baseline, Negative Vetting 1, Negative Vetting 2 or Positive Vetting clearance is assessed by considering their integrity (maturity, trustworthiness, honesty, resilience, tolerance and loyalty) in accordance with the Australian Government Personnel Security Adjudicative Standard.",
    155: "The clearance subject's eligibility and suitability for a TOP SECRET-Privileged Access clearance is assessed in accordance with the TOP SECRET-Privileged Access Standard.",
    156: "The clearance subject's eligibility and suitability for a Baseline, Negative Vetting 1, Negative Vetting 2 or Positive Vetting clearance is assessed by conducting the minimum personnel security checks for the commensurate clearance level.",
    157: "The clearance subject's eligibility and suitability for a Baseline, Negative Vetting 1, Negative Vetting 2 or Positive Vetting clearance is assessed by resolving any doubt in the national interest.",
    158: "Where concerns identified during vetting are insufficient to deny a clearance and the risks can be managed through conditions, the Authorised Vetting Agency identifies the conditions, gives the sponsoring entity information on the concerns to inform a risk assessment, and issues a conditional clearance only if the Accountable Authority and clearance subject accept the conditions (a decision the Accountable Authority may delegate to the Chief Security Officer, who must notify them).",
    159: "The Authorised Vetting Agency gives the sponsoring entity any relevant information of concern when advising of the vetting outcome, to inform the entity's risk assessment.",
    160: "The Authorised Vetting Agency applies procedural fairness to security clearance decisions adverse to a clearance subject, including denying (or granting a lower level of) clearance or granting a conditional clearance, without compromising the national interest.",
    161: "The Authorised Vetting Agency reviews the conditions of conditional security clearances annually.",
    162: "The Authorised Vetting Agency reviews a clearance holder's eligibility and suitability where concerns are identified (review for cause).",
    163: "The TOP SECRET-Privileged Access Vetting Agency implements the TOP SECRET-Privileged Access Standard in relation to the ongoing assessment and management of holders of TOP SECRET-Privileged Access clearances.",
    164: "The Sponsoring Entity actively assesses, monitors and manages the ongoing suitability of personnel.",
    165: "The Sponsoring Entity monitors and manages compliance with conditional security clearance requirements and reports any non-compliance to the Authorised Vetting Agency.",
    166: "The Sponsoring Entity monitors and manages compliance with security clearance maintenance obligations for the clearance holders it sponsors.",
    167: "The Sponsoring Entity shares relevant information of concern where appropriate.",
    168: "The Sponsoring Entity conducts an annual security check with all security cleared personnel.",
    169: "The Sponsoring Entity reviews eligibility waivers at least annually, before revalidation of a security clearance, and before any proposed position transfer.",
    170: "The Sponsoring Entity monitors, assesses and manages holders of TOP SECRET-Privileged Access clearances in accordance with the TOP SECRET-Privileged Access Standard.",
    171: "The Authorised Vetting Agency reassesses a holder's eligibility and suitability by revalidating the minimum personnel security checks for the clearance.",
    172: "The Authorised Vetting Agency reassesses a holder's eligibility and suitability for a Baseline, Negative Vetting 1, Negative Vetting 2 or Positive Vetting clearance by considering their integrity in accordance with the Australian Government Personnel Security Adjudicative Standard.",
    173: "The TOP SECRET-Privileged Access Vetting Authority reassesses a holder's eligibility and suitability for a TOP SECRET-Privileged Access clearance by assessing their trustworthiness in accordance with the TOP SECRET-Privileged Access Standard.",
    174: "The Authorised Vetting Agency reassesses a holder's eligibility and suitability by resolving any doubt in the national interest.",
    175: "The Authorised Vetting Agency starts the security clearance revalidation process in time to complete it before the due date so the clearance does not lapse.",
    176: "The Authorised Vetting Agency shares information of concern about clearance holders with the Sponsoring Entity so it can decide whether to suspend or limit the holder's access until the concerns are resolved.",
    177: "The Sponsoring Entity shares relevant information of security concern with the Authorised Vetting Agency where appropriate.",
    178: "The Authorised Vetting Agency shares information of security concern about clearance holders with the Sponsoring Entity.",
    179: "The Authorised Vetting Agency assesses and responds to information of security concern about clearance holders, including reports from Sponsoring Entities.",
    180: "Holders of Negative Vetting 2 and higher clearances receive departmental travel briefings when undertaking international personal and work travel.",
    181: "The Chief Security Officer, Chief Information Security Officer (or other relevant security practitioner) is advised before separation or transfer of any proposed cessation of employment for misconduct or other adverse reasons.",
    182: "Separating personnel are informed of ongoing security obligations under the Commonwealth Criminal Code and other relevant legislation, and those holding a security clearance or accessing security classified information are debriefed before separation.",
    183: "When separating personnel transfer to another Australian Government entity, the entity provides, on request, relevant security information including the outcome of pre-employment screening and any periodic employment suitability checks.",
    184: "When separating personnel transfer to another Australian Government entity, the entity reports any security concerns (as defined in the Australian Security Intelligence Organisation Act 1979) to the Australian Security Intelligence Organisation.",
    185: "A risk assessment is completed to identify security implications where it is not possible to complete the required separation procedures.",
    186: "Separating personnel have their access to Australian Government resources, including information, technology systems and other resources, withdrawn on separation or transfer.",
    187: "The Sponsoring Entity advises the relevant Authorised Vetting Agency of the separation of a clearance holder, including any relevant circumstances and, where known, the entity or contracted service provider the holder is transferring to, plus any identified risks or security concerns.",
    188: "The Authorised Vetting Agency manages and records changes in the security clearance status of separating personnel, including changes of Sponsoring Entity, and transfers personal security files where a clearance subject moves to an entity covered by a different Authorised Vetting Agency, to the extent its enabling legislation allows.",
    189: "Protective security is integrated into planning, selecting, designing and modifying entity facilities to protect people, information and resources.",
    190: "A facility security plan is developed for new facilities, facilities under construction, or major refurbishments of existing facilities.",
    191: "Decisions on entity facility locations are informed by the site selection factors for Australian Government facilities.",
    192: "When designing or modifying facilities, the entity secures and controls access to meet the highest risk level to entity resources in accordance with Security Zone restricted access definitions.",
    193: "Facilities are constructed in accordance with the applicable ASIO Technical Notes to protect against the highest risk level per the entity security risk assessment, in areas accessed by the public and authorised personnel and where physical resources and technical assets are stored.",
    194: "Facilities for Security Zones Two to Five that process, store or communicate security classified information are constructed in accordance with the applicable sections of ASIO Technical Note 1/15 (Physical Security Zones) and 5/12 (Physical Security Zones (TOP SECRET)).",
    195: "Entity facilities are operated and maintained in accordance with Security Zones and Physical Security Measures and Controls.",
    196: "Security Zones One to Four are certified by the Certification Authority in accordance with the PSPF and applicable ASIO Technical Notes before operational use.",
    197: "Security Zone Five areas containing TOP SECRET information or aggregated information whose compromise could have a catastrophic business impact are certified by ASIO-T4 before operational use.",
    198: "Security Zones One to Five are accredited by the Accreditation Authority before operational use, on the basis that the required security controls are certified and the entity determines and accepts the residual risks.",
    199: "Sensitive Compartmented Information Facility (SCIF) areas, used to secure and access TOP SECRET systems and Sensitive Compartmented Information, are accredited by the Australian Signals Directorate in accordance with the National SCIF Accreditation Program before operational use.",
    200: "Physical security measures are implemented to minimise or remove the risk of information and physical asset resources being made inoperable or inaccessible, or accessed, used or removed without authorisation.",
    201: "Physical security measures are implemented to protect entity resources commensurate with the assessed business impact level of their compromise, loss or damage.",
    202: "Physical security measures are implemented to minimise or remove the risk of harm to people.",
    203: "The appropriate container, safe, vault, cabinet, secure room or strong room is used to protect entity information and resources based on the applicable Security Zone and business impact level of compromise, loss or damage.",
    204: "Perimeter doors and hardware in areas that process, store or communicate security classified information are constructed and secured in accordance with the physical security measures and controls for perimeter doors and hardware.",
    205: "Access by authorised personnel, vehicles and equipment to Security Zones One to Five is controlled in accordance with the physical security measures and controls for access control for authorised personnel.",
    206: "Access by visitors to Security Zones One to Five is controlled in accordance with the physical security measures and controls for access control for visitors.",
    207: "The Accountable Authority or Chief Security Officer approves ongoing (or regular) access to entity facilities for people not directly engaged by the entity or covered by a contract or agreement, on the basis of the required security clearance level for the zones and a business need supported by a business case and security risk assessment reassessed at least every two years.",
    208: "Unauthorised access to Security Zones One to Five is controlled in accordance with the physical security measures and controls for security alarm systems.",
    209: "Security guard arrangements in Security Zones One to Five are established in accordance with the physical security measures and controls for security guards.",
    210: "Technical surveillance countermeasures for Security Zones One to Five are established in accordance with the physical security measures and controls for technical surveillance countermeasures.",
    211: "A Technology Asset Stocktake and Technology Security Risk Management Plan is created, implemented and maintained to identify and manage the entity's internet-facing systems and services, ensuring continuous visibility and monitoring of the resource and technology estate.",
    212: "Approved post-quantum cryptographic encryption algorithms are supported on newly procured cryptographic equipment and software in accordance with the Information Security Manual's cryptography guidelines.",
    213: "The Chief Information Security Officer reports on the entity's cyber security risk at each Audit Committee meeting and biannually on progress of the cyber security strategy and uplift plan.",
    214: "Digital infrastructure processing, storing or communicating Australian Government OFFICIAL and security classified information is protected by a gateway capability in accordance with the Australian Government Gateway Security Standard.",
    215: "The entity participates in the Australian Signals Directorate's Cyber Security Partnership Program and notifies ASD of any change in the entity's risk profile.",
    216: "The entity connects to the Australian Signals Directorate's Cyber Threat Intelligence Sharing platform.",
    217: "Declared Systems of Government Significance are protected in accordance with the Australian Government Systems of Government Significance Standard.",
    218: "The Sponsoring Entity does not give clearance subjects with an eligibility waiver (or where one is being considered) temporary or provisional access to security classified information or resources until the security vetting process is complete.",
    219: "Security awareness training covers foreign interference, espionage, cultivation and exploitation by foreign powers.",
    220: "A specific policy is established prohibiting personnel from publicising security clearance information, or information indicating or alluding to their access to security classified information or resources, on online platforms.",
    221: "The Australian Government Commonwealth Technology Standard and its annexes are applied when authorising technology systems to operate up to SECRET.",
    222: "A policy on sharing risk assessments of products, applications and web services with the Centralised Risk Sharing Capability is established.",
    223: "A post-quantum cryptography transition plan is developed, implemented and maintained.",
}


def build_structure_path():
    return os.path.join(PSPF_DIR, "structure.json")


def load_structure():
    with io.open(build_structure_path(), "r", encoding="utf-8") as f:
        return json.load(f)


def author_source(output_path):
    structure = load_structure()
    by_num = {r["number"]: r for r in structure["requirements"]}
    missing = [n for n in by_num if n not in PARAPHRASE]
    if missing:
        raise SystemExit("Missing paraphrase for requirement(s): %s" % sorted(missing))
    src = {"requirements": []}
    for n in sorted(by_num):
        r = by_num[n]
        r["statement"] = PARAPHRASE[n]
        src["requirements"].append(r)
    with io.open(output_path, "w", encoding="utf-8") as f:
        json.dump(src, f, indent=1, ensure_ascii=False)
        f.write("\n")
    return len(src["requirements"])


if __name__ == "__main__":
    out = os.path.join(REPO, "data", "pspf", "source.json")
    n = author_source(out)
    print("wrote source.json with %d requirements (all statements authored)" % n)