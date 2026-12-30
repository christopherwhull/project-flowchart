# Project Launch & Readiness Checklist

Use this checklist to validate a project before moving from development to production.

## Readiness Gate Flowchart

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;">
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
    <text x="716" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Testing &amp; PO Signoff</text>
    <text x="716" y="188" text-anchor="middle" fill="#94a3b8" font-size="9">Project Owner Testing Signoff</text>

    <rect x="800" y="152" width="150" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="875" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Acceptance / Handover</text>
    <text x="875" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Owner &amp; SRE Sign-Off</text>
  </svg>
</div>

## Gates, Choices, Requirement & Design Approvals

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;">
  <svg viewBox="0 0 1120 340" width="100%" style="max-width:1120px;display:block;margin:auto;font-family:Roboto,system-ui,sans-serif;">
    <defs>
      <marker id="arr-b-chk" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/></marker>
      <marker id="arr-g-chk" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/></marker>
      <marker id="arr-y-chk" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/></marker>
      <marker id="arr-r-chk" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/></marker>
    </defs>

    <!-- Legend -->
    <rect x="12" y="10" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="30" y="20" fill="#94a3b8" font-size="10.5">Stage / Build</text>
    <polygon points="122,10 130,16 122,22 114,16" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="138" y="20" fill="#94a3b8" font-size="10.5">Decision Gate</text>
    <line x1="230" y1="16" x2="252" y2="16" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-chk)"/>
    <text x="258" y="20" fill="#38d9a9" font-size="10.5">Approve</text>
    <line x1="322" y1="16" x2="344" y2="16" stroke="#ffd43b" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-y-chk)"/>
    <text x="350" y="20" fill="#ffd43b" font-size="10.5">Conditional / Rework</text>
    <line x1="472" y1="16" x2="494" y2="16" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arr-r-chk)"/>
    <text x="500" y="20" fill="#ff6b6b" font-size="10.5">Reject / Rollback</text>

    <!-- 1. Requirement Building -->
    <rect x="12" y="95" width="112" height="62" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="68" y="118" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Requirement</text>
    <text x="68" y="133" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Building</text>
    <text x="68" y="148" text-anchor="middle" fill="#94a3b8" font-size="9">Tier &amp; NFRs</text>
    <line x1="124" y1="126" x2="146" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-chk)"/>

    <!-- Gate 0 -->
    <polygon points="188,88 228,126 188,164 148,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="188" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Gate 0</text>
    <text x="188" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">Bus. Case</text>
    <line x1="228" y1="126" x2="262" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-chk)"/>
    <text x="245" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 188 88 L 188 58 L 68 58 L 68 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-chk)"/>
    <text x="128" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Clarify Tier/SLAs</text>
    <line x1="188" y1="164" x2="188" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-chk)"/>
    <rect x="140" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="188" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Defer Launch</text>

    <!-- Design Gate 1 (AIA) -->
    <polygon points="304,88 344,126 304,164 264,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="304" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Design G1</text>
    <text x="304" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">AIA Appr.</text>
    <line x1="344" y1="126" x2="378" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-chk)"/>
    <text x="361" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 304 88 L 304 58 L 210 58 L 210 96" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-chk)"/>
    <text x="262" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Eliminate SPOF</text>
    <line x1="304" y1="164" x2="304" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-chk)"/>
    <rect x="256" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="304" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Redesign Arch</text>

    <!-- Design Gate 2 (LLD) -->
    <polygon points="420,88 460,126 420,164 380,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="420" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Design G2</text>
    <text x="420" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">LLD Appr.</text>
    <line x1="460" y1="126" x2="494" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-chk)"/>
    <text x="477" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 420 88 L 420 58 L 326 58 L 326 96" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-chk)"/>
    <text x="378" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Fix IAM/Backups</text>
    <line x1="420" y1="164" x2="420" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-chk)"/>
    <rect x="372" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="420" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Halt Build</text>

    <!-- Build & Testing -->
    <rect x="496" y="95" width="110" height="62" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="551" y="118" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Build &amp; Testing</text>
    <text x="551" y="133" text-anchor="middle" fill="#e2e8f0" font-size="9.5">SLIs, Alerts &amp; TLS</text>
    <text x="551" y="147" text-anchor="middle" fill="#94a3b8" font-size="9">On-Call Runbook</text>
    <line x1="606" y1="126" x2="634" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-chk)"/>

    <!-- Gate 2 (CAB) -->
    <polygon points="676,88 716,126 676,164 636,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="676" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Gate 2</text>
    <text x="676" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">CAB Appr.</text>
    <line x1="716" y1="126" x2="750" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-chk)"/>
    <text x="733" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 676 88 L 676 58 L 551 58 L 551 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-chk)"/>
    <text x="614" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Update Runbook</text>
    <line x1="676" y1="164" x2="676" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-chk)"/>
    <rect x="628" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="676" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Cancel Launch</text>

    <!-- Project Owner Testing Signoff -->
    <polygon points="792,88 832,126 792,164 752,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="792" y="118" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Project Owner</text>
    <text x="792" y="131" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Testing Signoff</text>
    <line x1="832" y1="126" x2="876" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-chk)"/>
    <text x="854" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 792 88 L 792 58 L 580 58 L 580 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-chk)"/>
    <text x="735" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Fix Alerts/Logs</text>
    <line x1="792" y1="164" x2="792" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-chk)"/>
    <rect x="744" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="792" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Revert Staging</text>

    <!-- Acceptance -->
    <rect x="878" y="95" width="122" height="62" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
    <text x="939" y="118" text-anchor="middle" fill="#38d9a9" font-size="11" font-weight="700">Acceptance</text>
    <text x="939" y="133" text-anchor="middle" fill="#e2e8f0" font-size="9.5">Owner &amp; SRE</text>
    <text x="939" y="147" text-anchor="middle" fill="#94a3b8" font-size="9">Prod Sign-Off</text>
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
    <strong>Governance Gates:</strong> Gate 0: Business Case &rarr; Design Gate 1: AIA &rarr; Design Gate 2: LLD &rarr; Gate 2: CAB &rarr; Testing &amp; Project Owner Testing Signoff &rarr; Acceptance / Handover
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

## 5. Stakeholder Sign-Off
- [ ] **Business / Stakeholder Sponsor:** Confirms the delivered capability meets business requirements, SLA targets, and go-live timing.
- [ ] **Network / Infrastructure Lead:** Verifies L1–L3 connectivity, routing, firewall/F5 VIPs, and physical/virtual capacity are production-ready.
- [ ] **Security / Compliance Reviewer:** Confirms vulnerability scans, TLS/cipher posture, access controls, and audit logging meet policy.
- [ ] **Platform / SRE Reviewer:** Validates monitoring, alerting, capacity headroom, backups, and automated rollback/failover readiness.
- [ ] **Operations / Day-2 Owner:** Confirms runbooks, escalation paths, CMDB records, and on-call support handoff are complete before cutover.
