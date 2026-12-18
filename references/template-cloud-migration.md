# Cloud Migration Flowchart Template

For: On-prem to cloud, infrastructure refactoring, multi-cloud strategies, legacy system modernization

## Mermaid Diagram (Abbreviated)

```mermaid
flowchart TD
    START([START]) --> AUTH["Authorize Migration<br/>Business case • target cloud • cost/benefit analysis • timeline • dependencies"]
    AUTH --> AUTHORIZED{Authorized?}
    AUTHORIZED -->|No| REWORK["Rework Business Case<br/>Adjust timeline, scope, or resources"]
    REWORK --> AUTH
    
    AUTHORIZED -->|Yes| ASSESS["Assess Current State<br/>Inventory applications • data volumes • dependencies • compliance • licensing"]
    ASSESS --> PLAN["Migration Planning<br/>Strategy: lift-shift vs. refactor vs. hybrid<br/>Network design • security groups • IAM roles • DR strategy"]
    PLAN --> COST_PERF{Cost & Performance<br/>benchmarks met?}
    COST_PERF -->|No| ADJUST["Adjust Plan<br/>Change instance types, regions, or strategy"]
    ADJUST --> PLAN
    
    COST_PERF -->|Yes| COMPLIANCE{Compliance & Security<br/>approved?}
    COMPLIANCE -->|No| RESOLVE["Resolve Gaps<br/>Data residency, encryption, audit controls"]
    RESOLVE --> PLAN
    
    COMPLIANCE -->|Yes| PILOT["Pilot Migration<br/>Migrate non-critical workload<br/>Validate process and monitoring 2-4 weeks"]
    PILOT --> PILOT_OK{Pilot<br/>successful?}
    PILOT_OK -->|No| ITERATE["Iterate Process<br/>Fix issues, refine runbook, re-pilot"]
    ITERATE --> PILOT
    
    PILOT_OK -->|Yes| CUTOVER_PLAN["Cutover Planning<br/>Detailed runbook • timing • rollback procedure<br/>DNS switchover • database sync • user communication"]
    CUTOVER_PLAN --> CLASSIFY{Cutover<br/>strategy}
    CLASSIFY -->|Big Bang| BIGBANG["BIG BANG CUTOVER<br/>Migrate all at once<br/>Higher risk, faster completion"]
    CLASSIFY -->|Phased| PHASED["PHASED CUTOVER<br/>Migrate by application/region<br/>Lower risk per phase"]
    
    BIGBANG --> READINESS
    PHASED --> READINESS["Cutover Readiness Gate<br/>On-prem backups taken • cloud resources provisioned<br/>DNS failover tested • support team trained • monitoring active"]
    
    READINESS --> READY{Ready?}
    READY -->|No| GAPS["Close Gaps<br/>Complete prerequisites"]
    GAPS --> READINESS
    
    READY -->|Yes| MIGRATE["Execute Migration<br/>DNS switch • data sync • validate connectivity<br/>Log all actions and cutover times"]
    MIGRATE --> VALIDATE["Validate Migration<br/>Application testing • data integrity checks<br/>Performance monitoring • user acceptance"]
    VALIDATE --> SUCCESS{All systems<br/>up & healthy?}
    
    SUCCESS -->|Issues| INCIDENT["Incident Response<br/>Execute rollback to on-prem<br/>DNS switch back, re-sync data"]
    INCIDENT --> RESTORE["Restore Service<br/>Confirm on-prem stable<br/>Document rollback cause"]
    RESTORE --> ANALYZE{Root cause<br/>found?}
    ANALYZE -->|Yes| FIX["Address Issues<br/>Fix and re-plan cutover"]
    FIX --> CUTOVER_PLAN
    ANALYZE -->|No| END_FAIL([END - Migration Rolled Back])
    
    SUCCESS -->|Yes| DECOMMISSION["Decommissioning Plan<br/>Keep on-prem running 30-90 days for safety<br/>Run parallel monitoring, gradual cutoff"]
    DECOMMISSION --> CLOSE["Close Migration<br/>Document lessons learned<br/>Archive on-prem data, cancel licensing"]
    
    CLOSE --> IMPROVE["Continual Improvement<br/>Monitor cloud costs and performance<br/>Optimize reserved instances / spot pricing"]
    IMPROVE --> END_SUCCESS([END - Migration Complete])
    
    style START fill:#2d9d78
    style END_SUCCESS fill:#2d9d78
    style END_FAIL fill:#c94c4c
    style INCIDENT fill:#c94c4c
    style RESTORE fill:#c94c4c
    style ITERATE fill:#d4a574
    style ADJUST fill:#d4a574
    style GAPS fill:#d4a574
    style RESOLVE fill:#d4a574
    style FIX fill:#d4a574
    style AUTH fill:#4a7c9e
    style ASSESS fill:#4a7c9e
    style PLAN fill:#4a7c9e
    style PILOT fill:#4a7c9e
    style CUTOVER_PLAN fill:#4a7c9e
    style READINESS fill:#4a7c9e
    style MIGRATE fill:#4a7c9e
    style VALIDATE fill:#4a7c9e
    style DECOMMISSION fill:#4a7c9e
    style CLOSE fill:#4a7c9e
    style BIGBANG fill:#4a7c9e
    style PHASED fill:#4a7c9e
```

