# Software Release & Deployment Flowchart Template

For: Application launches, platform updates, library upgrades, code deployments, microservice rollouts

## Mermaid Diagram (Abbreviated - Extends Infrastructure Template)

```mermaid
flowchart TD
    START([START]) --> AUTH["Authorize Release<br/>Release notes • target systems • feature list • rollback strategy"]
    AUTH --> AUTHORIZED{Authorized?}
    AUTHORIZED -->|No| REWORK["Rework Requirements<br/>Revise scope, timeline, or resources"]
    REWORK --> AUTH
    
    AUTHORIZED -->|Yes| DESIGN["Design Release<br/>Deployment plan • canary/blue-green strategy • monitoring • performance baselines"]
    DESIGN --> SECURITY{Security & QA<br/>approved?}
    SECURITY -->|No| RESOLVE["Resolve Issues<br/>Code review, pen test, performance testing"]
    RESOLVE --> DESIGN
    
    SECURITY -->|Yes| BUILD["Build & Stage<br/>Container images • compiled artifacts • database migrations"]
    BUILD --> TEST["Automated Testing<br/>Unit • integration • end-to-end • performance tests"]
    TEST --> TESTS_PASS{Tests<br/>passed?}
    TESTS_PASS -->|No| FIX["Fix Failures<br/>Address test gaps, merge fixes"]
    FIX --> TEST
    
    TESTS_PASS -->|Yes| CLASSIFY{Deployment<br/>type}
    CLASSIFY -->|Emergency Hotfix| EMERGENCY["EMERGENCY DEPLOY<br/>Fast-track approval, skip staging<br/>Document urgency and risk"]
    CLASSIFY -->|Standard Release| STANDARD["STANDARD DEPLOY<br/>Deploy to staging, verify 24h<br/>Schedule production window"]
    
    EMERGENCY --> AUTH_SCHEDULE{Authorized &<br/>scheduled?}
    STANDARD --> STAGING["Stage Deployment<br/>Deploy to staging environment<br/>Validation & user testing 24h minimum"]
    STAGING --> STAGE_OK{Staging<br/>OK?}
    STAGE_OK -->|No| STAGE_FIX["Return to Dev<br/>Fix issues, rebuild, retest"]
    STAGE_FIX --> TEST
    STAGE_OK -->|Yes| AUTH_SCHEDULE
    
    AUTH_SCHEDULE -->|No| HOLD["Hold Release<br/>Reschedule deployment"]
    HOLD --> END_REJECT([END - Release Held])
    
    AUTH_SCHEDULE -->|Yes| READINESS["Pre-Deployment Checklist<br/>Database backups • rollback plan tested • monitoring/alerts configured<br/>Support team briefed • feature flags staged"]
    READINESS --> READY{Ready?}
    READY -->|No| GAPS["Close Gaps<br/>Complete outstanding items"]
    GAPS --> READINESS
    
    READY -->|Yes| DEPLOY["Deploy to Production<br/>Blue-green / canary / standard deployment<br/>Log all actions and deployment timestamps"]
    DEPLOY --> MONITOR["Monitor Post-Deploy<br/>Error rates • latency • database metrics<br/>User reports • feature flag health"]
    MONITOR --> HEALTH{System<br/>healthy?}
    
    HEALTH -->|Issues Found| INCIDENT["Incident Response<br/>Execute rollback to previous version<br/>or feature flag rollback"]
    INCIDENT --> RESTORE["Restore Service<br/>Confirm rollback successful<br/>Document incident & cause"]
    RESTORE --> ROOT_CAUSE{Root cause<br/>found?}
    ROOT_CAUSE -->|Yes - Fix & Retry| RESOLVE_FIX["Resolve Issue<br/>Apply fix, rebuild, return to testing"]
    RESOLVE_FIX --> TEST
    ROOT_CAUSE -->|No - Abort| END_FAIL([END - Release Rolled Back])
    
    HEALTH -->|Healthy| ACCEPTANCE["Run Acceptance Tests<br/>Business workflows • feature verification • compliance checks"]
    ACCEPTANCE --> ACCEPT_OK{All criteria<br/>met?}
    ACCEPT_OK -->|No| INCIDENT
    ACCEPT_OK -->|Yes| HANDOVER["Operational Handover<br/>Update runbooks • monitoring dashboards • support docs<br/>Train support team on new features"]
    
    HANDOVER --> CLOSE["Release Notes & Analysis<br/>Document changes, performance impact<br/>Capture lessons learned"]
    CLOSE --> IMPROVE["Continual Improvement<br/>Monitor performance metrics<br/>Gather user feedback<br/>Plan next release"]
    IMPROVE --> END_SUCCESS([END - Release Complete])
    
    style START fill:#2d9d78
    style END_SUCCESS fill:#2d9d78
    style END_REJECT fill:#c94c4c
    style END_FAIL fill:#c94c4c
    style INCIDENT fill:#c94c4c
    style RESTORE fill:#c94c4c
    style EMERGENCY fill:#d4a574
    style FIX fill:#d4a574
    style STAGE_FIX fill:#d4a574
    style GAPS fill:#d4a574
    style HOLD fill:#d4a574
    style RESOLVE fill:#d4a574
    style AUTH fill:#4a7c9e
    style DESIGN fill:#4a7c9e
    style BUILD fill:#4a7c9e
    style TEST fill:#4a7c9e
    style STAGING fill:#4a7c9e
    style READINESS fill:#4a7c9e
    style DEPLOY fill:#4a7c9e
    style MONITOR fill:#4a7c9e
    style ACCEPTANCE fill:#4a7c9e
    style HANDOVER fill:#4a7c9e
    style CLOSE fill:#4a7c9e
    style STANDARD fill:#4a7c9e
```

