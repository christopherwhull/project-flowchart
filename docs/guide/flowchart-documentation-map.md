# Project Flowchart Documentation Map

**MASTER REFERENCE: How all infrastructure documentation supports the Project Flowchart**

The Project Flowchart is the CENTER of all project governance. This document maps how all supporting documentation feeds into each phase of the flowchart.

---

## PROJECT FLOWCHART OVERVIEW

```
┌─────────────────────────────────────────────────────────────────┐
│                    PROJECT FLOWCHART                             │
│                  (ITIL 4 Aligned Governance)                     │
└─────────────────────────────────────────────────────────────────┘

PHASE 1: GOVERN & DESIGN
├─ Gate 0: Requirements & Business Case Approved
├─ Design Approval Gate 1: AIA (High-Level) Approved
├─ Design Approval Gate 2: LLD (Detailed) Approved
└─ Gate 1: Design Phase Complete

PHASE 2: AUTHORIZE CHANGE
├─ Procurement & Deployment Planning (timelines, vendors)
├─ Resource & Team Coordination (cross-team sign-off)
└─ Gate 2: Change Authorization Complete

PHASE 3: IMPLEMENT & VALIDATE
├─ Procurement & Delivery
├─ Lab Setup & Testing
├─ Staged Deployment (dev → stg → prod)
├─ Load Testing & Validation
├─ Gate 3: Implementation Complete
└─ User Acceptance (UAT)

PHASE 4: TRANSITION & IMPROVE
├─ Operational Handoff
├─ DR Testing & Validation
├─ Maintenance Windows
├─ Performance Optimization
└─ Gate 4: Project Close-Out
```

---

## PHASE 1: GOVERN & DESIGN

### Purpose
Establish clear requirements, design the solution architecture, and obtain stakeholder buy-in before spending money or committing resources.

### Flowchart Gates

**Gate 0: Requirements & Business Case Approved**
- Business need and drivers documented
- Success criteria defined
- Budget and timeline approved
- Stakeholders identified

📄 **Supporting Documentation:**
- [Project Questionnaire Template](./project-planning.md) - Capture business need, technical specs, compliance requirements
- [Performance Targets & Metrics](./project-performance-targets.md) - Define performance requirements (reference SLA targets by tier)

---

**DESIGN APPROVAL GATE 1: HIGH-LEVEL DESIGN (AIA) APPROVED**

📋 **What Happens:**
- Request for High-Level Design submitted (scope, requirements, timeline)
- Architecture team delivers AIA Design Response (architecture diagram, integration strategy, rough estimates)
- Stakeholders review and approve the high-level approach

