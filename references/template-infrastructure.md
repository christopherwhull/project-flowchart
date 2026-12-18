# Infrastructure Deployment Flowchart Template

For: Server upgrades, network changes, storage rollouts, appliance implementations (F5, Citrix, etc.)

## Mermaid Diagram

```mermaid
flowchart TD
    START([START]) --> AUTH["Authorize the project<br/>Scope • outcomes • sponsor • service owner • stakeholders"]
    AUTH --> AUTHORIZED{Authorized?}
    AUTHORIZED -->|No| REWORK["Rework mandate<br/>Clarify scope / business case"]
    REWORK --> AUTH
    
    AUTHORIZED -->|Yes| ASSESS["Assess services, dependencies & risk<br/>Security constraints • current configuration • service impact"]
    ASSESS --> DESIGN["Design solution packages<br/>Acceptance tests • implementation • rollback • support plan"]
    DESIGN --> DESIGN_APPROVED{Design & security<br/>approved?}
    DESIGN_APPROVED -->|No| RESOLVE["Resolve review gaps<br/>Return to design"]
    RESOLVE --> DESIGN
    
    DESIGN_APPROVED -->|Yes| CHANGE_RECORDS["Create separate change records<br/>One record for each deployable package"]
    CHANGE_RECORDS --> CLASSIFY{Classify change}
    
    CLASSIFY -->|EMERGENCY| EMERGENCY["EMERGENCY CHANGE<br/>Emergency-change authority<br/>Document urgency, risk, approval and review"]
    CLASSIFY -->|NORMAL| NORMAL["NORMAL CHANGE<br/>RFC, change review & schedule<br/>Whitelist • access • other planned packages"]
    
    EMERGENCY --> AUTH_SCHED{Authorized &<br/>scheduled?}
    NORMAL --> AUTH_SCHED
    
    AUTH_SCHED -->|No| HOLD["Hold / reschedule<br/>Do not implement"]
    HOLD --> END_REJECT([END - Not Approved])
    
    AUTH_SCHED -->|Yes| READINESS["Readiness gate<br/>Access • approvals • backup • rollback • monitoring • window"]
    READINESS --> READY{Ready?}
    READY -->|No| GAPS["Hold and close gaps<br/>Recheck readiness"]
    GAPS --> READINESS
    
    READY -->|Yes| IMPLEMENT["Implement approved scope<br/>Record actions, timestamps and change evidence"]
    IMPLEMENT --> IMPACT{Impact or<br/>failure?}
    
    IMPACT -->|Yes| INCIDENT["Manage incident<br/>Execute approved rollback<br/>No ad hoc changes"]
    INCIDENT --> RESTORE["Restore & verify service<br/>Notify stakeholders; record outcomes<br/>Review incident and change"]
    RESTORE --> RETRY{Re-plan<br/>needed?}
    RETRY -->|Yes| REPLAN["Re-plan before retry<br/>Address root cause and approval gaps<br/>Return to service / risk assessment"]
    REPLAN --> ASSESS
    RETRY -->|No| END_FAIL([END - Change Rolled Back])
    
    IMPACT -->|No Impact| ACCEPT["Run acceptance tests<br/>Technical • security • business outcomes"]
    ACCEPT --> CRITERIA{Criteria<br/>met?}
    CRITERIA -->|No| FAIL["Manage incident<br/>Execute approved rollback"]
    FAIL --> RESTORE
    
    CRITERIA -->|Yes| HANDOVER["Operational handover<br/>Update configuration • runbooks • monitoring • support"]
    HANDOVER --> CLOSE["Close change & review<br/>Complete post-implementation review, including emergencies"]
    
    CLOSE --> ALL_ACCEPT{All packages accepted<br/>& risks assigned?}
    ALL_ACCEPT -->|No - next package| CHANGE_RECORDS
    ALL_ACCEPT -->|Yes| SPONSOR["Sponsor / service-owner acceptance<br/>Close project; assign any residual risks"]
    
    SPONSOR --> IMPROVE["Continual improvement<br/>Monitor outcomes; feed lessons into future work"]
    IMPROVE --> END_SUCCESS([END - Project Closed])
    
    style START fill:#2d9d78
    style END_SUCCESS fill:#2d9d78
    style END_REJECT fill:#c94c4c
    style END_FAIL fill:#c94c4c
    style INCIDENT fill:#c94c4c
    style RESTORE fill:#c94c4c
    style FAIL fill:#c94c4c
    style EMERGENCY fill:#d4a574
    style GAPS fill:#d4a574
    style REPLAN fill:#d4a574
    style HOLD fill:#d4a574
    style AUTH fill:#4a7c9e
    style ASSESS fill:#4a7c9e
    style DESIGN fill:#4a7c9e
    style CHANGE_RECORDS fill:#4a7c9e
    style IMPLEMENT fill:#4a7c9e
    style ACCEPT fill:#4a7c9e
    style HANDOVER fill:#4a7c9e
    style CLOSE fill:#4a7c9e
    style READINESS fill:#4a7c9e
    style NORMAL fill:#4a7c9e
```