## Decision Gates Specific to Software

| Gate | Yes Path | No Path | Purpose |
|------|----------|---------|---------|
| **Security & QA approved?** | Build & stage | Code review, pen testing | Prevents shipping code with security or quality issues |
| **Tests passed?** | Build complete | Fix failures, re-test | Automated testing validates correctness before staging |
| **Staging OK?** | Authorize deployment | Return to dev, rebuild | Ensures release behaves correctly in production-like environment |
| **System healthy?** | Run acceptance tests | Rollback and incident response | Monitors actual production performance immediately post-deploy |
| **All criteria met?** | Handover to operations | Rollback | Confirms business objectives and compliance met in production |

## Deployment Strategy Options

### Blue-Green Deployment
- Keep two production environments (blue = current, green = new)
- Deploy to green, validate, then switch traffic
- Quick rollback: switch traffic back to blue
- Best for: Monolithic apps, zero-downtime requirement

### Canary Deployment
- Deploy to small % of users (5-10%) initially
- Monitor metrics, gradually increase % (10% → 25% → 100%)
- Catch issues affecting small user base before full rollout
- Best for: Microservices, risk-averse organizations, feature validation

### Feature Flags
- Deploy code to production, but feature hidden by flag
- Enable flag for % of users to validate
- Quick rollback: disable flag without redeploying
- Best for: Continuous deployment, A/B testing, gradual rollouts

## Phase Descriptions

### Phase 1: Authorize & Design (1-2 weeks)
- Get approval for scope, timeline, success criteria
- Design deployment strategy (blue-green, canary, standard)
- Plan rollback and contingency steps
- Identify monitoring needs and performance baselines

**Outputs**: Release plan, deployment procedure, monitoring spec

### Phase 2: Build & Test (1-2 weeks)
- Build artifacts (containers, compiled binaries, database migrations)
- Automated testing (unit, integration, end-to-end, performance)
- Code review and security scanning
- Staging deployment and manual testing (24h minimum)

**Outputs**: Build artifacts, test results, staging sign-off

### Phase 3: Deploy & Validate (Hours to 1 day)
- Pre-deployment: Final checks (backups, monitoring, support ready)
- Deploy using chosen strategy (blue-green, canary, feature flag)
- Monitor immediately (errors, latency, database, user impact)
- Run acceptance tests in production

**Outputs**: Deployment log, monitoring data, acceptance test results

### Phase 4: Optimize & Learn (1-2 weeks)
- Monitor performance metrics over time
- Gather user feedback and issue reports
- Document lessons learned (what went well, what to improve)
- Plan optimizations for next release

**Outputs**: Performance report, lessons doc, next release ideas

## Example: Mobile App Release
- Phase 1: Approve feature set, targeting 50% of users on day 1
- Phase 2: Build, test, stage on internal devices, beta testers
- Phase 3: Deploy via feature flag to 5% (Americas), monitor for 4h, expand to 50%, then 100% next day
- Phase 4: Monitor crash rates, performance, user ratings for 2 weeks

## Example: Library Upgrade (npm, pip, maven)
- Phase 1: Approve scope (which versions, breaking changes, deprecations)
- Phase 2: Test in staging, run full test suite, check for regressions
- Phase 3: Deploy via canary (5% traffic first), monitor error rates
- Phase 4: If stable, complete rollout; if issues, rollback and investigate
