# Questionnaire Structure

The project intake questionnaire is the single source of truth for translating a business or PM request into an executable, 4-phase ITIL network engineering workflow.

For the full fillable handoff template, see [PM-TO-ENGINEERING-HANDOFF-QUESTIONNAIRE.md](../../PM-TO-ENGINEERING-HANDOFF-QUESTIONNAIRE.md).

## Mapping to the 4 ITIL Phases

| Phase | Questionnaire Sections | Primary Output |
| :--- | :--- | :--- |
| **1. Initiation & Intake** | Project Metadata, Business Drivers, Stakeholders, Target Dates | Intake ticket, initial risk tier, assigned lead engineer |
| **2. Design & Planning (AIA / LLD)** | Architecture & Topology, IP/DNS/Routing, Security & Firewall, Load Balancing (F5/ADC) | Application Impact Assessment (AIA), Low-Level Design (LLD), Visio topology |
| **3. Build & Change (CAB)** | Implementation Tasks, Pre-Checks, Backout Plan, Maintenance Window | Approved Change Request (CRQ), staged configurations, test results |
| **4. Cutover & Validation** | Cutover Runbook, Smoke Tests, Monitoring/Alerting, Handover to Ops | Verified production cutover, updated CMDB/IPAM, operational sign-off |

## Required Fields

Every intake submission must include the following baseline fields before Engineering can accept the handoff:

- **Project & Sponsor:** Project name, ID/cost center, PM name, and business owner.
- **Target Timeline:** Requested UAT date, production cutover window, and any hard regulatory or commercial deadlines.
- **Connectivity & Flows:** Source/destination IPs or subnets, protocols/ports, bandwidth/latency requirements, and external/third-party dependencies.
- **Availability & Security:** SLA tier, redundancy expectations (active/active vs. active/standby), TLS/certificate requirements, and data classification.
- **Operational Ownership:** Day-2 support team, monitoring/alerting contacts, and escalation path.

## Complexity & Risk Scoring

Intake responses are scored across four dimensions to determine the required review depth and CAB lead time:

1. **Blast Radius (1–3):** Single-app/VIP (1), multi-tier/campus (2), or core/WAN/multi-region (3).
2. **Security & Compliance (1–3):** Internal only (1), DMZ/partner-facing (2), or PCI/HIPAA/public internet edge (3).
3. **Change Reversibility (1–3):** Instant rollback via VIP/route toggle (1), staged config rollback (2), or schema/DNS/ISP cutover with propagation delay (3).
4. **Cross-Team Dependencies (1–3):** Network-only (1), Network + Server/App (2), or Network + Security + Cloud + Carrier (3).

- **Score 4–6 (Standard / Low Risk):** Expedited LLD review; standard CAB window.
- **Score 7–9 (Moderate Risk):** Full AIA + peer-reviewed LLD; formal CAB presentation required.
- **Score 10–12 (High Risk):** Executive/Architecture Review Board (ARB) sign-off, mandatory dress rehearsal, and dedicated war-room cutover.