## Decision Gate Reference

| Gate | Yes Path | No Path | Purpose |
|------|----------|---------|---------|
| **Authorized?** | Proceed to assessment | Rework mandate with sponsor | Ensures project is properly scoped and approved before spending resources |
| **Design & security approved?** | Create change records | Resolve review gaps, loop back | Validates solution design and security posture before implementation |
| **Authorize & scheduled?** | Readiness gate | Hold/reschedule | Confirms change has proper approvals and scheduled maintenance window |
| **Ready?** | Implement | Close gaps, recheck | Validates all prerequisites met (access, backups, monitoring, rollback) |
| **Impact or failure?** | Manage incident → Rollback | Run acceptance tests | Determines if implementation had unintended consequences |
| **Criteria met?** | Operational handover | Rollback | Confirms acceptance tests passed per original requirements |
| **All packages accepted?** | Sponsor acceptance | Loop to next package | Tracks multi-part deployments; closes after all complete |

## Phase Descriptions

### Phase 1: Govern & Design
**Timeline**: 1-4 weeks
**Goals**: Validate business need, design solution, get approvals before proceeding

- **Authorize project**: Sponsor agrees on scope, success criteria, timeline, budget
- **Assess**: Identify current state, dependencies, risks, security constraints
- **Design**: Document solution, acceptance criteria, implementation steps, rollback procedure
- **Gate**: Design & security review sign-off

**Outputs**:
- Project charter
- Architecture/design document
- Security assessment
- Risk register (draft)
- Change request(s)

### Phase 2: Authorize Change
**Timeline**: 1-2 weeks
**Goals**: Classify change type, get formal approval, schedule implementation

- **Classify**: Emergency (expedited path) or Normal (scheduled)
- **Emergency route**: Document urgency/risk/approval, bypass RFC but keep compliance gates
- **Normal route**: Submit RFC, change review, whitelist access, check for conflicting changes
- **Gate**: Authorized & scheduled?

**Outputs**:
- Approved change record(s)
- Implementation schedule
- Access whitelist
- Risk assessment (final)

### Phase 3: Implement & Validate
**Timeline**: Varies by scope (hours to weeks)
**Goals**: Execute change, verify success, handle failures, prepare for operations

- **Readiness gate**: All prerequisites met (backups, rollback tested, monitoring configured, support team ready)
- **Implement**: Execute approved steps, record actions/timestamps
- **Decision**: Did implementation have impact or failures?
  - **If YES**: Incident response → Roll back → Document → Re-plan if needed
  - **If NO**: Run acceptance tests to confirm success criteria met
- **Operational handover**: Update config, runbooks, monitoring, train support team
- **Close change**: Document completion, lessons learned

**Outputs**:
- Detailed implementation log
- Acceptance test results
- Incident report (if applicable)
- Updated configuration documentation
- Support runbook

### Phase 4: Transition & Improve
**Timeline**: 1-4 weeks post-implementation
**Goals**: Confirm all changes in production, capture learnings, monitor outcomes

- **Sponsor/service-owner acceptance**: Confirm business objectives met
- **Close project**: Assign residual risks, archive documentation
- **Continual improvement**: Monitor performance, feed lessons into future projects

**Outputs**:
- Project closure report
- Lessons learned document
- Monitoring dashboard
- Future improvement backlog

## Customization Examples

### For F5 Load Balancer Upgrade
- Phase 1: Security team approves F5 configuration hardening
- Phase 2: Classify as Emergency or Normal (network maintenance window)
- Phase 3: Readiness gate includes: backup of F5 config, DNS failover tested, monitoring alerts tuned
- Phase 4: Confirm no loss of traffic, SSL certificate updates propagated

### For Citrix VDI Rollout
- Phase 1: Design covers: user group targeting, image baseline, support model
- Phase 2: Classify per site (can be multiple change records for phased rollout)
- Phase 3: Readiness includes: helpdesk training complete, rollback image staged
- Phase 4: Monitor adoption metrics, training requests, incident trends

### For Storage Array Migration
- Phase 1: Design covers: data migration strategy, cutover timeline, rollback procedure (failover to old array)
- Phase 2: Normal change (scheduled maintenance) with extended window
- Phase 3: Readiness: backup array prepared, replication tested, monitoring for I/O latency
- Phase 4: Monitor performance, decommission old array after validation period
