# Creating a Project Plan

A **Project Plan** translates scope, architecture, and governance gates into an executable schedule with clear ownership, dependencies, and risk buffers. In this framework, the project plan is structured around the **4 ITIL 4 / Project Phases** so that engineering delivery, procurement, and change control stay synchronized.

---

## 1. Overview & Alignment with the 4 Project Phases

| Phase | Primary Objective | Key Planning Outputs | Exit Gate |
| :--- | :--- | :--- | :--- |
| **1. Initiation & Discovery** | Validate business case, scope, and technical constraints | PM-to-Engineering Handoff Questionnaire, High-Level Design (HLD), initial BOM | **Gate 1:** Scope & Budget Approval |
| **2. Planning & Design** | Finalize Low-Level Design (LLD), WBS, schedule, and procurement | Detailed WBS, Critical Path schedule, RACI matrix, Change Requests (RFCs) | **Gate 2:** Design & Readiness Sign-Off |
| **3. Execution & Implementation** | Procure, stage, rack/stack, configure, and validate | Lab/staging test results, cutover runbook, production deployment | **Gate 3:** Implementation & UAT Sign-Off |
| **4. Closure & Handover** | Transition to Operations, document as-built, close RFCs | As-built diagrams, CMDB/IPAM updates, Lessons Learned, Ops handover | **Gate 4:** Operational Acceptance |

---

## 2. Work Breakdown Structure (WBS) & Milestone Schedule

Use the following WBS template as a baseline for infrastructure and network projects. Adjust durations based on vendor lead times and change-window availability.

| WBS ID | Work Package / Milestone | Phase | Target Duration | Deliverable / Evidence |
| :--- | :--- | :--- | :--- | :--- |
| **1.0** | **Initiation & Requirements** | Phase 1 | Week 1 | Signed Charter & Handoff Questionnaire |
| 1.1 | Complete PM-to-Engineering Handoff | Phase 1 | 2–3 days | Completed questionnaire & constraints log |
| 1.2 | Site / Rack / Power / Cooling Survey | Phase 1 | 2–3 days | Survey checklist & capacity sign-off |
| **2.0** | **Design & Procurement** | Phase 2 | Weeks 2–4 | Approved LLD & Purchase Orders |
| 2.1 | Low-Level Design (LLD) & IP/VLAN Plan | Phase 2 | 5 days | Peer-reviewed LLD & Visio topology |
| 2.2 | Bill of Materials (BOM) & PO Release | Phase 2 | 3 days | Approved POs & vendor delivery ETAs |
| 2.3 | Submit Change Requests (CAB / RFC) | Phase 2 | 2 days | Logged RFCs with rollback plans |
| **3.0** | **Staging, Build & Cutover** | Phase 3 | Weeks 5–8 | Operational & Validated System |
| 3.1 | Hardware Receipt, Burn-in & Staging | Phase 3 | 5 days | Asset tags, OS/firmware baseline, lab test |
| 3.2 | Physical Rack, Stack & Cabling | Phase 3 | 2–3 days | L1/L2 verification & optical power checks |
| 3.3 | Production Cutover & Validation | Phase 3 | 1–2 days | Cutover checklist, ping/BGP/VIP tests |
| **4.0** | **Closure & Operational Handover** | Phase 4 | Week 9 | Ops-Ready Documentation |
| 4.1 | As-Built Diagrams & CMDB/IPAM Sync | Phase 4 | 2 days | Updated Visio, SolarWinds/monitoring, CMDB |
| 4.2 | Post-Implementation Review (PIR) | Phase 4 | 1 day | Lessons Learned & Gate 4 sign-off |

---

## 3. Dependencies, Critical Path & Lead-Time Buffers

### Critical Path Drivers
1. **Hardware & Circuit Lead Times:** Long-lead items (switches, firewalls, optics, WAN circuits) almost always sit on the critical path. Place POs immediately after Gate 1/2.
2. **Change Advisory Board (CAB) Freeze Windows:** Production cutovers require approved RFCs. Factor in weekly CAB lead times (typically 5–10 business days) and holiday/quarter-end change freezes.
3. **Cross-Team Prerequisites:** Power/cooling readiness, firewall rule approvals, and DNS/IPAM reservations must complete before physical cutover.

### Recommended Lead-Time Buffers
- **Procurement Buffer:** Add **+20% buffer** (minimum 1–2 weeks) on vendor-quoted hardware/circuit ETAs.
- **Staging & Burn-In Buffer:** Reserve **3–5 business days** between hardware delivery and rack/stack to catch DOA optics/PSUs and validate firmware.
- **Cutover Contingency:** Schedule maintenance windows with a **25% time buffer** for rollback execution if validation fails.

---

## 4. Resource & RACI Summary

| Activity | Project Manager (PM) | Network / Systems Eng | Facilities / DC Ops | Security / CAB | Operations (NOC) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Scope & Handoff Questionnaire** | **A / R** | **C** | **I** | **I** | **I** |
| **LLD, IPAM & Cutover Runbook** | **A** | **R** | **C** | **C** | **I** |
| **Physical Rack, Power & Cabling** | **A** | **C** | **R** | **I** | **I** |
| **Configuration & Staging Tests** | **I** | **R** | **I** | **C** | **C** |
| **CAB Approval & Risk Sign-Off** | **R** | **C** | **I** | **A** | **I** |
| **Production Cutover & Validation** | **A** | **R** | **C** | **I** | **C** |
| **As-Built & Ops Handover** | **A** | **R** | **I** | **I** | **R** |

> **Legend:** **R** = Responsible (does the work) | **A** = Accountable (final sign-off) | **C** = Consulted | **I** = Informed

---

## 5. Gate Sign-Off & Change Control Integration

- **Gate 1 (Initiation → Planning):** Requires completed [PM-to-Engineering Handoff Questionnaire](PM-TO-ENGINEERING-HANDOFF-QUESTIONNAIRE.md) and confirmed budget/sponsor.
- **Gate 2 (Planning → Execution):** Requires peer-reviewed LLD, confirmed hardware ETAs, and submitted RFCs.
- **Gate 3 (Execution → Closure):** Requires passed staging/UAT tests, zero P1/P2 defects, and verified rollback readiness.
- **Gate 4 (Closure):** Requires as-built documentation, monitoring/alerting active, and Operations acceptance.

---

## 6. Related Templates & Resources

- **PM Handoff:** [PM-to-Engineering Handoff Questionnaire](PM-TO-ENGINEERING-HANDOFF-QUESTIONNAIRE.md)
- **Project Templates:**
  - [Rack Build](../templates/rack-build.md)
  - [Data Center Redo](../templates/data-center-redo.md)
  - [Install an F5 VIP and iRule](../templates/f5-vip-irule.md)
- **Governance & Risk:**
  - [Governance Checklist (Master)](GOVERNANCE-CHECKLIST-MASTER.md)
  - [Risk Management Guide](RISK-MANAGEMENT-GUIDE.md)

## Labor & Design Duration Estimation Rule
- **Total Labor (Hardware Projects):** Typically **33% to 50%** of total spend involving hardware.
- **AIA & LLD Duration:** Approximately **1 week per $50k** in total labor.
