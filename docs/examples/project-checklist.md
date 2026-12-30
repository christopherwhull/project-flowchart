# Project Launch & Readiness Checklist

Use this checklist to validate a project before moving from development to production.

## Readiness Gate Flowchart

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;overflow-x:auto;">
  <svg viewBox="0 0 960 230" width="100%" style="max-width:960px;display:block;margin:auto;font-family:Roboto,system-ui,sans-serif;">
    <defs>
      <marker id="arrow-chk" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/>
      </marker>
    </defs>
    <!-- Phase Boxes -->
    <rect x="10" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="95" y="42" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">1. Requirement Building</text>
    <text x="95" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Intake &amp; Stakeholder Reqs</text>
    <text x="95" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Capacity, Tier &amp; NFRs</text>
    <line x1="180" y1="64" x2="202" y2="64" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-chk)"/>

    <rect x="204" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="289" y="42" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">2. Architecture</text>
    <text x="289" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Tier &amp; SPOF Check</text>
    <text x="289" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Data-Flow &amp; Diagrams</text>
    <line x1="374" y1="64" x2="396" y2="64" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-chk)"/>

    <rect x="398" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="483" y="42" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">3. Security &amp; Reliability</text>
    <text x="483" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">IAM, TLS &amp; Secrets</text>
    <text x="483" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Autoscale &amp; Backups</text>
    <line x1="568" y1="64" x2="590" y2="64" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-chk)"/>

    <rect x="592" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="677" y="42" text-anchor="middle" fill="#38d9a9" font-size="12" font-weight="700">4. Observability</text>
    <text x="677" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">SLIs, Alerts &amp; Logs</text>
    <text x="677" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">On-Call Runbooks</text>
    <line x1="762" y1="64" x2="784" y2="64" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrow-chk)"/>

    <rect x="786" y="18" width="164" height="92" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="868" y="42" text-anchor="middle" fill="#38d9a9" font-size="12" font-weight="700">5. Sign-Off</text>
    <text x="868" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Owner &amp; SRE Review</text>
    <text x="868" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Prod Launch Approval</text>

    <!-- Governance Gates Row -->
    <text x="10" y="142" fill="#ffd43b" font-size="11" font-weight="700">GOVERNANCE GATES:</text>
    <rect x="10" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="84" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Gate 0: Business Case</text>
    <text x="84" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Intake &amp; Tiering</text>

    <rect x="168" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="242" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Design Gate 1: AIA</text>
    <text x="242" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Arch &amp; SPOF Review</text>

    <rect x="326" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="400" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Design Gate 2: LLD</text>
    <text x="400" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Sec &amp; Capacity Specs</text>

    <rect x="484" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="558" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Gate 2: CAB</text>
    <text x="558" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Prod Change Approval</text>

    <rect x="642" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="716" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Readiness Gate</text>
    <text x="716" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">SLIs, Backups &amp; Probes</text>

    <rect x="800" y="152" width="150" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="875" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Acceptance / Handover</text>
    <text x="875" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Owner &amp; SRE Sign-Off</text>
  </svg>
</div>

## Pre-Production Timeline

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;font-family:Roboto,system-ui,sans-serif;color:#e2e8f0;">
  <div style="font-size:13px;font-weight:700;color:#4ea1ff;margin-bottom:12px;">Pre-Production Readiness Timeline (9 Days)</div>
  <div style="display:grid;grid-template-columns:210px 1fr;gap:10px 14px;align-items:center;font-size:12px;">
    <div>1. Requirement Building (NFRs)</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:0%;width:11%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">1d</div></div>
    <div>2. Arch &amp; Sec (AIA / LLD)</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:11%;width:33%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">3d</div></div>
    <div>3. Load, Backup &amp; CAB</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:44%;width:34%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">3d</div></div>
    <div>4. SLIs, Readiness &amp; Handover</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:78%;width:22%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">2d</div></div>
  </div>
  <div style="margin-top:12px;padding-top:10px;border-top:1px solid #1e293b;font-size:11px;color:#ffd43b;">
    <strong>Governance Gates:</strong> Gate 0: Business Case &rarr; Design Gate 1: AIA &rarr; Design Gate 2: LLD &rarr; Gate 2: CAB &rarr; Readiness Gate &rarr; Acceptance / Handover
  </div>
</div>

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
