# ITIL 4 Terminology Mapping Guide

**Purpose:** This document maps our infrastructure project terminology (AIA, LLD, RFD) to official ITIL 4 Service Management vocabulary, ensuring alignment with industry standards while maintaining clarity for infrastructure teams.

---

## Executive Summary

Our project governance framework uses **hybrid terminology**: infrastructure-specific terms (AIA, LLD) paired with standard ITIL 4 concepts. This guide shows how they align.

**Key Rule:** Our terms are SPECIALIZED implementations of ITIL 4 concepts, not replacements.

---

## 1. Project Phases: Our 4 Phases → ITIL 4 Service Lifecycle

### Our Framework
```
Phase 1: GOVERN & DESIGN
Phase 2: AUTHORIZE CHANGE
Phase 3: IMPLEMENT & VALIDATE
Phase 4: TRANSITION & IMPROVE
```

### ITIL 4 Service Lifecycle Equivalent
```
SERVICE STRATEGY   → Phase 1 (Business Case, Requirements)
SERVICE DESIGN     → Phase 1 (AIA & LLD Design Specs)
SERVICE TRANSITION → Phase 2 & 3 (Change Mgmt, Implementation)
SERVICE OPERATION  → Phase 4 (Handoff, Continual Improvement)
```

### Mapping Table

| Our Phase | ITIL 4 Stage | Key Activities | ITIL 4 Outputs |
|-----------|--------------|-----------------|-----------------|
| **Phase 1a: AIA Design** | Service Strategy + Service Design | High-level architecture, integration strategy | Business Case, Service Charter, Design Specification (high-level) |
| **Phase 1b: LLD Design** | Service Design | Detailed components, BOM, resource plan, testing procedures | Service Design Package (SDP), Detailed Design Specification, Implementation Plan |
| **Phase 2: Authorize Change** | Service Transition (Change Mgmt) | Change Request, CAB review, risk assessment, approval | RFC (Request for Change), Change Advisory Board approval, Change Schedule |
| **Phase 3: Implement & Validate** | Service Transition (Release & Deployment) | Procurement, lab setup, staged deployment, testing, validation | Deployment Plan, Test Results, Service Acceptance Criteria (SAC) sign-off |
| **Phase 4: Transition & Improve** | Service Operation + Continual Service Improvement | Operational handover, documentation, lessons learned | Operational Runbooks, Configuration Management Database (CMDB) updates, Post-Implementation Review (PIR) |

---

## 2. Design Requests: RFD-AIA & RFD-LLD → ITIL 4 Service Requests

### Our Terminology

| Term | Our Definition | Timing |
|------|---|---|
| **RFD-AIA** | Request for (High-Level) Design - Application Integration Architecture | Weeks 2-7 (Phase 1a) |
| **RFD-LLD** | Request for (Detailed) Design - Low-Level Design | Weeks 8-13 (Phase 1b) |

### ITIL 4 Equivalent

**Standard ITIL 4 Term:** Service Request (SR) or Design Request (formal)

| ITIL 4 Concept | Our RFD-AIA | Our RFD-LLD |
|---|---|---|
| **Service Request Type** | Strategic Design Request | Detailed Design Request |
| **Service Design Package (SDP) Phase** | High-Level SDP (Outline) | Complete SDP (Detailed) |
| **Design Specification** | Architecture Overview Specification | Detailed Component Specification |
| **Who Approves** | Architecture Review Board | Service Design Review Board |
| **Approval Gate** | DESIGN GATE 1 (AIA Approved) | DESIGN GATE 2 (LLD Approved) |

### ITIL 4 Mapping for RFD Process

```
ITIL 4: Service Request → Categorization → Prioritization → Fulfillment → Closure

Our Framework:
├─ RFD-AIA (Service Request: Strategic Design)
│  ├─ Category: Architecture Design
│  ├─ Priority: High (gates all downstream work)
│  ├─ Fulfillment: AIA Design → Architecture Review Board → DESIGN GATE 1 Approval
│  └─ Closure: AIA Design Specification approved & signed
│
└─ RFD-LLD (Service Request: Detailed Design)
   ├─ Category: Implementation Design
   ├─ Priority: High (gates procurement & implementation)
   ├─ Fulfillment: LLD Design → Service Design Review → DESIGN GATE 2 Approval
   └─ Closure: LLD Design Package approved & signed
```

---

## 3. Design Approval Gates: Our Gates → ITIL 4 Approval Points

### Our Terminology

