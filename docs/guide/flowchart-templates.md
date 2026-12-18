# ITIL 4 Project Flowchart Templates

## Overview

All projects follow the same **4-phase ITIL 4 governance model**, but the activities and focus areas vary by project type. This guide shows how each project type applies the framework.

## The 4 Phases (All Project Types)

### Phase 1: Govern & Design
Plan the project, define requirements, design the solution, secure approvals.

**Decision Gate:** Architecture/Plan Approved

### Phase 2: Authorize Change
Get formal change authorization, allocate resources, prepare for execution.

**Decision Gate:** CAB or Leadership Approval

### Phase 3: Implement & Validate
Execute the plan, test the solution, validate against requirements.

**Decision Gate:** UAT/Testing Completed

### Phase 4: Transition & Improve
Hand off to operations, monitor performance, capture lessons learned.

**Decision Gate:** Project Closure

---

## Project Type Flowcharts

👉 **[View Interactive Flowcharts](https://claude.ai/artifact/BFjZkQH2JVPKTkLEhAnW2C)**

Switch between project types to see how each one applies the same framework.

---

## 1. Infrastructure Deployment

**Examples:** Server upgrades, network modernization, storage rollouts, appliance implementations (F5, Citrix)

| Metric | Range |
|--------|-------|
| **Timeline** | 12-20 weeks |
| **Budget** | $300K-$1M |
| **Team Size** | 5-8 people |
| **Key Risk** | Equipment delays, downtime |

### Phase Activities

**Phase 1: Govern & Design**
- Capacity assessment and growth planning
- Vendor evaluation and selection
- Architecture design & topology
- Security hardening requirements
- Disaster recovery planning
- Lab environment validation

**Phase 2: Authorize Change**
- RFC (Request for Change) submission
- Maintenance window scheduling
- Rollback procedure documentation
- Stakeholder communication plan
- Resource booking and confirmation
- Change Advisory Board review

**Phase 3: Implement & Validate**
- Lab testing and configuration
- Pilot deployment (non-production)
- Performance baseline establishment
- User acceptance testing (UAT)
- Failover and DR testing
- Load and stress testing

**Phase 4: Transition & Improve**
- Operations team handover
- Support staff training
- Monitoring and alerting setup
- Old equipment decommissioning
- As-built documentation
- Lessons learned workshop

### Critical Success Factors

✅ **Vendor Partnerships** — Engage vendors early for equipment, support, and design reviews
✅ **Downtime Management** — Scheduled windows, minimized business impact
✅ **Performance Baselines** — Establish metrics before cutover
✅ **Rollback Strategy** — Always have backup plan if issues arise

---

## 2. Software Release

**Examples:** Application launches, platform updates, library upgrades, code deployments, mobile app releases

| Metric | Range |
|--------|-------|
| **Timeline** | 6-12 weeks |
| **Budget** | $100K-$500K |
| **Team Size** | 4-7 people |
| **Key Risk** | Bugs, user adoption, rollback |

### Phase Activities

**Phase 1: Govern & Design**
- Feature finalization and scoping
- Release notes preparation
- QA test plan development
- Performance testing strategy
- User documentation
- Communication strategy

**Phase 2: Authorize Change**
- QA sign-off on feature set
- Release approval (PM, stakeholders)
- Support team preparation
- Hotfix response procedure
- Communication plan finalization
- Rollback procedure document

**Phase 3: Implement & Validate**
- Canary rollout (5% of users)
- Real-time metrics monitoring
- Phased rollout (25%, 50%, 100%)
- User feedback collection
- Bug tracking and prioritization
- Performance monitoring

**Phase 4: Transition & Improve**
- Support team handover
- Bug tracking and triage
- Performance optimization
- User training and documentation
- Release retrospective
- Metrics analysis

### Critical Success Factors

✅ **Continuous Testing** — Automated and manual testing throughout
✅ **Phased Rollout** — Gradual deployment to catch issues early
✅ **Monitoring & Alerting** — Real-time metrics during deployment
✅ **Quick Rollback** — 1-click rollback capability ready

---

## 3. Cloud Migration

**Examples:** On-prem to cloud, infrastructure refactoring, multi-cloud strategies, data center exits

| Metric | Range |
|--------|-------|
| **Timeline** | 16-24 weeks |
| **Budget** | $500K-$2M |
| **Team Size** | 8-12 people |
| **Key Risk** | Cost overruns, data security |

### Phase Activities

**Phase 1: Govern & Design**
- Cloud provider selection and RFP
- Total Cost of Ownership (TCO) analysis
- Architecture design for cloud
- Security and compliance requirements
- Network and connectivity design
- Disaster recovery strategy

**Phase 2: Authorize Change**
- Cloud provider contract approval
- Budget and resource procurement
- Migration schedule and waves
- Risk assessment and mitigation
- Stakeholder alignment
- Executive sponsorship

**Phase 3: Implement & Validate**
- Proof of Concept (POC) environment
- Data migration (batch, then continuous)
- Cutover planning and procedures
- Performance testing in cloud
- Failover and DR validation
- Security posture verification

**Phase 4: Transition & Improve**
- Operations team handover
- On-premises decommissioning
- Cloud cost optimization
- Disaster recovery drills
- Post-migration review
- Lessons learned capture

### Critical Success Factors

✅ **TCO Analysis** — Understand true cloud costs vs on-premises
✅ **Data Security** — Compliance, encryption, access controls
✅ **Provider Partnership** — TAM support, consulting, design reviews
✅ **Phased Migration** — Wave-based approach reduces risk

---

## 4. Organizational Change

**Examples:** Process redesign, tool rollout, training programs, compliance initiatives, cultural change

| Metric | Range |
|--------|-------|
| **Timeline** | 8-16 weeks |
| **Budget** | $50K-$300K |
| **Team Size** | 3-6 people |
| **Key Risk** | Change resistance, low adoption |

### Phase Activities

**Phase 1: Govern & Design**
- Current state process analysis
- Stakeholder interviews and mapping
- Change impact assessment
- Communication strategy development
- Training curriculum design
- Success metrics definition

**Phase 2: Authorize Change**
- Executive sponsorship secured
- Change agents identified
- Resource allocation confirmed
- Communication plan launched
- Training schedule created
- Sponsor network established

**Phase 3: Implement & Validate**
- Train-the-trainer delivery
- Pilot group rollout
- Feedback collection and adaptation
- Process refinement based on feedback
- Full organization rollout
- Adoption tracking

**Phase 4: Transition & Improve**
- Reinforcement coaching
- Resistance management
- Performance monitoring
- Continuous improvement process
- Celebrate early wins
- Lessons learned workshop

### Critical Success Factors

✅ **Executive Sponsorship** — Visible leadership commitment
✅ **Change Agents** — Train-the-trainer approach, peer leaders
✅ **Communication** — Frequent, transparent, two-way feedback
✅ **Resistance Management** — Address concerns early, celebrate wins

---

## Comparing Project Types

### Timeline Drivers

| Factor | Infrastructure | Software | Cloud | Org Change |
|--------|---|---|---|---|
| Procurement Lead Time | ⭐⭐⭐ | ⭐ | ⭐⭐ | ⭐ |
| Testing Required | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| Change Complexity | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| Learning Curve | ⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| Stakeholder Alignment | ⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |

### Budget Drivers

| Category | Infrastructure | Software | Cloud | Org Change |
|----------|---|---|---|---|
| **Equipment** | 60% | 10% | 30% | 5% |
| **Labor** | 30% | 70% | 50% | 60% |
| **Services** | 10% | 20% | 20% | 35% |

### Team Composition

| Role | Infrastructure | Software | Cloud | Org Change |
|------|---|---|---|---|
| **Architect** | 1 | 0.5 | 1-2 | 0 |
| **Engineer** | 2-3 | 2-3 | 3-4 | 0 |
| **QA/Tester** | 1 | 2-3 | 1-2 | 1 |
| **Change Manager** | 1 | 1 | 1 | 1 |
| **PMO** | 1 | 1 | 1 | 1-2 |
| **Change Agent** | 0 | 1 | 1 | 2-3 |

---

## Decision Gates Across Project Types

Every project has the same 4 decision gates, but with different approval authorities:

| Gate | Infrastructure | Software | Cloud | Org Change |
|------|---|---|---|---|
| **Phase 1** | Architecture Committee | Development Lead | CTO/Cloud Lead | Sponsor + Department Lead |
| **Phase 2** | Change Advisory Board | Product Owner | CAB + Finance | Executive Steering Committee |
| **Phase 3** | Operations Lead | QA Lead | Cloud Ops + Security | Adoption Sponsor |
| **Phase 4** | Service Manager | Product Manager | Cloud COE Lead | Organizational Leader |

---

## When to Use Each Template

### Choose Infrastructure Deployment When:
- Deploying new hardware or appliances
- Upgrading data center or network infrastructure
- Replacing end-of-life systems
- Requiring scheduled downtime windows
- Need vendor support and certifications

### Choose Software Release When:
- Deploying application updates or new features
- Rolling out to end users
- Risk of issues is manageable with rollback
- Fast deployment timeline needed
- Phased rollout is an option

### Choose Cloud Migration When:
- Moving workloads from on-premises to cloud
- Multi-year transformation initiative
- Significant cost/technical evaluation needed
- Security and compliance are major concerns
- Requires executive stakeholder alignment

### Choose Organizational Change When:
- Process redesign (not just technology)
- Tool rollout with training requirements
- Significant change management needed
- Cultural transformation involved
- Change resistance is likely

---

## Best Practices

✅ **Same Framework, Different Focus** — All projects follow ITIL 4, but activities differ
✅ **Phase Gates are Decision Points** — Go/no-go, not status updates
✅ **Stakeholder Mapping** — Identify decision makers early
✅ **Risk Assessment** — Every phase has specific risks
✅ **Communication** — Tailor message to audience and project type
✅ **Lessons Learned** — Capture at closure for future projects

---

## Related Documentation

- [Project Types (AIA, LLD, DMZ, VPN, Branch)](../networking/project-types-advanced.md)
- [ITIL 4 Framework Reference](../reference/itil-framework.md)
- [Creating a Project Plan](creating-project-plan.md)
- [Data Center Modernization Example](../examples/data-center-modernization.md)
- [Project Timeline Chart](../examples/timeline-chart.md)

---

**Last Updated:** December 2026  
**Status:** Reference Documentation  
**Classification:** Internal Use
