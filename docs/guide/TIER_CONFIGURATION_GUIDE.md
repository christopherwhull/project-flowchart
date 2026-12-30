# Tier Configuration Guide

This guide explains how to configure workload, environment, and service tiers for projects tracked in `project-flowchart`.

## 1. Tier Definitions

| Tier | Typical Use Case | Availability Target | Backup / RPO | Recovery / RTO |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1 (Mission Critical)** | Customer-facing production, core auth, billing | 99.99% | ≤ 15 min | ≤ 30 min |
| **Tier 2 (Business Important)** | Internal operations, reporting, staging mirrors | 99.9% | ≤ 4 hours | ≤ 4 hours |
| **Tier 3 (Standard / Dev)** | Development, sandboxes, batch experiments | 99.0% | Daily | ≤ 24 hours |

## 2. Configuration Matrix

### Compute & Scaling
- **Tier 1**: Multi-AZ or multi-region active-active; minimum 2 replicas per zone; HPA enabled with 60% CPU / 70% memory target.
- **Tier 2**: Multi-AZ active-passive or 2+ replicas; HPA enabled with 75% CPU target.
- **Tier 3**: Single-zone; 1 replica default; scale-to-zero allowed outside business hours.

### Networking & Ingress
- **Tier 1**: Dedicated load balancer, WAF enabled, strict egress allowlist, TLS 1.2+ enforced.
- **Tier 2**: Shared ingress controller, TLS 1.2+ enforced, standard VPC security groups.
- **Tier 3**: Internal-only ingress or VPN-gated access.

### Observability & Alerting
- **Tier 1**: 1-minute metric resolution, synthetic probes every 60s, PagerDuty/on-call escalation.
- **Tier 2**: 5-minute metric resolution, Slack/Teams channel alerts during business hours.
- **Tier 3**: Standard logs retained 14 days, no paging alerts.

## 3. Example Tier Override (`tier-config.yaml`)

```yaml
service: checkout-api
tier: tier-1
region: us-central1
replicas:
  min: 3
  max: 12
autoscaling:
  cpu_utilization_target: 60
  memory_utilization_target: 70
backup:
  enabled: true
  schedule: "*/15 * * * *"
  retention_days: 35
alerts:
  page_on_error_rate_pct: 1.0
  page_on_p99_latency_ms: 450
```

## 4. Promotion Checklist

Before promoting a service from Tier 3 → Tier 2 or Tier 2 → Tier 1:
1. Verify automated backups and test a restore in staging.
2. Confirm health checks (`/healthz`, `/readyz`) are wired to the load balancer.
3. Validate alert routing and runbook links.
4. Review capacity headroom (at least 40% peak buffer for Tier 1).
