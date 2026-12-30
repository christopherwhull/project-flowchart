# Project Launch & Readiness Checklist

Use this checklist to validate a project before moving from development to production.

## Readiness Gate Flowchart

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;overflow-x:auto;">
  <svg viewBox="0 0 860 150" width="100%" style="max-width:860px;display:block;margin:auto;font-family:Roboto,system-ui,sans-serif;">
    <defs>
      <marker id="arrow-chk" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/>
      </marker>
    </defs>
    <rect x="10" y="30" width="150" height="80" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="85" y="65" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">1. Architecture</text>
    <text x="85" y="85" text-anchor="middle" fill="#94a3b8" font-size="11">Tier &amp; SPOF Check</text>
    <line x1="160" y1="70" x2="184" y2="70" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-chk)"/>

    <rect x="186" y="30" width="150" height="80" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="261" y="65" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">2. Security</text>
    <text x="261" y="85" text-anchor="middle" fill="#94a3b8" font-size="11">IAM, TLS &amp; Secrets</text>
    <line x1="336" y1="70" x2="360" y2="70" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-chk)"/>

    <rect x="362" y="30" width="150" height="80" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="437" y="65" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">3. Reliability</text>
    <text x="437" y="85" text-anchor="middle" fill="#94a3b8" font-size="11">Autoscale &amp; Backups</text>
    <line x1="512" y1="70" x2="536" y2="70" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-chk)"/>

    <rect x="538" y="30" width="150" height="80" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="613" y="65" text-anchor="middle" fill="#38d9a9" font-size="12" font-weight="700">4. Observability</text>
    <text x="613" y="85" text-anchor="middle" fill="#94a3b8" font-size="11">SLIs &amp; Runbooks</text>
    <line x1="688" y1="70" x2="712" y2="70" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrow-chk)"/>

    <rect x="714" y="30" width="136" height="80" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="782" y="65" text-anchor="middle" fill="#38d9a9" font-size="12" font-weight="700">5. Sign-Off</text>
    <text x="782" y="85" text-anchor="middle" fill="#e2e8f0" font-size="11">Owner &amp; SRE</text>
  </svg>
</div>

## Pre-Production Timeline

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;font-family:Roboto,system-ui,sans-serif;color:#e2e8f0;">
  <div style="font-size:13px;font-weight:700;color:#4ea1ff;margin-bottom:12px;">Pre-Production Readiness Timeline (8 Days)</div>
  <div style="display:grid;grid-template-columns:190px 1fr;gap:10px 14px;align-items:center;font-size:12px;">
    <div>Gates 1–2: Arch &amp; Sec</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:0%;width:37.5%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">3d</div></div>
    <div>Gate 3: Load &amp; Backup</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:37.5%;width:37.5%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">3d</div></div>
    <div>Gates 4–5: SLIs &amp; Sign-Off</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:75%;width:25%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">2d</div></div>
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