| Our Term | Definition | ITIL 4 Equivalent |
|----------|-----------|------------------|
| **DESIGN GATE 1** | AIA (High-Level Design) Approval | Service Design Package (Outline) Approval / Design Review Checkpoint |
| **DESIGN GATE 2** | LLD (Detailed Design) Approval | Service Design Package (Complete) Approval / Design Review Checkpoint |
| **Gate 2 (Change Authorization)** | CAB Approval before implementation | RFC (Request for Change) Approval / Change Advisory Board Decision |

### ITIL 4 Mapping

**Standard ITIL 4 Concept:** Service Design Review and RFC Approval

```
DESIGN GATE 1 (AIA)
├─ ITIL 4 Equivalent: Design Review Checkpoint - Outline Phase
├─ Reviewer: Architecture Review Board (ARB)
├─ Criteria: Architecture aligns with business, stakeholders understand approach
├─ Output: Approved High-Level Design Specification
└─ ITIL 4 Control: "Service Design Quality Assurance"

DESIGN GATE 2 (LLD)
├─ ITIL 4 Equivalent: Design Review Checkpoint - Detailed Phase
├─ Reviewer: Service Design Review Board (SDRB)
├─ Criteria: Components specified, BOM complete, resources realistic, testing plan adequate
├─ Output: Approved Service Design Package (SDP)
└─ ITIL 4 Control: "Service Design Package Approval"

GATE 2 (Change Authorization - CAB)
├─ ITIL 4 Equivalent: Change Advisory Board (CAB) RFC Approval
├─ Reviewer: CAB (Operations, Security, Finance, Procurement, CIO)
├─ Criteria: Change fully documented, risk assessed, resources approved, schedule confirmed
├─ Output: Approved RFC (Request for Change) with CAB sign-off
└─ ITIL 4 Control: "Change Management Process - Approval Stage"
```

---

## 4. Change Management: Our Framework → ITIL 4 Standard

### Our Terminology

| Our Term | Our Definition | ITIL 4 Equivalent |
|----------|---|---|
| **Change Request (CR)** | Formal request to implement approved design | RFC (Request for Change) |
| **CAB Review** | Change Advisory Board reviews CR | CAB Review & Approval Process |
| **Gate 2: Change Authorization** | CAB decision to approve change | RFC Approval / Authorization |
| **Readiness Gate** | Pre-implementation checklist | Readiness Assessment (RA) |
| **Implementation** | Procurement, Lab, Deployment | Release & Deployment Management |
| **Acceptance Tests** | Load testing, DR testing, UAT | Service Acceptance Criteria (SAC) Validation |
| **Operational Handover** | Operations take over support | Service Transition Completion |

### ITIL 4 Change Management Process

```
ITIL 4 Standard Process:
Request for Change (RFC) → CAB Assessment → Approval → Schedule → 
Release & Deployment → Testing → Service Handover → Closure

Our Implementation:
CR (Change Request) → CAB Review & Approval (GATE 2: Change Authorization) → 
Readiness Gate → Implementation (Procurement, Lab, Deployment) → 
Acceptance Tests (Load, DR, UAT) → Operational Handover (Phase 4)
```

### Detailed ITIL 4 Mapping

| ITIL 4 Process Stage | Our Implementation | Our Owners |
|---|---|---|
| **Service Request Fulfillment** | RFD-AIA → AIA Design | Architecture Team |
| **Service Design** | RFD-LLD → LLD Design + SDP | Design Team |
| **Change Management: Submission** | Create Change Request (CR) with approved designs attached | Change Manager |
| **Change Management: Assessment** | CAB Review (Ops, Security, Finance, Procurement, CIO) | CAB Members |
| **Change Management: Approval** | GATE 2: Change Authorization (CAB Decision) | CIO (Final Authority) |
| **Change Management: Implementation** | Readiness Gate → Procurement → Lab → Deployment → Testing | Implementation Team |
| **Change Management: Validation** | Acceptance Tests (Load, DR, UAT, Security) | QA & Testing Team |
| **Service Transition: Closure** | Operational Handover → PIR (Post-Implementation Review) | Operations Team |

---

## 5. Control Points: Our Auto-Reject Criteria → ITIL 4 Governance Controls

### Our Terminology: "Auto-Reject Criteria"

**Definition:** Items that automatically force rejection/rework if missing. These are **mandatory control points** that cannot be waived.

### ITIL 4 Equivalent: "Governance Controls" or "Mandatory Controls"

