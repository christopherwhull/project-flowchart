# Capacity & Headroom Report (Example)

**Reporting Period:** 2026-12-01 to 2026-12-30  
**Environment:** Production (`us-central1`)  
**Prepared By:** Platform Engineering

---

## 1. Executive Summary

Overall cluster utilization remains healthy at **54% CPU** and **61% memory** during peak business hours. One service (`analytics-worker`) is approaching its memory ceiling (86% peak) and is scheduled for vertical scaling in the next maintenance window.

## Capacity Escalation Flowchart

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;overflow-x:auto;">
  <svg viewBox="0 0 960 230" width="100%" style="max-width:960px;display:block;margin:auto;font-family:Roboto,system-ui,sans-serif;">
    <defs>
      <marker id="arrow-cap" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/>
      </marker>
    </defs>
    <!-- Phase Boxes -->
    <rect x="10" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="95" y="42" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">1. Requirement Building</text>
    <text x="95" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Intake &amp; Stakeholder Reqs</text>
    <text x="95" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Capacity SLAs &amp; NFRs</text>
    <line x1="180" y1="64" x2="202" y2="64" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-cap)"/>

    <rect x="204" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="289" y="42" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">2. Collect Metrics</text>
    <text x="289" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Peak CPU, Memory &amp; Disk</text>
    <text x="289" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">us-central1 Prod</text>
    <line x1="374" y1="64" x2="396" y2="64" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-cap)"/>

    <rect x="398" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="483" y="42" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">3. Threshold Check</text>
    <text x="483" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Utilization &gt;= 80%?</text>
    <text x="483" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">analytics-worker: 86%</text>
    <line x1="568" y1="64" x2="590" y2="64" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-cap)"/>

    <rect x="592" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="677" y="42" text-anchor="middle" fill="#38d9a9" font-size="12" font-weight="700">4. Remediate</text>
    <text x="677" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Scale 2Gi -&gt; 4Gi</text>
    <text x="677" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Archive &gt;180d Partitions</text>
    <line x1="762" y1="64" x2="784" y2="64" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrow-cap)"/>

    <rect x="786" y="18" width="164" height="92" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="868" y="42" text-anchor="middle" fill="#38d9a9" font-size="12" font-weight="700">5. Verify Headroom</text>
    <text x="868" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Re-Run Load Test</text>
    <text x="868" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Confirm 40% Tier 1</text>

    <!-- Governance Gates Row -->
    <text x="10" y="142" fill="#ffd43b" font-size="11" font-weight="700">GOVERNANCE GATES:</text>
    <rect x="10" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="84" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Gate 0: Business Case</text>
    <text x="84" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Headroom &amp; NFR Scope</text>

    <rect x="168" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="242" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Design Gate 1: AIA</text>
    <text x="242" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Cluster &amp; Tiering</text>

    <rect x="326" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="400" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Design Gate 2: LLD</text>
    <text x="400" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">2Gi-&gt;4Gi &amp; Retention</text>

    <rect x="484" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="558" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Gate 2: CAB</text>
    <text x="558" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Scaling Window CRQ</text>

    <rect x="642" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="716" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Readiness Gate</text>
    <text x="716" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Load Test &amp; Headroom</text>

    <rect x="800" y="152" width="150" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="875" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Acceptance / Handover</text>
    <text x="875" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Report &amp; Ops Sign-Off</text>
  </svg>
</div>

## Remediation Timeline

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;font-family:Roboto,system-ui,sans-serif;color:#e2e8f0;">
  <div style="font-size:13px;font-weight:700;color:#4ea1ff;margin-bottom:12px;">Capacity Remediation Timeline (6 Days)</div>
  <div style="display:grid;grid-template-columns:210px 1fr;gap:10px 14px;align-items:center;font-size:12px;">
    <div>1. Requirement Building (NFRs)</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:0%;width:17%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">1d</div></div>
    <div>2. Scale analytics-worker</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:17%;width:33%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">2d</div></div>
    <div>3. Load Test checkout-api</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:50%;width:50%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">3d</div></div>
    <div>4. Archive events-warehouse</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:17%;width:66%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">4d</div></div>
  </div>
  <div style="margin-top:12px;padding-top:10px;border-top:1px solid #1e293b;font-size:11px;color:#ffd43b;">
    <strong>Governance Gates:</strong> Gate 0: Business Case &rarr; Design Gate 1: AIA &rarr; Design Gate 2: LLD &rarr; Gate 2: CAB &rarr; Readiness Gate &rarr; Acceptance / Handover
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
