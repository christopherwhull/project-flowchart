# Capacity & Headroom Report (Example)

**Reporting Period:** 2026-12-01 to 2026-12-30  
**Environment:** Production (`us-central1`)  
**Prepared By:** Platform Engineering

---

## 1. Executive Summary

Overall cluster utilization remains healthy at **54% CPU** and **61% memory** during peak business hours. One service (`analytics-worker`) is approaching its memory ceiling (86% peak) and is scheduled for vertical scaling in the next maintenance window.

## 2. Service-Level Utilization

| Service | Tier | Replicas (Min/Max) | Peak CPU | Peak Memory | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `api-gateway` | Tier 1 | 4 / 12 | 48% | 52% | Healthy |
| `checkout-api` | Tier 1 | 3 / 10 | 55% | 60% | Healthy |
| `analytics-worker` | Tier 2 | 2 / 6 | 62% | 86% | Watch |
| `report-exporter` | Tier 3 | 1 / 2 | 31% | 44% | Healthy |

## 3. Storage & Database Headroom

| Store | Allocated | Used | Growth / Week | Days to 80% | Action |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `orders-db` | 2,000 GB | 1,180 GB (59%) | +28 GB | ~105 days | None |
| `events-warehouse` | 10,000 GB | 6,400 GB (64%) | +180 GB | ~62 days | Review retention |

## 4. Recommendations

1. **Increase `analytics-worker` memory limit** from `2Gi` to `4Gi` before the Q1 traffic bump.
2. **Archive `events-warehouse` partitions** older than 180 days to cold object storage to keep growth flat.
3. **Re-run load test** on `checkout-api` after the next release to confirm 40% Tier 1 peak headroom.