| Our Auto-Reject Criteria | ITIL 4 Control | ITIL 4 Process |
|---|---|---|
| Missing high-level architecture diagram | Architectural Governance Control | Service Design Quality Assurance |
| Missing integration strategy | Service Design Control | Service Design Package Definition |
| Missing component specifications | Configuration Management Control | Configuration Management System (CMS) |
| Missing Bill of Materials (BOM) | Financial Control | Service Financial Management |
| Missing resource plan | Capacity & Resource Control | Capacity Management |
| Missing testing procedures | Quality Assurance Control | Service Validation & Testing |
| Missing disaster recovery plan | Business Continuity Control | Availability Management |
| Missing risk assessment | Risk Management Control | Risk Management Process |
| Unmitigated critical risks | Risk Governance Control | Service Design Risk Assessment |
| Missing approvals/sign-offs | Approval Authority Control | Change Advisory Board Framework |

### ITIL 4 Governance Model

```
ITIL 4 Governance Framework
├─ Strategic Governance (Business Case Approval)
├─ Design Governance (AIA & LLD Approval with auto-reject criteria)
├─ Change Governance (CAB Review & RFC Approval)
├─ Transition Governance (Readiness Assessment & Testing Validation)
└─ Operational Governance (Service Acceptance & Handover)

Our Framework Implementation:
├─ Gate 0: Business Case (Strategic) ✓
├─ DESIGN GATE 1: AIA Approval (Design) ✓
├─ DESIGN GATE 2: LLD Approval (Design) ✓
├─ GATE 2 (Change Auth): CAB Approval (Change) ✓
├─ Readiness Gate (Transition) ✓
├─ Acceptance Tests (Transition) ✓
└─ Operational Handover (Operational) ✓
```

---

## 6. Change Management Success Factors → ITIL 4 Best Practices

### Our Terminology: "Six Change Management Success Factors"

| Our Factor | ITIL 4 Best Practice | ITIL 4 Process |
|---|---|---|
| **1. Clear Authority & Decision-Making Speed** | Governance Structure & Decision Authority | Service Governance / RACI Matrix |
| **2. Transparent Communication** | Stakeholder Communication Plan | Service Transition / Change Management Communication |
| **3. Active Risk Management** | Risk Register & Mitigation Tracking | Risk Management Process / Service Design |
| **4. Stakeholder Alignment** | Stakeholder Engagement & Sign-off | Service Transition / Stakeholder Management |
| **5. Contingency Planning** | Contingency Plans & Decision Authority | Service Design Continuity / Risk Management |
| **6. Post-Implementation Review** | Post-Implementation Review (PIR) | Service Transition / Continual Service Improvement (CSI) |

### ITIL 4 Service Transition Principles We're Implementing

```
ITIL 4 Service Transition Best Practice Areas:

1. TRANSITION PLANNING & SUPPORT
   Our Implementation: RFD → Design Gates → Change Authorization → Readiness Gate
   ITIL 4 Control: "Transition Planning" process

2. CHANGE MANAGEMENT
   Our Implementation: CAB Review → Change Authorization → Implementation → Testing
   ITIL 4 Control: "Change Management" process

3. RELEASE & DEPLOYMENT MANAGEMENT
   Our Implementation: Staged Deployment (Dev → Stg → Prod) with go/no-go gates
   ITIL 4 Control: "Release & Deployment Management" process

4. SERVICE VALIDATION & TESTING
   Our Implementation: Load testing, DR testing, UAT, Security testing
   ITIL 4 Control: "Service Validation & Testing" process

5. KNOWLEDGE MANAGEMENT
   Our Implementation: Documentation, Runbooks, Lessons Learned
   ITIL 4 Control: "Knowledge Management" system

6. CONTINUAL SERVICE IMPROVEMENT
   Our Implementation: Post-Implementation Review, Documentation Updates
   ITIL 4 Control: "7-Step Improvement Process"
```

---

## 7. Quick Reference: Our Terms in ITIL 4 Context

| **Our Term** | **ITIL 4 Equivalent** | **ITIL 4 Process** | **Page Reference** |
|---|---|---|---|
| AIA (Application Integration Architecture) | Outline Service Design Package (High-level) | Service Design | Design-approval-gate.md |
| LLD (Low-Level Design) | Detailed Service Design Package (Complete) | Service Design | Design-approval-gate.md |
| RFD-AIA | Service Request: Strategic Design | Service Request Fulfillment | design-approval-gate.md |
| RFD-LLD | Service Request: Detailed Design | Service Request Fulfillment | design-approval-gate.md |
| DESIGN GATE 1 | Design Review Checkpoint / SDP Approval | Service Design Quality Assurance | design-approval-gate.md |
| DESIGN GATE 2 | Service Design Package Approval | Service Design Quality Assurance | design-approval-gate.md |
| Change Request (CR) | Request for Change (RFC) | Change Management | CHANGE-MANAGEMENT-SUCCESS-FACTORS.md |
| CAB (Change Advisory Board) | Change Advisory Board | Change Management | CHANGE-MANAGEMENT-SUCCESS-FACTORS.md |
| GATE 2 (Change Authorization) | RFC Approval / CAB Decision | Change Management | CHANGE-MANAGEMENT-SUCCESS-FACTORS.md |
| Readiness Gate | Readiness Assessment Report (RAR) | Service Transition | design-approval-gate.md |
| Acceptance Tests | Service Acceptance Criteria (SAC) Validation | Service Validation & Testing | project-performance-targets.md |
| Operational Handover | Service Transition to Operation | Service Transition Completion | design-approval-gate.md |
| Post-Implementation Review | Post-Implementation Review (PIR) | Continual Service Improvement | CHANGE-MANAGEMENT-SUCCESS-FACTORS.md |
| Auto-Reject Criteria | Governance Controls / Mandatory Controls | Service Governance | design-approval-gate.md |

