# Capacity & Headroom Report (Example)

**Reporting Period:** 2026-12-01 to 2026-12-30  
**Environment:** Production (`us-central1`)  
**Prepared By:** Platform Engineering

---

## 1. Executive Summary

Overall cluster utilization remains healthy at **54% CPU** and **61% memory** during peak business hours. One service (`analytics-worker`) is approaching its memory ceiling (86% peak) and is scheduled for vertical scaling in the next maintenance window.

## Capacity Escalation Flowchart

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;overflow-x:auto;">
  <svg viewBox="0 0 860 150" width="100%" style="max-width:860px;display:block;margin:auto;font-family:Roboto,system-ui,sans-serif;">
    <defs>
      <marker id="arrow-cap" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/>
      </marker>
    </defs>
    <rect x="10" y="25" width="185" height="96" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="102" y="55" text-anchor="middle" fill="#4ea1ff" font-size="13" font-weight="700">1. Collect Metrics</text>
    <text x="102" y="77" text-anchor="middle" fill="#e2e8f0" font-size="11">Peak CPU, Memory &amp; Disk</text>
    <text x="102" y="95" text-anchor="middle" fill="#94a3b8" font-size="11">us-central1 Prod</text>
    <line x1="195" y1="73" x2="225" y2="73" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-cap)"/>

    <rect x="227" y="25" width="185" height="96" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="319" y="55" text-anchor="middle" fill="#4ea1ff" font-size="13" font-weight="700">2. Threshold Check</text>
    <text x="319" y="77" text-anchor="middle" fill="#e2e8f0" font-size="11">Utilization &gt;= 80%?</text>
    <text x="319" y="95" text-anchor="middle" fill="#94a3b8" font-size="11">analytics-worker: 86%</text>
    <line x1="412" y1="73" x2="442" y2="73" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-cap)"/>

    <rect x="444" y="25" width="185" height="96" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="536" y="55" text-anchor="middle" fill="#38d9a9" font-size="13" font-weight="700">3. Remediate</text>
    <text x="536" y="77" text-anchor="middle" fill="#e2e8f0" font-size="11">Scale 2Gi -&gt; 4Gi</text>
    <text x="536" y="95" text-anchor="middle" fill="#94a3b8" font-size="11">Archive &gt;180d Partitions</text>
    <line x1="629" y1="73" x2="659" y2="73" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrow-cap)"/>

    <rect x="661" y="25" width="185" height="96" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="753" y="55" text-anchor="middle" fill="#38d9a9" font-size="13" font-weight="700">4. Verify Headroom</text>
    <text x="753" y="77" text-anchor="middle" fill="#e2e8f0" font-size="11">Re-Run Load Test</text>
    <text x="753" y="95" text-anchor="middle" fill="#94a3b8" font-size="11">Confirm 40% Tier 1</text>
  </svg>
</div>

## Remediation Timeline

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;font-family:Roboto,system-ui,sans-serif;color:#e2e8f0;">
  <div style="font-size:13px;font-weight:700;color:#4ea1ff;margin-bottom:12px;">Capacity Remediation Timeline (5 Days)</div>
  <div style="display:grid;grid-template-columns:190px 1fr;gap:10px 14px;align-items:center;font-size:12px;">
    <div>Scale analytics-worker</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:0%;width:40%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">2d</div></div>
    <div>Load Test checkout-api</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:40%;width:60%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">3d</div></div>
    <div>Archive events-warehouse</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:0%;width:80%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">4d</div></div>
  </div>
</div>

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
