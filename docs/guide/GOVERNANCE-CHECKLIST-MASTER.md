# Governance Checklist Master

**Printable Gate Checklists & Sign-Off Sheets**

Use this master checklist to verify entry/exit criteria at every governance gate. Print or export the relevant section for formal gate review meetings.

---

## 1. Gate 0 Checklist (Business Case Approval)

**Purpose:** Confirm business justification, funding, and strategic alignment before committing design resources.

- [ ] Business problem statement and objectives clearly defined
- [ ] Success metrics / KPIs documented
- [ ] Rough Order of Magnitude (ROM) cost and budget source identified
- [ ] High-level timeline and target delivery window established
- [ ] Executive Sponsor and Project Manager assigned
- [ ] Initial risk assessment completed (high-level blockers identified)
- [ ] Legal, compliance, or regulatory constraints flagged

**Gate 0 Sign-Off**

| Role | Name | Signature | Date |
| :--- | :--- | :--- | :--- |
| **Executive Sponsor** | ________________________ | ________________________ | ____/____/______ |
| **Project Manager** | ________________________ | ________________________ | ____/____/______ |
| **Finance / PMO** | ________________________ | ________________________ | ____/____/______ |

---

## 2. DESIGN GATE 1 Checklist (AIA Approval)

**Purpose:** Validate the Architecture Impact Assessment (AIA) and high-level solution design before detailed engineering.

- [ ] Architecture Impact Assessment (AIA) document completed
- [ ] High-level topology / integration diagram reviewed
- [ ] Security & Identity impact assessed (authentication, encryption, data classification)
- [ ] Network & Infrastructure impact assessed (bandwidth, firewall zones, DNS)
- [ ] Disaster Recovery (RTO/RPO) tier and availability requirements defined
- [ ] Build vs. Buy / Cloud vs. On-Premises decision documented
- [ ] Initial vendor/procurement lead times identified

**DESIGN GATE 1 Sign-Off**

| Role | Name | Signature | Date |
| :--- | :--- | :--- | :--- |
| **Enterprise Architect** | ________________________ | ________________________ | ____/____/______ |
| **Security Architect** | ________________________ | ________________________ | ____/____/______ |
| **Project Manager** | ________________________ | ________________________ | ____/____/______ |

---

## 3. DESIGN GATE 2 Checklist (LLD Approval)

**Purpose:** Approve the Low-Level Design (LLD) so build, procurement, and configuration can proceed without ambiguity.

- [ ] Low-Level Design (LLD) document completed and peer-reviewed
- [ ] Exact IP addressing, VLANs, routing, and firewall rules specified
- [ ] Hardware/software BOM and licensing quantities finalized
- [ ] Monitoring, logging, and alerting requirements defined
- [ ] Backup, restore, and failover procedures documented
- [ ] Test plan (unit, integration, performance, UAT) drafted
- [ ] Open DESIGN GATE 1 conditions/actions resolved

**DESIGN GATE 2 Sign-Off**

| Role | Name | Signature | Date |
| :--- | :--- | :--- | :--- |
| **Lead Engineer / Architect** | ________________________ | ________________________ | ____/____/______ |
| **Operations / Infra Lead** | ________________________ | ________________________ | ____/____/______ |
| **Security Lead** | ________________________ | ________________________ | ____/____/______ |

---

## 4. Gate 2 Checklist (Change Authorization / CAB)

**Purpose:** Obtain formal Change Advisory Board (CAB) authorization before production deployment.

- [ ] Request for Change (RFC) submitted within required lead time
- [ ] Implementation plan with step-by-step sequence and owner per step
- [ ] Tested backout / rollback plan with explicit abort criteria
- [ ] Maintenance window and user impact/downtime communicated
- [ ] Pre-deployment prerequisites verified (backups, staged artifacts, access)
- [ ] Acceptance test results attached (see Section 6)
- [ ] On-call / hypercare support roster confirmed

**Gate 2 (CAB) Sign-Off**

| Role | Name | Signature | Date |
| :--- | :--- | :--- | :--- |
| **Change Manager (CAB Chair)** | ________________________ | ________________________ | ____/____/______ |
| **Technical Implementer** | ________________________ | ________________________ | ____/____/______ |
| **Service Owner** | ________________________ | ________________________ | ____/____/______ |

---

## 5. Readiness Gate Checklist (Go / No-Go)

**Purpose:** Final operational readiness check immediately prior to production cutover or general availability.

- [ ] All Gate 2 (CAB) conditions satisfied
- [ ] Operations runbooks and troubleshooting guides published
- [ ] Service Desk briefed and knowledge base (KB) articles live
- [ ] Monitoring dashboards and alert routing verified in production
- [ ] DR / failover test completed and RTO/RPO met
- [ ] Support escalation matrix and vendor support contacts verified
- [ ] Go/No-Go call scheduled with all required attendees

**Readiness Gate Sign-Off**

| Role | Name | Signature | Date |
| :--- | :--- | :--- | :--- |
| **Operations Manager** | ________________________ | ________________________ | ____/____/______ |
| **Service Desk Lead** | ________________________ | ________________________ | ____/____/______ |
| **Project Manager** | ________________________ | ________________________ | ____/____/______ |

---

## 6. Acceptance Tests Checklist

**Purpose:** Verify functional, performance, security, and operational acceptance prior to Gate 2 (CAB) and Readiness Gate.

- [ ] **Functional / Integration Testing:** All core use cases pass in pre-prod
- [ ] **User Acceptance Testing (UAT):** Business/pilot users sign off on workflows
- [ ] **Performance / Load Testing:** Peak and sustained load targets met
- [ ] **Security Testing:** Vulnerability scan / pen-test findings remediated or accepted
- [ ] **Failover / DR Testing:** Redundancy and recovery verified under load
- [ ] **Defect Triage:** Zero Critical/High open defects; Medium/Low defects documented with workaround

**Acceptance Tests Sign-Off**

| Role | Name | Signature | Date |
| :--- | :--- | :--- | :--- |
| **QA / Test Lead** | ________________________ | ________________________ | ____/____/______ |
| **Business / UAT Owner** | ________________________ | ________________________ | ____/____/______ |
| **Project Manager** | ________________________ | ________________________ | ____/____/______ |
