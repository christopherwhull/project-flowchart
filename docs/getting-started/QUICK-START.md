# Quick Start Guide

**5-Minute Onboarding for Project Managers & Technical Leads**

Welcome to the ITIL Project Flowchart & Governance Framework. This guide gets you oriented in under five minutes so you know where you are, which gate comes next, and which document to open.

---

## 1. What Is a Project Flowchart?

A **project flowchart** is an end-to-end governance map that connects business approval, architecture design, change management, and production handover into one repeatable lifecycle. Instead of guessing which sign-off is needed or when to engage CAB, Security, or Operations, the flowchart defines:

- **Clear phases** aligned with ITIL Service Lifecycle stages
- **Explicit decision gates** (Gate 0 through Operational Handover) with entry/exit criteria
- **Role-based accountability** so nothing falls between Project Management, Architecture, and Operations

---

## 2. The 4 ITIL Phases in 60 Seconds

| Phase | Core Question | Key Deliverables | Exit Gate |
| :--- | :--- | :--- | :--- |
| **1. Strategy & Initiation** | *Should we do this?* | Business Case, High-Level Scope, Budget Estimate | **Gate 0** (Business Case Approval) |
| **2. Design & Architecture** | *How will we build it safely?* | Architecture Impact Assessment (AIA), Low-Level Design (LLD), Security & DR Review | **DESIGN GATE 1** (AIA) & **DESIGN GATE 2** (LLD) |
| **3. Build, Test & Change** | *Is it ready for production?* | Build & Unit Test, Acceptance Tests, RFC / CAB Submission, Readiness Review | **Gate 2** (CAB) & **Readiness Gate** |
| **4. Deploy & Handover** | *Is it running and supported?* | Production Cutover, Hypercare, Post-Implementation Review (PIR), Ops Handover | **Operational Handover** |

```
[Phase 1: Strategy] ──► (Gate 0) ──► [Phase 2: Design] ──► (DG1: AIA) ──► (DG2: LLD)
                                                                              │
[Phase 4: Deploy & Handover] ◄── (Readiness Gate) ◄── (Gate 2: CAB) ◄── [Phase 3: Build & Test]
```

---

## 3. Which Guide Do I Need? (Decision Tree)

Use this quick decision tree to jump straight to the right document:

- **Just starting a new project?**
  - Need to understand the gates and sign-offs? → [Governance Checklist Master](../guide/GOVERNANCE-CHECKLIST-MASTER.md)
  - Need to identify who must approve what? → [Stakeholder Engagement Plan](../guide/STAKEHOLDER-ENGAGEMENT-PLAN.md)
- **In Design (AIA / LLD)?**
  - Need to track technical, schedule, or vendor risks? → [Risk Management Guide](../guide/RISK-MANAGEMENT-GUIDE.md)
- **Preparing for CAB or Production Cutover?**
  - Need final gate verification before go-live? → [Governance Checklist Master](../guide/GOVERNANCE-CHECKLIST-MASTER.md) (Gate 2 & Readiness Gate)
- **Managing an active issue or escalation?**
  - Need Green/Yellow/Red thresholds and escalation paths? → [Risk Management Guide](../guide/RISK-MANAGEMENT-GUIDE.md) & [Stakeholder Engagement Plan](../guide/STAKEHOLDER-ENGAGEMENT-PLAN.md)

---

## 4. Common Scenarios

### Scenario A: Citrix VDI / End-User Computing Rollout
- **Focus:** Capacity sizing, MFA/security posture, pilot group acceptance testing, and Service Desk readiness.
- **Critical Gates:** DESIGN GATE 1 (AIA for authentication & network impact), Acceptance Tests (pilot user sign-off), Readiness Gate (Service Desk KB & runbooks).

### Scenario B: Cloud Migration (Lift-and-Shift or Re-architect)
- **Focus:** Network connectivity (ExpressRoute/Direct Connect/VPN), IAM/security boundaries, DR/RTO/RPO validation, and cutover rollback plan.
- **Critical Gates:** DESIGN GATE 2 (LLD with exact IP/routing/security rules), Gate 2 (CAB approval for cutover window), Readiness Gate (DR failover verified).

### Scenario C: Application Release / Major Upgrade
- **Focus:** Backward compatibility, database schema migration, load/performance testing, and hypercare support.
- **Critical Gates:** Acceptance Tests (automated + UAT), Gate 2 (CAB RFC with tested backout plan).

---

## 5. Where to Find Help

| Need | Where to Go |
| :--- | :--- |
| **Printable Gate Checklists** | [Governance Checklist Master](../guide/GOVERNANCE-CHECKLIST-MASTER.md) |
| **RACI & Communication Templates** | [Stakeholder Engagement Plan](../guide/STAKEHOLDER-ENGAGEMENT-PLAN.md) |
| **Risk Register & Escalation Triggers** | [Risk Management Guide](../guide/RISK-MANAGEMENT-GUIDE.md) |
| **Project-Specific Questions** | Contact your assigned **Project Manager**, **Enterprise Architect**, or **Change Manager (CAB)** |