📄 **Supporting Documentation:**
- [Design Approval Gate: AIA Phase](./design-approval-gate.md#gate-1-high-level-design-aia---application-integration-architecture)
  - Request for High-Level Design template
  - AIA Design Response template
  - Gate 1 approval criteria
  - Gate 1 auto-reject conditions
- [AIA Skill Set Development](../networking/aia-skill-set.md) - Team composition and deliverables for AIA
- [Performance Targets & Metrics](./project-performance-targets.md) - Reference SLA targets and architecture patterns
- [Cross-Team Coordination Guide](../../../docs/CROSS-TEAM-COORDINATION-GUIDE.md) - How teams review and approve AIA

**Key Decision:** Does the high-level architecture align with business requirements and constraints?
- ✅ YES → Proceed to Detailed Design (LLD)
- ❌ NO → Revise AIA and resubmit
- ⚠️ YES WITH CONDITIONS → Proceed with documented assumptions

---

**DESIGN APPROVAL GATE 2: DETAILED DESIGN (LLD) APPROVED**

📋 **What Happens:**
- Request for Detailed Design submitted (specific requirements, components needed)
- Architecture/Engineering team delivers LLD Design Response (network diagram, BOM, resource plan, testing procedures)
- All stakeholders, infrastructure manager, and security/compliance review and approve detailed plan

📄 **Supporting Documentation:**
- [Design Approval Gate: LLD Phase](./design-approval-gate.md#gate-2-detailed-design-lld---low-level-design)
  - Request for Detailed Design template
  - LLD Design Response template
  - Gate 2 approval criteria
  - Gate 2 auto-reject conditions
- [LLD Skill Set Development](../networking/lld-skill-set.md) - Team composition and deliverables for LLD
- [Infrastructure Tier Configuration Guide](../../../TIER_CONFIGURATION_GUIDE.md) - Reference specific configurations (F5, database, TLS, caching) by tier
- [Performance Targets & Metrics](./project-performance-targets.md) - Reference performance targets and load testing scenarios
- [Procurement & Deployment Delays Guide](../../../Procurement-Deployment-Delays.md) - Timeline management and contingency planning
- [Cross-Team Coordination Guide](../../../docs/CROSS-TEAM-COORDINATION-GUIDE.md) - Multi-team approval process

**Deliverables Required:**
- ✓ Detailed component design (network diagram, IPs, hostnames, models)
- ✓ Bill of Materials (BOM) with costs
- ✓ Resource and personnel plan
- ✓ Detailed timeline with contingency (reference [Procurement Guide](../../../Procurement-Deployment-Delays.md))
- ✓ Testing procedures (reference [Load Testing](./project-performance-targets.md#load-testing-scenarios) and [DR Testing](./project-performance-targets.md#disaster-recovery-testing))
- ✓ Rollback strategy
- ✓ All stakeholder approvals and sign-offs

**Key Decision:** Is the detailed plan executable with available resources and timeline?
- ✅ YES → Proceed to Authorize Change (Phase 2)
- ❌ NO → Revise LLD and resubmit
- ⚠️ YES WITH CONDITIONS → Proceed with risk mitigation plans

---

**Gate 1: Design Phase Complete**
- Both AIA and LLD approved by stakeholders
- Ready to proceed to Authorize Change phase
- Budget and resources committed based on detailed LLD

---

## PHASE 2: AUTHORIZE CHANGE

### Purpose
Plan the implementation work, obtain change approvals, and align all teams before beginning procurement and deployment.

### Flowchart Gates

**Change Planning & Approval**

📋 **What Happens:**
- Procurement team schedules vendor orders (lead times from [Procurement Guide](../../../Procurement-Deployment-Delays.md))
- Cross-functional teams (LB/Firewall, Application, Server, Security) review implementation plan
- Change Advisory Board (CAB) approves the change request
- Resource allocation and team responsibilities confirmed

📄 **Supporting Documentation:**
- [Procurement & Deployment Delays Guide](../../../Procurement-Deployment-Delays.md)
  - 6-phase deployment cycle
  - Delay cascade analysis
  - Timeline management
  - Cost impact calculation
- [Cross-Team Coordination Guide](../../../docs/CROSS-TEAM-COORDINATION-GUIDE.md)
  - Change management workflows
  - Multi-team coordination during planning
  - Conflict resolution
  - SLA agreements between teams
- [Performance Targets & Metrics](./project-performance-targets.md)
  - Reference success criteria and acceptance thresholds
  - Load testing procedures for planning
  - DR testing procedures for planning

**Key Decisions:**
- ✓ Procurement timeline is realistic (all lead times accounted for)
- ✓ Team availability and resource allocation confirmed
- ✓ Change request approved by CAB
- ✓ Risk mitigation plans in place (reference [Design Gate](./design-approval-gate.md))

---

**Gate 2: Change Authorization Complete**
- Change request approved by CAB
- Resources allocated
- Procurement orders placed
- Teams aligned and ready
- Ready to proceed to Implement & Validate phase

---

## PHASE 3: IMPLEMENT & VALIDATE

### Purpose
Execute the implementation, validate the solution meets requirements, and prepare for production use.

### Implementation Steps & Gates

**Step 1: Procurement & Delivery**

📄 **Supporting Documentation:**
- [Procurement & Deployment Delays Guide](../../../Procurement-Deployment-Delays.md)
  - Delivery tracking procedures
  - Receiving and inspection procedures
  - Delay mitigation if delivery slips

**Outcomes:**
- ✓ All equipment received and inspected
- ✓ Delivery timeline met or contingencies activated

---

**Step 2: Lab Setup & Component Validation**

📋 **What Happens:**
- Build test environment matching production topology (from LLD)
- Configure each component to spec (reference [Tier Configuration Guide](../../../TIER_CONFIGURATION_GUIDE.md))
- Validate individual components work as designed
- Document any design adjustments needed

📄 **Supporting Documentation:**
- [Infrastructure Tier Configuration Guide](../../../TIER_CONFIGURATION_GUIDE.md)
  - F5 Load Balancer configurations (health checks, session affinity)
  - Database connection pooling setup
  - TLS/Certificate configuration
  - Caching strategy implementation
- [Design Approval Gate: LLD](./design-approval-gate.md) - Reference detailed component specs from approved LLD

**Outcomes:**
- ✓ Lab environment matches LLD design
- ✓ All components individually validated
- ✓ Configuration templates or playbooks created for reuse

---

**Step 3: Staged Deployment (dev → stg → prod)**

📋 **What Happens:**
- Deploy to development environment first
- Run functional testing and integration tests
- Deploy to staging environment (production-like)
- Run performance testing and load testing
- Deploy to production with contingency for rollback

📄 **Supporting Documentation:**
- [Load Testing Scenarios](./project-performance-targets.md#load-testing-scenarios)
  - Normal Business Day scenario
  - Peak Usage scenario
  - Database Failure scenario
  - Network Latency scenario
  - Geographic Failover scenario
  - Tools and monitoring procedures
  - Pass/fail criteria for each scenario
- [Performance Targets & Metrics](./project-performance-targets.md)
  - Performance baselines for each tier (Small/Medium/Enterprise)
  - Acceptance criteria thresholds
  - Success metrics
- [Cross-Team Coordination Guide](../../../docs/CROSS-TEAM-COORDINATION-GUIDE.md)
  - Multi-team testing coordination
  - Incident response during testing
  - Sign-offs by each team

**Outcomes:**
- ✓ Dev environment validated
- ✓ Stg environment passes load testing (reference [Load Testing](./project-performance-targets.md#load-testing-scenarios))
- ✓ Performance meets targets (reference [Performance Targets](./project-performance-targets.md))
- ✓ User acceptance testing (UAT) complete
- ✓ All teams sign off on production readiness

---

**Step 4: Disaster Recovery Testing & Validation**

📋 **What Happens:**
- Execute DR testing procedures (reference [DR Testing](./project-performance-targets.md#disaster-recovery-testing))
- Validate failover procedures work as designed
- Confirm RTO (Recovery Time Objective) and RPO (Recovery Point Objective) are met
- Document any adjustments needed

📄 **Supporting Documentation:**
- [DR Testing Procedures](./project-performance-targets.md#disaster-recovery-testing)
  - Database failover procedure (20 min)
  - Regional failover procedure (45 min)
  - Complete DC failure recovery (2-4 hours)
  - Network failure / ISP failover (15 min)
  - Annual comprehensive DR exercise
  - Testing checklists and sign-offs
- [Performance Targets & Metrics](./project-performance-targets.md)
  - RTO and RPO targets by tier
  - Disaster recovery success criteria
- [Cross-Team Coordination Guide](../../../docs/CROSS-TEAM-COORDINATION-GUIDE.md)
  - Multi-team coordination during DR testing

**Outcomes:**
- ✓ All DR tests pass (reference [DR Testing](./project-performance-targets.md#disaster-recovery-testing))
- ✓ RTO/RPO meet targets
- ✓ Failover procedures are documented and testable
- ✓ All teams trained on DR procedures

---

**Gate 3: Implementation Complete**
- All functionality deployed and validated
- Performance meets targets (reference [Performance Targets](./project-performance-targets.md))
- Load testing passed (reference [Load Testing](./project-performance-targets.md#load-testing-scenarios))
- DR testing passed (reference [DR Testing](./project-performance-targets.md#disaster-recovery-testing))
- UAT approved by business
- All teams sign off

---

## PHASE 4: TRANSITION & IMPROVE

### Purpose
Hand off to operations, establish ongoing support, and optimize performance based on real-world usage.

### Transition Steps & Gates

**Step 1: Operational Handoff**

📋 **What Happens:**
- Operations team takes over monitoring and support
- Runbooks and procedures documented
- On-call rotation established
- Support process and escalation defined

📄 **Supporting Documentation:**
- [Design Approval Gate: Post-Implementation](./design-approval-gate.md) - Reference implementation procedures and handoff requirements
- [Cross-Team Coordination Guide](../../../docs/CROSS-TEAM-COORDINATION-GUIDE.md)
  - Operational procedures and checklists
  - Escalation procedures
  - On-call responsibilities

**Outcomes:**
- ✓ Operations team trained and ready
- ✓ Runbooks completed
- ✓ Escalation path defined
- ✓ Support contracts in place

---

**Step 2: Maintenance Windows & Ongoing Operations**

📋 **What Happens:**
- Establish maintenance window schedule (monthly, quarterly, as needed)
- Document pre/during/post-maintenance procedures
- Define blackout periods (business hours, holidays, peak times)
- Plan security patching and emergency updates

📄 **Supporting Documentation:**
- [Infrastructure Maintenance Windows](./project-performance-targets.md#infrastructure-maintenance-windows--planned-outages)
  - Maintenance schedules by tier
  - Pre-maintenance procedures
  - During-maintenance monitoring
  - Post-maintenance validation
  - Blackout periods
- [Emergency Security Patching](./project-performance-targets.md#emergency-security-patching--vulnerability-response)
  - Vulnerability response timelines (CVSS-based)
  - Emergency patching procedures
  - Zero-downtime deployment techniques
- [Cross-Team Coordination Guide](../../../docs/CROSS-TEAM-COORDINATION-GUIDE.md)
  - Multi-team coordination during maintenance

**Outcomes:**
- ✓ Maintenance windows scheduled
- ✓ Procedures documented and tested
- ✓ Emergency patching procedures in place
- ✓ Teams trained on maintenance procedures

---

**Step 3: Performance Monitoring & Optimization**

📋 **What Happens:**
- Monitor actual performance against baselines (reference [Performance Targets](./project-performance-targets.md))
- Identify optimization opportunities
- Implement improvements in staged manner
- Validate improvements don't introduce regressions

📄 **Supporting Documentation:**
- [Performance Targets & Metrics](./project-performance-targets.md)
  - Performance baselines and targets
  - Monitoring metrics and thresholds
  - Capacity planning decision trees
- [Cross-Team Coordination Guide](../../../docs/CROSS-TEAM-COORDINATION-GUIDE.md)
  - Performance collaboration procedures
  - Optimization workflow
  - Root cause analysis for performance issues

**Outcomes:**
- ✓ Performance meets or exceeds targets
- ✓ Optimization improvements documented
- ✓ Capacity planning in place for growth

---

**Gate 4: Project Close-Out**
- Handoff to operations complete
- Maintenance procedures established
- Performance meets targets
- All project documentation archived
- Lessons learned documented
- Project formally closed

---

## SPECIAL TOPIC DOCUMENTATION

### Infrastructure Planning for Specific Technologies

**Wireless Infrastructure (Multi-Branch Deployment)**
- [WiFi Infrastructure Assessment Questionnaire](../../../WiFi-Assessment-Questionnaire.md)
  - 13-section questionnaire with automated scoring
  - AP capacity calculator
  - Budget estimation tool
  - Used BEFORE design phase to establish requirements
- [Wireless WAP Deployment Guide](../../../Wireless-WAP-Deployment-Guide.md)
  - Site survey procedures (mobile app-based: Ekahau Eye, WiFi Sweet Spots)
  - Contractor coordination and man lift scheduling
  - Multi-branch rollout scheduling
  - Used DURING implementation phase (Step 3)

**Maps to Flowchart:**
- Gate 0 (Requirements): WiFi Assessment Questionnaire
- Design Phase (AIA/LLD): Wireless WAP Deployment planning
- Phase 3 Step 3 (Implementation): WiFi installation procedures

---

**Guest Services & Network Failover**
- [Guest Portal Testing & ISP Failover Guide](../../../Guest-Portal-ISP-Guide.md)
  - Guest portal testing procedures
  - ISP selection questionnaire
  - Failover configuration options
  - Used in design phase (AIA/LLD) for architecture decisions
  - Used in Phase 3 for load testing and DR testing

**Maps to Flowchart:**
- Design Phase (AIA): ISP selection and failover architecture
- Design Phase (LLD): Guest portal configuration and ISP failover details
- Phase 3 Step 4 (DR Testing): ISP failover testing procedures

---

## DOCUMENTATION MAP BY FLOWCHART PHASE

| Flowchart Phase | Gate/Step | Supporting Documentation |
|---|---|---|
| **PHASE 1: GOVERN & DESIGN** | | |
| Govern & Design | Gate 0: Requirements | [Project Questionnaire](./project-planning.md), [Performance Targets](./project-performance-targets.md) |
| | Design Gate 1: AIA | [Design Approval Gate - AIA](./design-approval-gate.md#gate-1), [AIA Skill Set](../networking/aia-skill-set.md), [Performance Targets](./project-performance-targets.md) |
| | Design Gate 2: LLD | [Design Approval Gate - LLD](./design-approval-gate.md#gate-2), [LLD Skill Set](../networking/lld-skill-set.md), [Tier Configuration](../../../TIER_CONFIGURATION_GUIDE.md), [Procurement Guide](../../../Procurement-Deployment-Delays.md) |
| | Gate 1: Design Complete | All design documentation approved |
| **PHASE 2: AUTHORIZE CHANGE** | | |
| Authorize Change | Planning & Approval | [Procurement Guide](../../../Procurement-Deployment-Delays.md), [Cross-Team Coordination](../../../docs/CROSS-TEAM-COORDINATION-GUIDE.md), [Performance Targets](./project-performance-targets.md) |
| | Gate 2: Change Authorized | All approvals obtained |
| **PHASE 3: IMPLEMENT & VALIDATE** | | |
| Implement & Validate | Step 1: Procurement | [Procurement Guide](../../../Procurement-Deployment-Delays.md) |
| | Step 2: Lab Setup | [Tier Configuration](../../../TIER_CONFIGURATION_GUIDE.md) |
| | Step 3: Staged Deployment | [Load Testing Scenarios](./project-performance-targets.md#load-testing-scenarios), [Performance Targets](./project-performance-targets.md), [Cross-Team Coordination](../../../docs/CROSS-TEAM-COORDINATION-GUIDE.md) |
| | Step 4: DR Testing | [DR Testing Procedures](./project-performance-targets.md#disaster-recovery-testing), [Performance Targets](./project-performance-targets.md) |
| | Gate 3: Implementation Complete | All validation passed |
| **PHASE 4: TRANSITION & IMPROVE** | | |
| Transition & Improve | Step 1: Operational Handoff | [Cross-Team Coordination](../../../docs/CROSS-TEAM-COORDINATION-GUIDE.md) |
| | Step 2: Maintenance Windows | [Maintenance Procedures](./project-performance-targets.md#infrastructure-maintenance-windows--planned-outages), [Security Patching](./project-performance-targets.md#emergency-security-patching--vulnerability-response) |
| | Step 3: Performance Optimization | [Performance Targets](./project-performance-targets.md) |
| | Gate 4: Project Close-Out | All procedures documented and operating |

---

## HOW TO USE THIS MAP

**When starting a new project:**
1. Use Project Flowchart as your CENTER
2. At each gate/step, reference the supporting documentation
3. Ensure all required deliverables are complete before proceeding
4. Use this map to know WHICH documentation applies at WHICH phase

**Example: "We're in the Design phase - what do I need?"**
→ Check PHASE 1 row → Find "Design Gate 1: AIA" → Reference the linked documentation

**Example: "We're deploying to production - what are the procedures?"**
→ Check PHASE 3 row → Find "Step 3: Staged Deployment" → Reference Load Testing and Performance Targets

---

**Last Updated:** 2026-12-18  
**Maintained By:** Project Management & Architecture Team  
**Review Cycle:** Annual or when project framework changes

**KEY PRINCIPLE:** The Project Flowchart is the master template. All other documentation supports and feeds into the flowchart. Never let supporting documentation overshadow the flowchart's governance role.
