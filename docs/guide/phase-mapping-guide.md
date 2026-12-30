# Project Flowchart Phase Mapping Guide

This guide maps all documentation items to their corresponding ITIL 4 project phases and provides cross-references for navigation.

---

## ITIL 4 Project Phases & Documentation Map

```
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 1: GOVERN & DESIGN (Weeks 1-4)                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ├─ Project Questionnaire & Planning                           │
│  │  └─ [Project Planning](project-planning.md) — Project intake & planning    │
│  │                                                              │
│  ├─ Architecture & Design Development                          │
│  │  ├─ [LLD Skill Set](lld-skill-set.md)                      │
│  │  │  └─ Design Phase: Detailed network specifications       │
│  │  └─ [AIA Skill Set](aia-skill-set.md)                      │
│  │     └─ Design Phase: Application integration architecture  │
│  │                                                              │
│  ├─ Equipment & Procurement Planning                           │
│  │  ├─ [Networking BOM Skill](networking-bom-skill.md)        │
│  │  │  ├─ Equipment selection & vendor evaluation             │
│  │  │  ├─ Cost estimation                                     │
│  │  │  └─ Lead time planning (order Week 1!)                  │
│  │  └─ [Critical Path Analysis](critical-path-analysis-draft.md)
│  │     ├─ Task dependency mapping                             │
│  │     ├─ Resource planning                                   │
│  │     └─ Timeline development                                │
│  │                                                              │
│  ├─ Testing Strategy Development                               │
│  │  └─ [Testing Milestones Framework](testing-milestones-framework.md)
│  │     ├─ Phase 1: Test Planning (Weeks 1-4)                 │
│  │     ├─ Develop 8 test plans                                │
│  │     ├─ Prepare test environment                            │
│  │     └─ Create PM tracking dashboard                        │
│  │                                                              │
│  ├─ Infrastructure & Facilities Planning                       │
│  │  └─ [Hardware Installation & Rack & Stack](hardware-installation-rackstack-draft.md)
│  │     ├─ Rack Power & Space Planning                         │
│  │     ├─ Detailed rack layout design                         │
│  │     └─ PDU sizing and thermal planning                     │
│  │                                                              │
│  └─ Licensing Strategy                                         │
│     └─ [Licensing Tracking](licensing-tracking-draft.md)       │
│        └─ License inventory planning                          │
│                                                                 │
│  GATE: Design Review Approval ✓                               │
│        [All designs approved by stakeholders]                 │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ PHASE 2: AUTHORIZE CHANGE (Weeks 5-6)                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ├─ Change Approval & RFC Preparation                         │
│  │  ├─ [LLD Project Templates](lld-skill-set.md#templates)   │
│  │  │  └─ Design specification finalization                   │
│  │  └─ [AIA Project Templates](aia-skill-set.md#templates)   │
│  │     └─ Architecture sign-off                               │
│  │                                                              │
│  ├─ Procurement Authorization                                 │
│  │  └─ [Networking BOM](networking-bom-skill.md)              │
│  │     ├─ BOM finalization & approval                         │
│  │     ├─ Vendor quotes obtained                              │
│  │     └─ **EQUIPMENT ORDERS PLACED (Week 1!)**              │
│  │                                                              │
│  ├─ Timeline & Resource Approval                              │
│  │  └─ [Critical Path Analysis](critical-path-analysis-draft.md)
│  │     ├─ Critical path finalized                             │
│  │     ├─ Resource allocation approved                        │
│  │     └─ Budget approved                                     │
│  │                                                              │
│  ├─ Testing Plan Approval                                     │
│  │  └─ [Testing Milestones Framework](testing-milestones-framework.md)
│  │     └─ Phase 1: Test plan approval by client               │
│  │                                                              │
│  └─ Infrastructure Authorization                              │
│     ├─ [Rack & Stack Procedures](hardware-installation-rackstack-draft.md)
│     │  └─ Space allocation approved                           │
│     └─ [Licensing Tracking](licensing-tracking-draft.md)       │
│        └─ License procurement plan approved                   │
│                                                                 │
│  GATE: Change Authorization Approval ✓                        │
│        [RFC approved, procurement authorized, resources        │
│         allocated, timeline confirmed]                        │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ PHASE 3: IMPLEMENT & VALIDATE (Weeks 7-16)                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ├─ Procurement & Delivery (Weeks 7-9)                        │
│  │  ├─ [Networking BOM](networking-bom-skill.md)              │
│  │  │  └─ Equipment tracking against delivery timeline        │
│  │  ├─ [Hardware Delivery Tracking](hardware-delivery-tracking-draft.md)
│  │  │  ├─ Expected vs. actual delivery tracking               │
│  │  │  ├─ Receipt & inspection                                │
│  │  │  ├─ Serial number documentation                         │
│  │  │  ├─ Storage & security                                  │
│  │  │  └─ DOA/RMA claims                                      │
│  │  └─ [Critical Path Analysis](critical-path-analysis-draft.md)
│  │     └─ Equipment delivery bottleneck monitoring            │
│  │                                                              │
│  ├─ Hardware Preparation (Weeks 8-9)                          │
│  │  └─ [Hardware Burn-In & Validation](hardware-burnin-validation-draft.md)
│  │     ├─ Pre-deployment equipment testing                    │
│  │     ├─ 24-72 hour burn-in procedures                       │
│  │     ├─ Temperature & stress testing                        │
│  │     ├─ Firmware verification                               │
│  │     └─ Configuration baseline establishment                │
│  │                                                              │
│  ├─ Infrastructure Installation (Weeks 9-11)                  │
│  │  ├─ [Hardware Installation & Rack & Stack](hardware-installation-rackstack-draft.md)
│  │  │  ├─ Rack structural assembly                            │
│  │  │  ├─ Equipment installation (bottom-to-top)              │
│  │  │  ├─ Power and network cabling                           │
│  │  │  └─ Verification & sign-off                             │
│  │  └─ [Interconnect Deployment Skill](interconnect-deployment-skill.md)
│  │     ├─ Phase 1: Pilot Interconnects (Weeks 10-11)         │
│  │     │  ├─ Spine interconnect                               │
│  │     │  ├─ Leaf-to-spine interconnect                       │
│  │     │  ├─ Load balancer interconnect                       │
│  │     │  └─ Cloud connectivity pilot                         │
│  │     └─ Testing between each stage                          │
│  │                                                              │
│  ├─ Configuration & Deployment (Weeks 9-15)                   │
│  │  ├─ [LLD Project Execution](lld-skill-set.md#execution)   │
│  │  │  ├─ Configure per detailed design specs                 │
│  │  │  ├─ Interface configuration                             │
│  │  │  ├─ Routing protocol configuration                      │
│  │  │  └─ Performance tuning per stage                        │
│  │  ├─ [AIA Project Execution](aia-skill-set.md#execution)   │
│  │  │  ├─ Application integration configuration               │
│  │  │  ├─ Data flow implementation                            │
│  │  │  └─ Multi-environment validation                        │
│  │  └─ [Interconnect Deployment](interconnect-deployment-skill.md)
│  │     ├─ Phase 2: Production Interconnects (Weeks 12-14)    │
│  │     ├─ Traffic engineering optimization per stage          │
│  │     ├─ Monitoring & alerting per phase                     │
│  │     └─ Rollback procedures per phase                       │
│  │                                                              │
│  ├─ Testing Execution (Weeks 5-12)                            │
│  │  └─ [Testing Milestones Framework](testing-milestones-framework.md)
│  │     ├─ Phase 2: Test Execution (Weeks 5-12)               │
│  │     ├─ UAT testing                                         │
│  │     ├─ Performance testing                                 │
│  │     ├─ Load testing                                        │
│  │     ├─ Security testing                                    │
│  │     ├─ DR/Failover testing                                 │
│  │     ├─ Cloud connectivity testing                          │
│  │     ├─ Integration testing                                 │
│  │     └─ PM tracking dashboard (real-time)                   │
│  │                                                              │
│  ├─ License Activation (Weeks 10-15)                          │
│  │  └─ [Licensing Tracking](licensing-tracking-draft.md)       │
│  │     ├─ Activation codes applied                            │
│  │     ├─ License inventory updated                           │
│  │     └─ Compliance verified                                 │
│  │                                                              │
│  └─ Resource Management                                       │
│     └─ [Critical Path Analysis](critical-path-analysis-draft.md)
│        ├─ Weekly critical path status reports                 │
│        ├─ Issue escalation and resolution                     │
│        ├─ What-if scenario execution                          │
│        └─ Budget tracking vs. S-curve                         │
│                                                                 │
│  GATES:                                                        │
│    - Pilot Validation Complete (Week 11) ✓                    │
│    - Production Deployment Complete (Week 15) ✓               │
│    - Testing Complete (Week 14) ✓                             │
│    - Performance Validation (Week 15) ✓                       │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ PHASE 4: TRANSITION & IMPROVE (Weeks 17-20)                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ├─ Testing Completion (Weeks 13-14)                          │
│  │  └─ [Testing Milestones Framework](testing-milestones-framework.md)
│  │     ├─ Phase 3: Test Result Analysis                       │
│  │     ├─ Root cause analysis of failures                     │
│  │     ├─ Client review & approval                            │
│  │     └─ Sign-off on test results                            │
│  │                                                              │
│  ├─ Deployment Readiness (Week 15)                            │
│  │  ├─ [Testing Milestones Framework](testing-milestones-framework.md)
│  │  │  ├─ Phase 4: Deployment Readiness Review                │
│  │  │  ├─ Verify test remediations                            │
│  │  │  └─ Final go/no-go decision                             │
│  │  ├─ [Interconnect Deployment](interconnect-deployment-skill.md)
│  │  │  ├─ Final validation & sign-off                         │
│  │  │  └─ Handover to operations                              │
│  │  └─ [Critical Path Analysis](critical-path-analysis-draft.md)
│  │     └─ Final project wrap-up report                        │
│  │                                                              │
│  ├─ Operations Handover (Week 16-17)                          │
│  │  ├─ [Licensing Tracking](licensing-tracking-draft.md)       │
│  │  │  └─ License verification for operations                 │
│  │  ├─ [Hardware Installation](hardware-installation-rackstack-draft.md)
│  │  │  └─ Operational documentation & procedures              │
│  │  └─ [Interconnect Deployment](interconnect-deployment-skill.md)
│  │     └─ Ops team training & knowledge transfer              │
│  │                                                              │
│  ├─ Performance Baseline (Weeks 15-17)                        │
│  │  └─ [Testing Milestones Framework](testing-milestones-framework.md)
│  │     └─ Establish performance baseline for future           │
│  │                                                              │
│  └─ Lessons Learned (Week 17-20)                              │
│     ├─ [Critical Path Analysis](critical-path-analysis-draft.md)
│     │  └─ Timeline and resource lessons                       │
│     ├─ [Testing Milestones Framework](testing-milestones-framework.md)
│     │  └─ Testing process improvements                        │
│     ├─ [Interconnect Deployment](interconnect-deployment-skill.md)
│     │  └─ Deployment procedure improvements                   │
│     └─ [Networking BOM](networking-bom-skill.md)              │
│        └─ Procurement process improvements                    │
│                                                                 │
│  FINAL GATE: Project Completion & Sign-Off ✓                 │
│              [System operational, support ready, lessons       │
│               learned documented]                             │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Quick Reference by Document

### **Project Management & Planning**
- [Project Planning](project-planning.md) — **Phase 1** (Govern & Design) — Project questionnaire and framework
- [Critical Path Analysis](critical-path-analysis-draft.md) — **Phase 1-4** — Timeline, resources, budget

### **Architecture & Design**
- [LLD Skill Set](lld-skill-set.md) — **Phase 1** (design), **Phase 3** (implementation)
- [AIA Skill Set](aia-skill-set.md) — **Phase 1** (design), **Phase 3** (implementation)

### **Procurement & Equipment**
- [Networking BOM Skill](networking-bom-skill.md) — **Phase 1** (planning), **Phase 2** (authorization), **Phase 3** (delivery)
- [Hardware Delivery Tracking](hardware-delivery-tracking-draft.md) — **Phase 3** (Weeks 7-9)
- [Licensing Tracking](licensing-tracking-draft.md) — **Phase 1** (planning), **Phase 3** (activation), **Phase 4** (operations)

### **Hardware & Infrastructure**
- [Hardware Burn-In & Validation](hardware-burnin-validation-draft.md) — **Phase 3** (Weeks 8-9)
- [Hardware Installation & Rack & Stack](hardware-installation-rackstack-draft.md) — **Phase 1** (planning), **Phase 3** (Weeks 9-11)

### **Deployment & Integration**
- [Interconnect Deployment Skill](interconnect-deployment-skill.md) — **Phase 3** (Weeks 9-15) & **Phase 4**

### **Testing & Validation**
- [Testing Milestones Framework](testing-milestones-framework.md) — **Phase 1** (planning), **Phase 3** (execution), **Phase 4** (completion)

---

## Navigation Tips

**Find by Activity:**
- "I need to design the network" → [LLD Skill Set](lld-skill-set.md)
- "I need to procure equipment" → [Networking BOM Skill](networking-bom-skill.md)
- "I need to track the project timeline" → [Critical Path Analysis](critical-path-analysis-draft.md)
- "I need to set up testing" → [Testing Milestones Framework](testing-milestones-framework.md)
- "I need to deploy interconnects" → [Interconnect Deployment Skill](interconnect-deployment-skill.md)
- "I need to install hardware" → [Hardware Installation & Rack & Stack](hardware-installation-rackstack-draft.md)

**Find by Phase:**
- **Phase 1 (Govern & Design):** SKILL.md, LLD, AIA, BOM, Critical Path, Testing Plan, Rack Planning, Licensing
- **Phase 2 (Authorize Change):** All designs approved, BOM approved, procurement authorized
- **Phase 3 (Implement & Validate):** Hardware Delivery, Burn-In, Rack & Stack, Interconnect, Testing, Licensing Activation
- **Phase 4 (Transition & Improve):** Test Results, Deployment Readiness, Handover, Lessons Learned

---

## Related Documentation

- [Project Flowchart ITIL 4 Framework](../reference/itil-framework.md) — High-level project phases
- [Network Skills Framework](../networking/skills-framework.md) — Skills by phase
- [All Guides & Procedures](../index.md) — Complete documentation index