---

## 8. Using This Guide

### For Documentation Writers
When creating project documents, include:
1. **Our Term** (infrastructure-specific, clear for teams)
2. **ITIL 4 Equivalent** (standards alignment)
3. **Brief Mapping** (how they relate)

**Example:**
> **DESIGN GATE 1: AIA Approval** (Our term)
> *ITIL 4 Equivalent: Design Review Checkpoint - Outline Service Design Package Approval*
> This gate ensures the high-level architecture (Service Design Package outline) meets business requirements before detailed design begins.

### For Auditors & Compliance
When reviewing against ITIL 4 standards:
- Our **DESIGN GATES** = ITIL 4 **Service Design Package Approval Checkpoints**
- Our **Change Request + CAB Review** = ITIL 4 **RFC Assessment & CAB Approval**
- Our **Acceptance Tests** = ITIL 4 **Service Acceptance Criteria (SAC) Validation**
- Our **Post-Implementation Review** = ITIL 4 **Post-Implementation Review (PIR)**

### For Stakeholders & Sponsors
When communicating:
- Use **our terms** (AIA, LLD, gates) for clarity
- Reference **ITIL 4** for governance assurance
- Example: "Our two-phase design process (AIA → LLD) aligns with ITIL 4 Service Design best practices for quality assurance"

---

## 9. ITIL 4 Service Lifecycle Alignment Summary

```
Our 4-Phase Framework Mapped to ITIL 4 Service Lifecycle:

PHASE 1: GOVERN & DESIGN
├─ ITIL Stage: SERVICE STRATEGY + SERVICE DESIGN
├─ AIA Design (Outline SDP)
├─ LLD Design (Complete SDP)
└─ Design Review & Approval ✓

PHASE 2: AUTHORIZE CHANGE
├─ ITIL Stage: SERVICE TRANSITION (Change Management)
├─ RFC Submission (Our "Change Request")
├─ CAB Review & Approval (Our "GATE 2: Change Authorization")
└─ Change Schedule Confirmation ✓

PHASE 3: IMPLEMENT & VALIDATE
├─ ITIL Stage: SERVICE TRANSITION (Release & Deployment)
├─ Procurement & Lab Setup
├─ Staged Deployment (Dev → Stg → Prod)
├─ Service Validation & Testing (Our "Acceptance Tests")
└─ Service Transition Completion ✓

PHASE 4: TRANSITION & IMPROVE
├─ ITIL Stage: SERVICE OPERATION + CONTINUAL SERVICE IMPROVEMENT
├─ Operational Handover (Our "Service Transition Completion")
├─ Post-Implementation Review (Our "Lessons Learned")
└─ Continual Service Improvement Begins ✓

RESULT: Fully ITIL 4-aligned project governance with infrastructure-focused clarity
```

---

## Document Control

| Item | Value |
|------|-------|
| **Document Title** | ITIL 4 Terminology Mapping Guide |
| **Version** | 1.0 |
| **Last Updated** | 2026-12-18 |
| **Maintained By** | Architecture & Change Management Team |
| **Review Cycle** | Annual or when ITIL 4 standards update |
| **Related Documents** | design-approval-gate.md, change-management-success-factors.md, project-performance-targets.md |

---

## Questions & Clarifications

**Q: Are our terms non-standard?**
A: Our terms are *specialized implementations* of ITIL 4 concepts, tailored for infrastructure projects. They're not non-standard; they're domain-specific. See mapping above.

**Q: Can we present this to auditors?**
A: Yes. Use this document to demonstrate ITIL 4 alignment. Example: "Our DESIGN GATES implement ITIL 4 Service Design Quality Assurance controls."

**Q: Should we change our terminology?**
A: No. Our hybrid approach (our terms + ITIL 4 equivalents) provides clarity for teams while maintaining standards alignment. This document bridges both worlds.
