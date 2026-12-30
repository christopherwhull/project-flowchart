# Project Launch & Readiness Checklist

Use this checklist to validate a project before moving from development to production.

## Readiness Gate Flowchart

```mermaid
flowchart LR
    A[Architecture & Design] --> B[Security & Access]
    B --> C[Reliability & Capacity]
    C --> D[Observability & Ops]
    D --> E{All Gates Pass?}
    E -->|Yes| F[Owner & SRE Sign-Off]
    E -->|No| G[Remediate & Re-Verify]
    G --> E
```

## Pre-Production Timeline

```mermaid
gantt
    title Pre-Production Readiness Timeline
    dateFormat  YYYY-MM-DD
    section Gate 1-2
    Architecture & Security Review  :g1, 2026-03-02, 3d
    section Gate 3
    Load Test & Backup Restore      :g2, after g1, 3d
    section Gate 4-5
    SLI Alerts, Runbook & Sign-Off  :g3, after g2, 2d
```

## 1. Architecture & Design
- [ ] System diagram and data-flow documentation are up to date.
- [ ] Service tier (`Tier 1`, `Tier 2`, or `Tier 3`) is assigned and documented.
- [ ] Single points of failure are identified and mitigated.

## 2. Security & Access
- [ ] Secrets are stored in a managed secret store (no plaintext credentials in repo).
- [ ] Least-privilege IAM roles and service accounts are configured.
- [ ] TLS is enforced for all external and internal service-to-service traffic.
- [ ] Dependency vulnerability scan passes with no critical/high unmitigated findings.

## 3. Reliability & Capacity
- [ ] Resource requests and limits (CPU, memory, disk) are defined.
- [ ] Autoscaling policies and min/max replica counts are tested under load.
- [ ] Graceful shutdown (`SIGTERM`) and readiness/liveness probes are implemented.
- [ ] Database/storage backups are scheduled and a restore has been verified.

## 4. Observability & Operations
- [ ] Structured logging is enabled and shipped to centralized log storage.
- [ ] Key SLIs (latency, error rate, saturation) have dashboards and alerts.
- [ ] On-call runbook exists with escalation contacts and rollback steps.

## 5. Sign-Off
- **Project Owner:** ______________________  **Date:** __________
- **Platform / SRE Reviewer:** _____________  **Date:** __________