## Key Decision Gates

| Gate | Purpose |
|------|---------|
| **Cost & Performance benchmarks met?** | Validates ROI; avoids moving to cloud if costs exceed on-prem |
| **Compliance & Security approved?** | Ensures data residency and regulatory requirements met |
| **Pilot successful?** | De-risks cutover; validates migration process before production workloads |
| **All systems up & healthy?** | Confirms migration successful; triggers decommissioning of on-prem |

## Migration Strategies

### Lift & Shift
- Migrate VM/instance as-is to cloud
- Minimal code changes
- Fastest migration
- Downside: May not optimize for cloud (licensing costs, performance)

### Refactor/Modernize
- Rewrite for cloud-native (containers, serverless, managed services)
- Lower operating costs, better scalability
- Longer timeline
- Higher skill requirement

### Hybrid
- Keep some workloads on-prem (legacy, compliance-sensitive)
- Move others to cloud (web tier, analytics)
- Requires robust networking and security

## Phase Descriptions

### Phase 1: Authorize & Plan (3-8 weeks)
- Approve business case (ROI, timeline, risk)
- Assess on-prem inventory (apps, data, dependencies)
- Plan migration strategy (lift-shift, refactor, hybrid)
- Validate costs and performance vs. on-prem benchmarks
- Confirm compliance and security requirements

**Outputs**: Migration plan, cost model, compliance sign-off

### Phase 2: Pilot & Refine (4-8 weeks)
- Migrate non-critical workload to validate process
- Test networking, security, monitoring, disaster recovery
- Refine migration runbook based on learnings
- Gather team feedback and iterate

**Outputs**: Validated migration runbook, pilot report

### Phase 3: Cutover & Validate (1-2 days for big-bang, weeks for phased)
- Execute DNS switch and data sync
- Validate applications and data integrity
- Monitor performance and incident response
- Run user acceptance tests

**Outputs**: Cutover log, validation report, incident reports (if any)

### Phase 4: Decommission & Optimize (30-90 days)
- Run parallel on-prem/cloud for safety period
- Gradually reduce on-prem capacity
- Monitor cloud costs and performance
- Optimize instance types and Reserved Instances
- Document lessons and plan next wave

**Outputs**: Decommissioning report, lessons learned, cost optimization plan

## Example: AWS Migration (Lift & Shift)
1. **Authorize**: Budget approved, AWS landing zone designed, networking validated
2. **Plan**: Inventory 50 VMs, plan Database Migration Service for 10 DBs, design security groups
3. **Pilot**: Migrate 2 non-critical VMs, test failback procedure, refine runbook
4. **Cutover**: DNS cutover for pilot apps (1-2 hours downtime), data sync, validation
5. **Decommission**: Keep on-prem running 60 days, monitor costs, decommission
