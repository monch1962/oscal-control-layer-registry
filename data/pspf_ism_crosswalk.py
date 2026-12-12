"""pspf_ism_crosswalk.py - crosswalk mapping every in-force PSPF Release 2026
Requirement (oscal/pspf.catalog.oscal.json, ids pspf-XXXX) to real Australian
Signals Directorate Information Security Manual (ISM) controls.

ANALYST-MAINTAINED, NOT REGULATOR-ENDORSED. Each mapping is a "contributes to" /
"overlaps with" relationship - never a claim that an ISM control "satisfies" a
PSPF Requirement. PSPF and ISM are two distinct regimes and PSPF Requirements
(e.g. security clearances, physical security zones, intergovernmental sharing)
frequently have no direct ISM equivalent. Where a PSPF Requirement genuinely has
no contributing ISM control, the entry is flagged no_direct_ism_anchor: True and
carries an empty ism list.

Every ISM control id referenced below is verified to exist in the vendored ISM
catalogue (data/ism-oscal/ISM_catalog.json). Run verify_crosswalk_against_catalog
with the catalogue control ids so a stale/renamed ISM control fails loudly at
build time.
"""

PSPF_ISM_CROSSWALK = {
    # GOV - pspf-0001
    'pspf-0001': {
        "basis": 'Portfolio-level support/advice/guidance leadership role; mirrors ISM leadership-and-guidance obligations.',
        "ism": ['ism-0714', 'ism-0720'],
    },
    # GOV - pspf-0002
    'pspf-0002': {
        "basis": 'Accountable Authority ensures compliance with protective security policy; parallels ISM board obligation to drive security outcomes.',
        "ism": ['ism-1997', 'ism-2000'],
    },
    # GOV - pspf-0003
    'pspf-0003': {
        "basis": 'Technical authority entity furnishing security advice/guidance; parallels CISO technical leadership duties.',
        "ism": ['ism-0714', 'ism-0720'],
    },
    # GOV - pspf-0004
    'pspf-0004': {
        "basis": 'Shared Service Provider delivering security services; mapped to ISM service-delivery and shared-responsibility controls.',
        "ism": ['ism-1569', 'ism-1631'],
    },
    # GOV - pspf-0005
    'pspf-0005': {
        "basis": 'SSP documents/ maintains responsibility for service arrangements; mirrors ISM managed-service register/shared-responsibility duties.',
        "ism": ['ism-1569', 'ism-1737'],
    },
    # GOV - pspf-0006
    'pspf-0006': {
        "basis": 'Accountable Authority answerable for protection; parallels ISM board/exec accountability principle.',
        "ism": ['ism-1997'],
    },
    # GOV - pspf-0007
    'pspf-0007': {
        "basis": 'Accountable Authority responsible for security risk; mirrors ISM board obligation to oversee cyber risk.',
        "ism": ['ism-1997', 'ism-2000'],
    },
    # GOV - pspf-0008
    'pspf-0008': {
        "basis": 'Appointment/empowerment of Chief Security Officer; ISM has no CSO duty, closest is defined board/exec security responsibility.',
        "ism": ['ism-1997'],
    },
    # GOV - pspf-0009
    'pspf-0009': {
        "basis": 'CSO seniority and clearance level; maps to ISM requirement that personnel hold appropriate clearances for their role.',
        "ism": ['ism-0434'],
    },
    # GOV - pspf-0010
    'pspf-0010': {
        "basis": 'CSO accountable to Accountable Authority for security; parallels CISO reporting/accountability controls.',
        "ism": ['ism-0714', 'ism-1997'],
    },
    # GOV - pspf-0011
    'pspf-0011': {
        "basis": 'CISO appointed to oversee cyber security program; direct ISM CISO program-oversight duty.',
        "ism": ['ism-0714', 'ism-1966'],
    },
    # GOV - pspf-0012
    'pspf-0012': {
        "basis": 'CISO capability/experience and clearance; mirrors ISM expertise-building and screening/clearance obligations.',
        "ism": ['ism-0434', 'ism-0714', 'ism-2002'],
    },
    # GOV - pspf-0013
    'pspf-0013': {
        "basis": 'CISO accountable to AA for cyber risk; parallels ISM CISO reporting-on-cyber-security duties.',
        "ism": ['ism-0714', 'ism-0718'],
    },
    # GOV - pspf-0014
    'pspf-0014': {
        "basis": 'Security practitioners skilled/empowered/resourced; maps to ISM expertise-building and dedicated-security-budget duties.',
        "ism": ['ism-0732', 'ism-2002', 'ism-2003'],
    },
    # GOV - pspf-0015
    'pspf-0015': {
        "basis": 'Practitioner access to gov training; parallels ISM cyber security literacy/recruitment-and-training duties.',
        "ism": ['ism-2002', 'ism-2003'],
    },
    # GOV - pspf-0016
    'pspf-0016': {
        "basis": 'AA approves tailored security governance; mirrors ISM board/exec approval of cyber security strategy and governance docs.',
        "ism": ['ism-0039', 'ism-1997'],
    },
    # GOV - pspf-0017
    'pspf-0017': {
        "basis": 'Dedicated monitored security email channel for dissemination; closest ISM analogue is controlled communication of cyber security documentation.',
        "ism": ['ism-1602'],
    },
    # GOV - pspf-0018
    'pspf-0018': {
        "basis": 'Entity security plan covering mandatory elements; maps to ISM system security plan and documentation approval duties.',
        "ism": ['ism-0041', 'ism-0047'],
    },
    # GOV - pspf-0019
    'pspf-0019': {
        "basis": 'AA approves the security plan; mirrors ISM approval-of-cyber-security-documentation duty.',
        "ism": ['ism-0047'],
    },
    # GOV - pspf-0020
    'pspf-0020': {
        "basis": 'Security plan periodically reviewed for adequacy; parallels ISM annual review/maintenance of cyber documentation.',
        "ism": ['ism-0888'],
    },
    # GOV - pspf-0021
    'pspf-0021': {
        "basis": 'Procedures to achieve security plan; mirrors ISM documented process/procedure requirements.',
        "ism": ['ism-0041', 'ism-0888'],
    },
    # GOV - pspf-0022
    'pspf-0022': {
        "basis": 'Security monitoring to assess plan effectiveness; maps to ISM security monitoring policy and continuous monitoring plan.',
        "ism": ['ism-0580', 'ism-1163'],
    },
    # GOV - pspf-0023
    'pspf-0023': {
        "basis": 'Program fostering positive security culture; mirrors ISM culture-championing and coordination duties.',
        "ism": ['ism-0725', 'ism-2001'],
    },
    # GOV - pspf-0024
    'pspf-0024': {
        "basis": 'Security awareness training on engagement and annually; direct ISM awareness-training duty.',
        "ism": ['ism-0252', 'ism-1565'],
    },
    # GOV - pspf-0025
    'pspf-0025': {
        "basis": 'Targeted training for specialist/high-risk roles; maps to ISM targeted cyber security awareness training.',
        "ism": ['ism-0252', 'ism-2002'],
    },
    # GOV - pspf-0026
    'pspf-0026': {
        "basis": 'Procedures for incident response/management; direct ISM incident-management policy/plan duties.',
        "ism": ['ism-0043', 'ism-0576'],
    },
    # GOV - pspf-0027
    'pspf-0027': {
        "basis": 'Incident management integrated into business continuity; mirrors ISM CISO contribution to BCP and incident-response oversight.',
        "ism": ['ism-0733', 'ism-0734'],
    },
    # GOV - pspf-0028
    'pspf-0028': {
        "basis": 'Report significant/reportable incidents to authorities; direct ISM incident-reporting duties (incl. to ASD).',
        "ism": ['ism-0123', 'ism-0140'],
    },
    # GOV - pspf-0029
    'pspf-0029': {
        "basis": 'Investigate incidents per investigations standard; closest ISM contribution is integrity-of-evidence handling.',
        "ism": ['ism-0138'],
    },
    # GOV - pspf-0030
    'pspf-0030': {
        "basis": 'Procedural fairness in investigations; no ISM control addresses this legal-administrative principle.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # GOV - pspf-0031
    'pspf-0031': {
        "basis": 'Annual protective security report to Minister; closest ISM analogue is annual system security-status reporting.',
        "ism": ['ism-1587'],
    },
    # GOV - pspf-0032
    'pspf-0032': {
        "basis": 'Annual report submitted to Home Affairs; closest ISM analogue is periodic security-status reporting upward.',
        "ism": ['ism-1587'],
    },
    # GOV - pspf-0033
    'pspf-0033': {
        "basis": 'AA approves annual report & verifies content; mirrors ISM approval-of-documentation duty.',
        "ism": ['ism-0047'],
    },
    # GOV - pspf-0034
    'pspf-0034': {
        "basis": 'Cooperate with assurance activities; no direct ISM control for external assurance cooperation.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # GOV - pspf-0035
    'pspf-0035': {
        "basis": 'Annual Cyber Security Survey to ASD; maps to ISM duty to report cyber security information to ASD.',
        "ism": ['ism-0140'],
    },
    # RISK - pspf-0036
    'pspf-0036': {
        "basis": 'AA sets security risk tolerance recorded in security plan; mirrors ISM plan-documented security posture and control selection.',
        "ism": ['ism-0041', 'ism-1634'],
    },
    # RISK - pspf-0037
    'pspf-0037': {
        "basis": 'Named risk steward per risk; parallels ISM identification of accountable parties for cyber supply chain risks.',
        "ism": ['ism-1568', 'ism-1631'],
    },
    # RISK - pspf-0038
    'pspf-0038': {
        "basis": 'AA considers cross-entity effects and shares risk info; mirrors ISM shared-responsibility and cross-party risk management.',
        "ism": ['ism-1631', 'ism-1882'],
    },
    # RISK - pspf-0039
    'pspf-0039': {
        "basis": 'Entity accountable for supply-chain/third-party risk from procurement; direct ISM cyber supply chain risk management.',
        "ism": ['ism-1567', 'ism-1631', 'ism-1785'],
    },
    # RISK - pspf-0040
    'pspf-0040': {
        "basis": 'Contracts contain proportionate security terms; direct ISM contractual security-requirement duties.',
        "ism": ['ism-0072', 'ism-1395', 'ism-1571'],
    },
    # RISK - pspf-0041
    'pspf-0041': {
        "basis": 'Ensure service providers comply with specified requirements; maps to ISM right-to-verify-compliance and contractual access duties.',
        "ism": ['ism-1571', 'ism-1576'],
    },
    # RISK - pspf-0042
    'pspf-0042': {
        "basis": 'Contract requires provider reporting of security incidents; mirrors ISM incident-reporting terms and security requirements in contracts.',
        "ism": ['ism-0072', 'ism-1571'],
    },
    # RISK - pspf-0043
    'pspf-0043': {
        "basis": 'Outsourced-service entities provide IRAP reports to consumers; maps to ISM assessment/report sharing by cloud/managed service providers.',
        "ism": ['ism-1570', 'ism-1972'],
    },
    # RISK - pspf-0044
    'pspf-0044': {
        "basis": 'Monitor/review contract security terms over life; mirrors ISM right-to-verify and ongoing assurance of providers.',
        "ism": ['ism-1571', 'ism-1576', 'ism-1738'],
    },
    # RISK - pspf-0045
    'pspf-0045': {
        "basis": 'Contract terms for completion/termination; direct ISM contract cessation/data-decommissioning duties.',
        "ism": ['ism-1574', 'ism-1575'],
    },
    # RISK - pspf-0046
    'pspf-0046': {
        "basis": 'Consider risks of FOCI providers before engagement; maps to ISM supply-chain risk and foreign-control considerations.',
        "ism": ['ism-1567', 'ism-1631'],
    },
    # RISK - pspf-0047
    'pspf-0047': {
        "basis": 'Manage/reassess supply-chain risks over contract life; maps to ISM ongoing cyber supply chain risk management and supplier relationship mgmt.',
        "ism": ['ism-1631', 'ism-1785'],
    },
    # RISK - pspf-0048
    'pspf-0048': {
        "basis": 'Use secure verifiable third-party vendors, residual risk approved by CISO; maps to ISM provider assessment and CISO supplier oversight.',
        "ism": ['ism-0731', 'ism-1570', 'ism-1793'],
    },
    # RISK - pspf-0049
    'pspf-0049': {
        "basis": 'Manage risks of engaging foreign partners; maps to ISM supply-chain risk management.',
        "ism": ['ism-1568', 'ism-1631'],
    },
    # RISK - pspf-0050
    'pspf-0050': {
        "basis": 'Personnel do not publicise clearance info online; maps to ISM online-behaviour advisory controls.',
        "ism": ['ism-0820', 'ism-2104'],
    },
    # RISK - pspf-0051
    'pspf-0051': {
        "basis": 'Insider threat program for BV+ clearance holders; direct ISM insider threat mitigation program duties.',
        "ism": ['ism-1625', 'ism-1626'],
    },
    # RISK - pspf-0052
    'pspf-0052': {
        "basis": 'AA may vary a requirement under exceptional circumstances; no direct ISM control addresses requirement variance.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # RISK - pspf-0053
    'pspf-0053': {
        "basis": 'Variance decisions documented in security plan; mirrors ISM plan documentation and approval duties.',
        "ism": ['ism-0041', 'ism-0047'],
    },
    # RISK - pspf-0054
    'pspf-0054': {
        "basis": 'Alternative mitigations reviewed and reported annually; maps to ISM plan-of-action/milestones and periodic review duties.',
        "ism": ['ism-0888', 'ism-1564'],
    },
    # RISK - pspf-0055
    'pspf-0055': {
        "basis": 'Business continuity plan developed/implemented/maintained; maps to ISM CISO BCP contribution and availability planning.',
        "ism": ['ism-0734', 'ism-1579'],
    },
    # RISK - pspf-0056
    'pspf-0056': {
        "basis": 'Emergency plans integrated into BCP; mirrors ISM incident/business-continuity alignment and major-incident planning.',
        "ism": ['ism-0734', 'ism-2006'],
    },
    # RISK - pspf-0057
    'pspf-0057': {
        "basis": 'Notify personnel of heightened emergency risk; maps to ISM incident-response plan and major-incident planning duties.',
        "ism": ['ism-0043', 'ism-2006'],
    },
    # INFO - pspf-0058
    'pspf-0058': {
        "basis": 'Originator controls sanitisation/reclassification/declassification; maps to ISM reclassifying-media and media-sanitisation controls.',
        "ism": ['ism-0325', 'ism-0330'],
    },
    # INFO - pspf-0059
    'pspf-0059': {
        "basis": 'Originator assesses value/sensitivity by compromise damage; mirrors ISM business-criticality and control-selection-by-value duties.',
        "ism": ['ism-1634', 'ism-2005'],
    },
    # INFO - pspf-0060
    'pspf-0060': {
        "basis": 'Classification set at lowest reasonable level; mirrors ISM classify-media-at-authorised-sensitivity and control proportionality.',
        "ism": ['ism-0337', 'ism-1634'],
    },
    # INFO - pspf-0061
    'pspf-0061': {
        "basis": 'Classified info clearly marked with classification/caveat; maps to ISM protective marking and labelling controls.',
        "ism": ['ism-0270', 'ism-0294', 'ism-0332'],
    },
    # INFO - pspf-0062
    'pspf-0062': {
        "basis": 'Minimum protections and handling applied to OFFICIAL/classified info; maps to ISM handling controls for IT equipment and media.',
        "ism": ['ism-0810', 'ism-0831', 'ism-1599'],
    },
    # INFO - pspf-0063
    'pspf-0063': {
        "basis": 'Caveat standard and special handling applied; maps to ISM handling of classified media/resources per sensitivity.',
        "ism": ['ism-0831', 'ism-1053'],
    },
    # INFO - pspf-0064
    'pspf-0064': {
        "basis": 'Caveats marked as text and only with classification; maps to ISM protective-marking format controls.',
        "ism": ['ism-0270', 'ism-0332'],
    },
    # INFO - pspf-0065
    'pspf-0065': {
        "basis": 'Accountable material with page/reference numbering; no ISM control addresses numbering of accountable material.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # INFO - pspf-0066
    'pspf-0066': {
        "basis": 'Accountable material handled per special handling requirements; maps to ISM accountable-material handling/supervision controls.',
        "ism": ['ism-0372', 'ism-0373'],
    },
    # INFO - pspf-0067
    'pspf-0067': {
        "basis": 'Email protective marking standard applied; direct ISM email protective-marking controls.',
        "ism": ['ism-0270', 'ism-0271'],
    },
    # INFO - pspf-0068
    'pspf-0068': {
        "basis": 'Recordkeeping metadata protective marking applied to systems; maps to ISM protective-marking-tool controls.',
        "ism": ['ism-0272', 'ism-0332'],
    },
    # INFO - pspf-0069
    'pspf-0069': {
        "basis": "Recordkeeping 'Rights' property for access restriction; closest ISM analogue enforces need-to-know access restriction.",
        "ism": ['ism-1268'],
    },
    # INFO - pspf-0070
    'pspf-0070': {
        "basis": 'Classified discussions only in approved locations; maps to ISM protected-conversation and audio-secure-room controls.',
        "ism": ['ism-0198', 'ism-0232', 'ism-0931'],
    },
    # INFO - pspf-0071
    'pspf-0071': {
        "basis": 'Operational controls for info holdings proportional to value; maps to ISM control selection proportional to system business value.',
        "ism": ['ism-1634', 'ism-1636', 'ism-2005'],
    },
    # INFO - pspf-0072
    'pspf-0072': {
        "basis": 'Auditable register for TOP SECRET/accountable material; maps to ISM CISO system register and TOP SECRET authorisation controls.',
        "ism": ['ism-1966', 'ism-1968'],
    },
    # INFO - pspf-0073
    'pspf-0073': {
        "basis": 'OFFICIAL/classified info disposed securely per ISM; direct ISM media/IT-equipment disposal processes.',
        "ism": ['ism-0374', 'ism-0378', 'ism-1550'],
    },
    # INFO - pspf-0074
    'pspf-0074': {
        "basis": 'Classified info destroyed after retention requirements; maps to ISM media destruction and sanitisation controls.',
        "ism": ['ism-0350', 'ism-0363'],
    },
    # INFO - pspf-0075
    'pspf-0075': {
        "basis": 'External access to classified info only with clearance and need-to-know; maps to ISM screening/clearance and need-to-know access.',
        "ism": ['ism-0434', 'ism-1268'],
    },
    # INFO - pspf-0076
    'pspf-0076': {
        "basis": 'Cth/State/Territory MoU applied when sharing with state agencies; no ISM control addresses intergovernmental data-sharing protocols.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # INFO - pspf-0077
    'pspf-0077': {
        "basis": 'Agreement establishing handling requirements before sharing outside gov; maps to ISM contractual security-requirement and shared-responsibility duties.',
        "ism": ['ism-0072', 'ism-1569'],
    },
    # INFO - pspf-0078
    'pspf-0078': {
        "basis": 'Meet provisions on security in international agreements; maps to ISM contractual/shared-responsibility controls reflecting agreed protections.',
        "ism": ['ism-0072', 'ism-1569'],
    },
    # INFO - pspf-0079
    'pspf-0079': {
        "basis": 'Classified info shared with foreign entity protected by legislative/international provision; maps to ISM contractual/shared-responsibility protections.',
        "ism": ['ism-0072', 'ism-1569'],
    },
    # INFO - pspf-0080
    'pspf-0080': {
        "basis": 'AUSTEO never shared with non-Australian citizen; maps to ISM AUSTEO/AGAO/REL data-handling and foreign-national access controls.',
        "ism": ['ism-0269', 'ism-0411', 'ism-0420'],
    },
    # INFO - pspf-0081
    'pspf-0081': {
        "basis": 'AGAO not shared with non-Australian citizen except listed; maps to ISM AUSTEO/AGAO data handling and foreign-national access controls.',
        "ism": ['ism-0269', 'ism-0420'],
    },
    # INFO - pspf-0082
    'pspf-0082': {
        "basis": 'Foreign entity info safeguarded per international agreement; maps to ISM contractual/shared-responsibility protections.',
        "ism": ['ism-0072', 'ism-1631'],
    },
    # INFO - pspf-0083
    'pspf-0083': {
        "basis": 'Classified info shared with foreign non-gov stakeholder protected by provision; maps to ISM contractual/shared-responsibility protections.',
        "ism": ['ism-0072', 'ism-1569'],
    },
    # TECH - pspf-0084
    'pspf-0084': {
        "basis": 'ISM cyber security principles applied across system lifecycle; anchors to ISM lifecycle control-selection/development/hardening obligations.',
        "ism": ['ism-0401', 'ism-1634'],
    },
    # TECH - pspf-0085
    'pspf-0085': {
        "basis": 'ISM controls applied on a risk-based approach; maps to ISM risk-based control selection duties.',
        "ism": ['ism-0009', 'ism-1634'],
    },
    # TECH - pspf-0086
    'pspf-0086': {
        "basis": 'Authorising Officer authorises system to operate; direct ISM authorisation-to-operate duty.',
        "ism": ['ism-0027', 'ism-1634'],
    },
    # TECH - pspf-0087
    'pspf-0087': {
        "basis": 'Authorisation decisions based on ISM risk-based approach; maps to ISM ATO and security-assessment-report duties.',
        "ism": ['ism-0027', 'ism-1563'],
    },
    # TECH - pspf-0088
    'pspf-0088': {
        "basis": 'System authorised to at least highest classification processed; maps to ISM ATO and control-selection per classification.',
        "ism": ['ism-0027', 'ism-1634'],
    },
    # TECH - pspf-0089
    'pspf-0089': {
        "basis": 'Register of authorised systems recording ATO details; maps to ISM system-register and system-ownership duties.',
        "ism": ['ism-1525', 'ism-1966'],
    },
    # TECH - pspf-0090
    'pspf-0090': {
        "basis": 'Reassess suitability on significant change; maps to ISM change/configuration management and re-authorisation duties.',
        "ism": ['ism-0027', 'ism-0912'],
    },
    # TECH - pspf-0093
    'pspf-0093': {
        "basis": 'ASD temporary mitigations for legacy IT; maps to ISM cessation-of-support and mitigation controls.',
        "ism": ['ism-1501', 'ism-1905'],
    },
    # TECH - pspf-0094
    'pspf-0094': {
        "basis": 'SECRET/below assets stored per security zone; maps to ISM classified-system physical access/zone controls.',
        "ism": ['ism-0810', 'ism-1053'],
    },
    # TECH - pspf-0095
    'pspf-0095': {
        "basis": 'TOP SECRET assets in SCEC-endorsed racks/compartments in Zone 5; maps to ISM classified-system zone/comparment controls.',
        "ism": ['ism-0810', 'ism-1974'],
    },
    # TECH - pspf-0096
    'pspf-0096': {
        "basis": 'Outsourced catastrophic-BIL facilities certified/accredited; maps to ISM outsourced cloud/service assessment and TOP SECRET ATO duties.',
        "ism": ['ism-1570', 'ism-1972'],
    },
    # TECH - pspf-0097
    'pspf-0097': {
        "basis": 'Technology assets disposed securely per ISM; direct ISM IT-equipment disposal/destruction processes.',
        "ism": ['ism-1550', 'ism-1741'],
    },
    # TECH - pspf-0098
    'pspf-0098': {
        "basis": 'Cyber security strategy and uplift plan per ISM and zero-trust culture; direct ISM cyber security strategy duty.',
        "ism": ['ism-0039', 'ism-0720'],
    },
    # TECH - pspf-0099
    'pspf-0099': {
        "basis": 'Patch applications to ML2 (E8); maps to ISM application vulnerability patching controls.',
        "ism": ['ism-1693', 'ism-1901'],
    },
    # TECH - pspf-0100
    'pspf-0100': {
        "basis": 'Patch operating systems to ML2; maps to ISM OS vulnerability patching controls.',
        "ism": ['ism-1143', 'ism-1690'],
    },
    # TECH - pspf-0101
    'pspf-0101': {
        "basis": 'Multi-factor authentication to ML2; direct ISM MFA controls.',
        "ism": ['ism-1504', 'ism-1680'],
    },
    # TECH - pspf-0102
    'pspf-0102': {
        "basis": 'Restrict administrative privileges to ML2; maps to ISM privileged-access and separate-privileged-environment controls.',
        "ism": ['ism-1507', 'ism-1898'],
    },
    # TECH - pspf-0103
    'pspf-0103': {
        "basis": 'Application control to ML2; direct ISM application control duties.',
        "ism": ['ism-1656', 'ism-1870'],
    },
    # TECH - pspf-0104
    'pspf-0104': {
        "basis": 'Restrict Microsoft Office macros to ML2; mapsto ISM Office-macro blocking controls.',
        "ism": ['ism-1488', 'ism-1667'],
    },
    # TECH - pspf-0105
    'pspf-0105': {
        "basis": 'User application hardening to ML2; maps to ISM user application hardening controls.',
        "ism": ['ism-1485', 'ism-1915'],
    },
    # TECH - pspf-0106
    'pspf-0106': {
        "basis": 'Regular back-ups to ML2; maps to ISM backup and restore controls.',
        "ism": ['ism-1511', 'ism-1515'],
    },
    # TECH - pspf-0107
    'pspf-0107': {
        "basis": 'Remaining E8 mitigation strategies considered/implemented; maps to ISM wider mitigation (pentest/logging/firewall) controls.',
        "ism": ['ism-1405', 'ism-2118'],
    },
    # TECH - pspf-0108
    'pspf-0108': {
        "basis": 'Protective DNS service used; direct ISM protective DNS control.',
        "ism": ['ism-1782', 'ism-2017'],
    },
    # TECH - pspf-0109
    'pspf-0109': {
        "basis": 'Cloud Service Providers IRAP-assessed within 24 months; maps to ISM outsourced cloud service assessment.',
        "ism": ['ism-1570', 'ism-1972'],
    },
    # TECH - pspf-0110
    'pspf-0110': {
        "basis": 'Consider and implement IRAP recommendations; maps to ISM provider assessment and remediation duties.',
        "ism": ['ism-1570', 'ism-1971'],
    },
    # TECH - pspf-0111
    'pspf-0111': {
        "basis": 'Classified info securely hosted in certified cloud/hosting; maps to ISM outsourced-cloud register and SECRET/TOP SECRET hosting controls.',
        "ism": ['ism-1529', 'ism-1638'],
    },
    # TECH - pspf-0112
    'pspf-0112': {
        "basis": 'Data Centre Facilities Supplies Panel used; no ISM control governs procurement panel usage.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # TECH - pspf-0114
    'pspf-0114': {
        "basis": 'Gateway capabilities IRAP/ASD assessed within 24 months; maps to ISM gateway assessment duties.',
        "ism": ['ism-1037', 'ism-2019'],
    },
    # TECH - pspf-0115
    'pspf-0115': {
        "basis": 'Vulnerability disclosure program established; direct ISM vulnerability disclosure program duties.',
        "ism": ['ism-1616', 'ism-1717', 'ism-1755'],
    },
    # PER - pspf-0116
    'pspf-0116': {
        "basis": 'Eligibility/suitability of personnel accessing gov resources; maps to ISM employment-screening and system-access-requirements duties.',
        "ism": ['ism-0408', 'ism-0434'],
    },
    # PER - pspf-0117
    'pspf-0117': {
        "basis": 'Identity check to Level 3 assurance; maps to ISM user-identification and access-requirement duties.',
        "ism": ['ism-0414', 'ism-0434'],
    },
    # PER - pspf-0118
    'pspf-0118': {
        "basis": 'Verify biographic info against original records; maps to ISM strong-user-identification duties.',
        "ism": ['ism-0414', 'ism-0432'],
    },
    # PER - pspf-0119
    'pspf-0119': {
        "basis": 'Eligibility to work in Australia and for the gov; no direct ISM control for work-eligibility checks.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0120
    'pspf-0120': {
        "basis": 'Assurance of suitability & agreement to comply before access; maps to ISM access-requirement and briefing duties.',
        "ism": ['ism-0432', 'ism-0434'],
    },
    # PER - pspf-0121
    'pspf-0121': {
        "basis": 'Temporary access requires pre-employment checks and NV1 for TS; maps to ISM temporary/system-access screening controls.',
        "ism": ['ism-0434', 'ism-0441'],
    },
    # PER - pspf-0122
    'pspf-0122': {
        "basis": 'Risk assessment before granting temporary access; maps to ISM temporary-access assessment duty.',
        "ism": ['ism-0432', 'ism-0441'],
    },
    # PER - pspf-0123
    'pspf-0123': {
        "basis": 'Temporary access supervised; maps to ISM temporary-access controls.',
        "ism": ['ism-0441', 'ism-0443'],
    },
    # PER - pspf-0124
    'pspf-0124': {
        "basis": 'Short-term temporary access time-limited; maps to ISM time-limited temporary access controls.',
        "ism": ['ism-0441'],
    },
    # PER - pspf-0125
    'pspf-0125': {
        "basis": 'AVS confirms clearance pack before provisional access; no direct ISM control for vetting-authority procedures.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0126
    'pspf-0126': {
        "basis": 'Temporary access to caveated info only in exceptional circumstances; maps to ISM prohibition on temporary access to caveated systems.',
        "ism": ['ism-0443'],
    },
    # PER - pspf-0127
    'pspf-0127': {
        "basis": 'Undertaking to protect info before temporary access; maps to ISM briefing-before-access and temporary-access duties.',
        "ism": ['ism-0435', 'ism-0441'],
    },
    # PER - pspf-0128
    'pspf-0128': {
        "basis": 'Agreement from other party for temporary access; maps to ISM contractual arrangement for third-party access.',
        "ism": ['ism-0072', 'ism-1073'],
    },
    # PER - pspf-0129
    'pspf-0129': {
        "basis": 'Facilitate personnel access to official information; maps to ISM system access-requirements duties.',
        "ism": ['ism-0408', 'ism-0432'],
    },
    # PER - pspf-0130
    'pspf-0130': {
        "basis": 'Enable appropriate access incl. controlling remote access; maps to ISM access-authorisation and privileged/unprivileged access controls.',
        "ism": ['ism-0407', 'ism-1507'],
    },
    # PER - pspf-0131
    'pspf-0131': {
        "basis": 'Access to classified info only with need-to-know; maps to ISM need-to-know access enforcement.',
        "ism": ['ism-0434', 'ism-1268'],
    },
    # PER - pspf-0132
    'pspf-0132': {
        "basis": 'Personnel security-cleared to appropriate level; maps to ISM screening/clearance-for-access duties.',
        "ism": ['ism-0434', 'ism-1520'],
    },
    # PER - pspf-0133
    'pspf-0133': {
        "basis": 'Access to caveated info meets clearance/suitability; maps to ISM screening/clearance and caveated-system access controls.',
        "ism": ['ism-0434', 'ism-0443'],
    },
    # PER - pspf-0134
    'pspf-0134': {
        "basis": 'Unique user identification/authentication/authorisation; direct ISM user-id/authentication/authorisation-recording duties.',
        "ism": ['ism-0407', 'ism-0414', 'ism-1546'],
    },
    # PER - pspf-0135
    'pspf-0135': {
        "basis": "Risk assessment before working in another entity's facilities; maps to ISM screening and facility/physical-access duties.",
        "ism": ['ism-0434', 'ism-0810'],
    },
    # PER - pspf-0136
    'pspf-0136': {
        "basis": 'Agreement to manage risks of working in another entity; maps to ISM contractual security-requirement duties.',
        "ism": ['ism-0072', 'ism-1571'],
    },
    # PER - pspf-0137
    'pspf-0137': {
        "basis": 'Remote access to TOP SECRET internationally approved only by ASD; no ISM control covers ASD approval of such remote access.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0138
    'pspf-0138': {
        "basis": 'Risk assessment before remote international work; maps to ISM overseas-travel and remote-access advisories.',
        "ism": ['ism-0488', 'ism-1298'],
    },
    # PER - pspf-0139
    'pspf-0139': {
        "basis": 'No remote work where extrajudicial foreign directions risk; no ISM control addresses extrajudicial-direction risk.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0140
    'pspf-0140': {
        "basis": 'Vetting conducted by AGSVA/TSPAV; no ISM control covers security-vetting agency conduct.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0141
    'pspf-0141': {
        "basis": 'Vetting personnel skills maintained; no ISM control; closest is cyber expertise-building duty.',
        "ism": ['ism-2002'],
    },
    # PER - pspf-0142
    'pspf-0142': {
        "basis": 'New clearance conditions before sponsoring existing clearance; no ISM control for clearance sponsorship.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0143
    'pspf-0143': {
        "basis": 'Exceptional business requirement/risk assessment before sponsorship transfer; no ISM control for clearance sponsorship.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0144
    'pspf-0144': {
        "basis": 'AVS issues clearance only when sponsored; no ISM control for clearance issuance.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0145
    'pspf-0145': {
        "basis": 'Positions requiring clearance identified and level documented; no ISM control for position classification.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0146
    'pspf-0146': {
        "basis": 'Each person in identified position holds valid clearance; maps to ISM clearance-for-access duty.',
        "ism": ['ism-0434'],
    },
    # PER - pspf-0147
    'pspf-0147': {
        "basis": 'Citizenship confirmed & screening before seeking clearance; maps to ISM screening duty prior to access.',
        "ism": ['ism-0434'],
    },
    # PER - pspf-0148
    'pspf-0148': {
        "basis": 'Exceptional need/risk assessment before citizenship waiver; no ISM control for citizenship waivers.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0149
    'pspf-0149': {
        "basis": 'AA approves citizenship waiver and records it; no ISM control for waiver approvals.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0150
    'pspf-0150': {
        "basis": 'Risk assessment before checkable-background eligibility waiver; no ISM control for eligibility waivers.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0151
    'pspf-0151': {
        "basis": 'AA approves checkable-background waiver; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0152
    'pspf-0152': {
        "basis": 'AVS informs risk assessment and issues clearance only on waiver; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0153
    'pspf-0153': {
        "basis": 'Informed consent to collect/use/disclose personal info; no ISM control for privacy-consent in vetting.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0154
    'pspf-0154': {
        "basis": 'Assess eligibility/suitability by integrity per Adjudicative Standard; no ISM control for vetting adjudication.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0155
    'pspf-0155': {
        "basis": 'Assess suitability for TSPAV clearance; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0156
    'pspf-0156': {
        "basis": 'Conduct minimum personnel security checks; no ISM control for vetting checks.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0157
    'pspf-0157': {
        "basis": 'Resolve doubt in national interest; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0158
    'pspf-0158': {
        "basis": 'Conditional clearance with conditions accepted by AA/subject; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0159
    'pspf-0159': {
        "basis": 'AVS informs sponsoring entity of concerns; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0160
    'pspf-0160': {
        "basis": 'Procedural fairness in vetting decisions; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0161
    'pspf-0161': {
        "basis": 'AVS reviews conditional clearance conditions annually; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0162
    'pspf-0162': {
        "basis": 'AVS review for cause; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0163
    'pspf-0163': {
        "basis": 'TSPAV implements TSPA Standard; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0164
    'pspf-0164': {
        "basis": 'Sponsoring Entity assesses/monitors ongoing suitability; maps to ISM ongoing personnel-suitability monitoring for access.',
        "ism": ['ism-0432', 'ism-0434'],
    },
    # PER - pspf-0165
    'pspf-0165': {
        "basis": 'Monitor compliance with conditional clearance requirements; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0166
    'pspf-0166': {
        "basis": 'Monitor compliance with clearance maintenance obligations; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0167
    'pspf-0167': {
        "basis": 'Sponsoring Entity shares relevant concern info; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0168
    'pspf-0168': {
        "basis": 'Annual security check with cleared personnel; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0169
    'pspf-0169': {
        "basis": 'Review waiver conditions periodically; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0170
    'pspf-0170': {
        "basis": 'Monitor/manage TSPAV holders per TSPA Standard; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0171
    'pspf-0171': {
        "basis": 'AVS revalidates minimum checks for revalidation; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0172
    'pspf-0172': {
        "basis": 'AVS reassesses suitability by integrity; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0173
    'pspf-0173': {
        "basis": 'TSPAV reassesses suitability by trustworthiness; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0174
    'pspf-0174': {
        "basis": 'Resolve doubt in national interest on revalidation; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0175
    'pspf-0175': {
        "basis": 'Revalidation completed before due date; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0176
    'pspf-0176': {
        "basis": 'AVS shares concern info so Sponsor can suspend/limit access; maps to ISM suspension-of-access duty.',
        "ism": ['ism-0430'],
    },
    # PER - pspf-0177
    'pspf-0177': {
        "basis": 'Sponsor shares concern info with AVS; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0178
    'pspf-0178': {
        "basis": 'AVS shares concern info with Sponsor; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0179
    'pspf-0179': {
        "basis": 'AVS assesses/responds to concern info; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0180
    'pspf-0180': {
        "basis": 'NV2+ holders receive international travel briefings; maps to ISM before-travel advisories for mobile devices.',
        "ism": ['ism-1298', 'ism-1554'],
    },
    # PER - pspf-0181
    'pspf-0181': {
        "basis": 'Advise security practitioners before separation; no ISM control for separation advisory.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0182
    'pspf-0182': {
        "basis": 'Inform separating personnel of ongoing security obligations; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0183
    'pspf-0183': {
        "basis": 'Provide security info on transfer to another entity; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0184
    'pspf-0184': {
        "basis": 'Report security concerns to ASIO; no ISM control for ASIO referral.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0185
    'pspf-0185': {
        "basis": 'Risk assessment where separation incomplete; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0186
    'pspf-0186': {
        "basis": 'Withdraw access on separation/transfer; maps to ISM suspension-of-access and session/credential termination.',
        "ism": ['ism-0430', 'ism-1591'],
    },
    # PER - pspf-0187
    'pspf-0187': {
        "basis": 'Advise AVS of clearance-holder separation; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PER - pspf-0188
    'pspf-0188': {
        "basis": 'AVS manages clearance status changes/records; no ISM control.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PHYS - pspf-0189
    'pspf-0189': {
        "basis": 'Protective security integrated into facility lifecycle; maps to ISM physical-security controls for classified systems/facilities.',
        "ism": ['ism-0164', 'ism-1973'],
    },
    # PHYS - pspf-0190
    'pspf-0190': {
        "basis": 'Facility security plan developed; no ISM control mandates a physical facility security plan.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PHYS - pspf-0191
    'pspf-0191': {
        "basis": 'Site selection factors for facilities; no ISM control addresses facility site-selection.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PHYS - pspf-0192
    'pspf-0192': {
        "basis": 'Secure/control access to highest risk level per security zone; maps to ISM classified-system security-zone controls.',
        "ism": ['ism-0810', 'ism-1973'],
    },
    # PHYS - pspf-0193
    'pspf-0193': {
        "basis": 'Facilities constructed per ASIO Technical Notes; maps to ISM classified-system zone/physical-access controls.',
        "ism": ['ism-0810', 'ism-1974'],
    },
    # PHYS - pspf-0194
    'pspf-0194': {
        "basis": 'Zone 2-5 facilities per ASIO TN 1/15 and 5/12; maps to ISM classified-system zone controls.',
        "ism": ['ism-0810', 'ism-1973'],
    },
    # PHYS - pspf-0195
    'pspf-0195': {
        "basis": 'Facilities operated/maintained per security zones; maps to ISM classified-system physical-access controls.',
        "ism": ['ism-1053', 'ism-1973'],
    },
    # PHYS - pspf-0196
    'pspf-0196': {
        "basis": 'Zones 1-4 certified before operational use; no ISM control covers security-zone certification.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PHYS - pspf-0197
    'pspf-0197': {
        "basis": 'Zone 5 TOP SECRET areas certified by ASIO-T4; no ISM control covers zone certification.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PHYS - pspf-0198
    'pspf-0198': {
        "basis": 'Zones 1-5 accredited before operational use; no ISM control covers zone accreditation.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PHYS - pspf-0199
    'pspf-0199': {
        "basis": 'SCIF areas accredited by ASD; no ISM control covers SCIF accreditation.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PHYS - pspf-0200
    'pspf-0200': {
        "basis": 'Physical measures prevent inoperable/unauthorised access to resources; maps to ISM physical-access and IT-equipment securing controls.',
        "ism": ['ism-0161', 'ism-1053', 'ism-1973'],
    },
    # PHYS - pspf-0201
    'pspf-0201': {
        "basis": 'Physical measures commensurate with business impact level; maps to ISM classified-system physical-access controls.',
        "ism": ['ism-0810', 'ism-1974'],
    },
    # PHYS - pspf-0202
    'pspf-0202': {
        "basis": 'Physical measures to minimise harm to people; no ISM control addresses physical harm prevention.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PHYS - pspf-0203
    'pspf-0203': {
        "basis": 'Containers/safes/vaults per zone and BIL; maps to ISM classified-system physical-access/container controls.',
        "ism": ['ism-0810', 'ism-1973'],
    },
    # PHYS - pspf-0204
    'pspf-0204': {
        "basis": 'Perimeter doors/hardware per physical measures; no ISM control specifies perimeter door hardware.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PHYS - pspf-0205
    'pspf-0205': {
        "basis": 'Control access by authorised personnel to Zones 1-5; maps to ISM classified-system access controls.',
        "ism": ['ism-0810', 'ism-1973'],
    },
    # PHYS - pspf-0206
    'pspf-0206': {
        "basis": 'Control visitor access to Zones 1-5; maps to ISM classified-system visitor/access controls.',
        "ism": ['ism-1053', 'ism-1973'],
    },
    # PHYS - pspf-0207
    'pspf-0207': {
        "basis": 'AA/CSO approves ongoing access for non-engaged people based on clearance; maps to ISM screening/clearance and facility access controls.',
        "ism": ['ism-0434', 'ism-0810'],
    },
    # PHYS - pspf-0208
    'pspf-0208': {
        "basis": 'Unauthorised access controlled via alarm systems; maps to ISM classified-system physical-access controls.',
        "ism": ['ism-0164', 'ism-1053', 'ism-1973'],
    },
    # PHYS - pspf-0209
    'pspf-0209': {
        "basis": 'Security guard arrangements; no ISM control specifies security-guard arrangements.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # PHYS - pspf-0210
    'pspf-0210': {
        "basis": 'Technical surveillance countermeasures established; maps to ISM emanation-security doctrine/risk-assessment controls.',
        "ism": ['ism-1884', 'ism-1885'],
    },
    # TECH - pspf-0211
    'pspf-0211': {
        "basis": 'Technology Asset Stocktake and TSRMP for internet-facing estate; maps to ISM system/IT-equipment register and continuous oversight duties.',
        "ism": ['ism-0336', 'ism-1525', 'ism-1966'],
    },
    # TECH - pspf-0212
    'pspf-0212': {
        "basis": 'Post-quantum crypto algorithms on new cryptographic equipment; direct ISM post-quantum algorithm and transition controls.',
        "ism": ['ism-1917', 'ism-1990'],
    },
    # TECH - pspf-0213
    'pspf-0213': {
        "basis": 'CISO reports cyber risk at Audit Committee and on uplift progress; direct ISM CISO reporting-to-committee duty.',
        "ism": ['ism-0718', 'ism-0724', 'ism-1918'],
    },
    # TECH - pspf-0214
    'pspf-0214': {
        "basis": 'Digital infrastructure protected by gateway capability; maps to ISM gateway implementation across security domains.',
        "ism": ['ism-0628', 'ism-2019'],
    },
    # TECH - pspf-0215
    'pspf-0215': {
        "basis": 'Participate in ASD Cyber Security Partnership Program and notify risk change; maps to ISM duty to report security matters to ASD.',
        "ism": ['ism-0140'],
    },
    # TECH - pspf-0216
    'pspf-0216': {
        "basis": 'Connect to ASD Cyber Threat Intelligence Sharing platform; no ISM control mandates joining an ASD threat-intel platform.',
        "ism": [],
        "no_direct_ism_anchor": True,
    },
    # TECH - pspf-0217
    'pspf-0217': {
        "basis": 'Declared Systems of Government Significance protected; maps to ISM ATO and control-selection for high-criticality systems.',
        "ism": ['ism-0027', 'ism-1968'],
    },
    # PER - pspf-0218
    'pspf-0218': {
        "basis": 'No temporary/provisional access during vetting; maps to ISM temporary-access restriction controls.',
        "ism": ['ism-0441', 'ism-0443'],
    },
    # GOV - pspf-0219
    'pspf-0219': {
        "basis": 'Awareness training on foreign interference/espionage/cultivation; maps to ISM awareness training and online-behaviour advisories.',
        "ism": ['ism-0252', 'ism-0817', 'ism-0820'],
    },
    # RISK - pspf-0220
    'pspf-0220': {
        "basis": 'Policy prohibiting publicising clearance/classified status online; maps to ISM online-behaviour policy/advisory controls.',
        "ism": ['ism-0820', 'ism-0821', 'ism-2104'],
    },
    # TECH - pspf-0221
    'pspf-0221': {
        "basis": 'Commonwealth Technology Standard applied when authorising up to SECRET; maps to ISM ATO and system-authorisation duties.',
        "ism": ['ism-0027', 'ism-1634'],
    },
    # TECH - pspf-0222
    'pspf-0222': {
        "basis": 'Policy on sharing risk assessments with Centralised Risk Sharing Capability; maps to ISM cyber supply chain risk sharing/duties.',
        "ism": ['ism-1567', 'ism-1882'],
    },
    # TECH - pspf-0223
    'pspf-0223': {
        "basis": 'Post-quantum cryptography transition plan; direct ISM post-quantum transition-planning duty.',
        "ism": ['ism-1917', 'ism-2073'],
    },
}


def verify_crosswalk_against_catalog(ism_ids):
    """Return a list of problems resolving the crosswalk against a supplied set
    of ISM catalogue control ids (empty list = all clean).

    Checks that (a) every referenced ISM id literally exists in the catalogue,
    and (b) each PSPF entry is internally consistent (no-anchor entries carry
    no ISM ids; anchored entries carry at least one).
    """
    have = set(ism_ids)
    problems = []
    for pspf_control_id in sorted(PSPF_ISM_CROSSWALK):
        entry = PSPF_ISM_CROSSWALK[pspf_control_id]
        anchor = entry.get("no_direct_ism_anchor", False)
        refs = entry.get("ism", [])
        missing = [cid for cid in refs if cid not in have]
        if missing:
            problems.append(f"{pspf_control_id}: ism ids not in catalogue: {missing}")
        if anchor and refs:
            problems.append(f"{pspf_control_id}: flagged no_direct_ism_anchor but lists ISM ids {refs}")
        if not anchor and not refs:
            problems.append(f"{pspf_control_id}: no ISM ids and no no_direct_ism_anchor flag")
    return problems
