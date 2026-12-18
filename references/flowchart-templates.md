# Project Flowchart Templates

This directory contains ITIL 4-aligned flowchart templates for different project types. Each template structures the four phases with appropriate decision gates and exception handling.

## Template Selection Guide

| Project Type | Template File | Best For | Key Decision Gates |
|--------------|---------------|----------|-------------------|
| Infrastructure Deployment | template-infrastructure.md | Server upgrades, network changes, storage rollouts, appliance implementations (F5, Citrix, etc.) | Design approval, readiness validation, impact assessment, operational handover |
| Software Development & Release | template-software.md | Application launches, platform updates, library upgrades, code deployments | Architecture review, security approval, QA sign-off, production readiness |
| Cloud Migration | template-cloud-migration.md | On-prem to cloud, infrastructure refactoring, multi-cloud strategies | Compliance validation, cost/performance benchmarks, cutover readiness, rollback trigger points |
| Organizational Change | template-organizational-change.md | Process redesign, tool rollout, training programs, compliance initiatives | Stakeholder alignment, training completion, readiness assessment, support escalation |

## Common Elements Across All Templates

All templates follow this structure:

### Phase 1: Govern & Design
- Authorize project (scope, outcomes, sponsor, service owner, stakeholders)
- Assess services, dependencies & risk
- Design solution (acceptance tests, implementation plan, rollback strategy)
- Security & design approval gate
- Create separate change records (one per deliverable package)

### Phase 2: Authorize Change
- Classify change (Emergency vs. Normal)
  - **Emergency**: Fast-track via emergency authority; document urgency, risk, approval
  - **Normal**: RFC, change review, schedule, whitelist access
- Authorized & scheduled gate
- Hold/reschedule if not ready

### Phase 3: Implement & Validate
- Readiness gate (access, approvals, backup, rollback, monitoring, window)
- Implement approved scope
- Impact or failure decision
  - If impact: Manage incident → Execute rollback → Restore & verify service
  - If no impact: Run acceptance tests
- Criteria met gate
- Operational handover (config, runbooks, monitoring, support)
- Close change & review

### Phase 4: Transition & Improve
- All packages accepted & risks assigned gate
- Sponsor/service-owner acceptance
- Close project
- Continual improvement (monitor outcomes, feed lessons into future work)

## Mermaid Diagram Format

Each template is provided as a Mermaid flowchart, which can be:
- Rendered as SVG in Claude Docs
- Edited and updated iteratively
- Exported to Visio, PowerPoint, or image formats
- Version controlled in git (text-based)

**Rendering in Claude Docs:**
```
```mermaid
flowchart TD
    START([START])
    ...
```
```

## Color Coding

- **Green (#2d9d78)**: Start, success, completion states
- **Blue (#4a7c9e)**: Action/task states  
- **Orange (#d4a574)**: Exception paths, emergency routes
- **Diamond shapes**: Decision gates (Yes/No)
- **Red (#c94c4c)**: Failure, rollback, incident states

## Customization Notes

These are templates — encourage users to customize based on their organization's:
- Approval hierarchies (add/remove sign-offs)
- Compliance requirements (security gates, audit requirements)
- Phase names (use domain-specific language)
- Decision criteria (risk thresholds, performance benchmarks)

Gate labels should be specific: instead of "Approved?" use "Design & security approved?" or "Cost & performance benchmarks met?"
