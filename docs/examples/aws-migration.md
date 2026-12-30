# AWS Migration Example

This example walks through an end-to-end enterprise workload migration from an on-premises data center to AWS across the 4 ITIL phases.

## End-to-End Flowchart

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;overflow-x:auto;">
  <svg viewBox="0 0 960 230" width="100%" style="max-width:960px;display:block;margin:auto;font-family:Roboto,system-ui,sans-serif;">
    <defs>
      <marker id="arrow-aws" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/>
      </marker>
    </defs>
    <!-- Phase Boxes -->
    <rect x="10" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="95" y="42" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">1. Requirement Building</text>
    <text x="95" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Intake &amp; Stakeholder Reqs</text>
    <text x="95" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Capacity, Latency &amp; NFRs</text>
    <line x1="180" y1="64" x2="202" y2="64" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-aws)"/>

    <rect x="204" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="289" y="42" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">2. Architecture (AIA)</text>
    <text x="289" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">DX / TGW &amp; VPC CIDRs</text>
    <text x="289" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Hybrid WAN &amp; Risk Tier</text>
    <line x1="374" y1="64" x2="396" y2="64" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-aws)"/>

    <rect x="398" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="483" y="42" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">3. Detailed Design (LLD)</text>
    <text x="483" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">SGs, NACLs &amp; FW Rules</text>
    <text x="483" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">BGP MED &amp; F5 GTM/LTM</text>
    <line x1="568" y1="64" x2="590" y2="64" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-aws)"/>

    <rect x="592" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="677" y="42" text-anchor="middle" fill="#38d9a9" font-size="12" font-weight="700">4. Build &amp; Change</text>
    <text x="677" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Provision VPC, TGW &amp; BGP</text>
    <text x="677" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">CRQ &amp; Backout Runbook</text>
    <line x1="762" y1="64" x2="784" y2="64" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrow-aws)"/>

    <rect x="786" y="18" width="164" height="92" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="868" y="42" text-anchor="middle" fill="#38d9a9" font-size="12" font-weight="700">5. Cutover &amp; Ops</text>
    <text x="868" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Shift DNS / GTM Weight</text>
    <text x="868" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Verify BGP &amp; Update CMDB</text>

    <!-- Governance Gates Row -->
    <text x="10" y="142" fill="#ffd43b" font-size="11" font-weight="700">GOVERNANCE GATES:</text>
    <rect x="10" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="84" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Gate 0: Business Case</text>
    <text x="84" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Intake &amp; NFR Sign-Off</text>

    <rect x="168" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="242" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Design Gate 1: AIA</text>
    <text x="242" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">DX/TGW &amp; CIDR Check</text>

    <rect x="326" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="400" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Design Gate 2: LLD</text>
    <text x="400" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Cloud/Net/Sec Peer Review</text>

    <rect x="484" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="558" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Gate 2: CAB</text>
    <text x="558" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">CRQ &amp; Maintenance Window</text>

    <rect x="642" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="716" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Readiness Gate</text>
    <text x="716" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Pre-Cutover &amp; Backout</text>

    <rect x="800" y="152" width="150" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="875" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Acceptance / Handover</text>
    <text x="875" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">CMDB &amp; Ops Transition</text>
  </svg>
</div>

## Migration Timeline

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;font-family:Roboto,system-ui,sans-serif;color:#e2e8f0;">
  <div style="font-size:13px;font-weight:700;color:#4ea1ff;margin-bottom:12px;">AWS Migration Phase Timeline (22 Days)</div>
  <div style="display:grid;grid-template-columns:210px 1fr;gap:10px 14px;align-items:center;font-size:12px;">
    <div>1. Requirement Building (Intake/NFRs)</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:0%;width:14%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">3d</div></div>
    <div>2. AIA &amp; LLD (DX / TGW &amp; SGs)</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:14%;width:41%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">9d</div></div>
    <div>3. Build &amp; CAB</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:55%;width:36%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">8d</div></div>
    <div>4. Cutover &amp; Handover</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:91%;width:9%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">2d</div></div>
  </div>
  <div style="margin-top:12px;padding-top:10px;border-top:1px solid #1e293b;font-size:11px;color:#ffd43b;">
    <strong>Governance Gates:</strong> Gate 0: Business Case &rarr; Design Gate 1: AIA &rarr; Design Gate 2: LLD &rarr; Gate 2: CAB &rarr; Readiness Gate &rarr; Acceptance / Handover
  </div>
</div>

## Phase Breakdown

### 1. Initiation & Intake
- **Inputs:** Completed [PM-TO-ENGINEERING-HANDOFF-QUESTIONNAIRE.md](../guide/PM-TO-ENGINEERING-HANDOFF-QUESTIONNAIRE.md) with on-prem source subnets, target AWS region/account, and latency/throughput SLAs.
- **Gate:** Confirm no IP overlap with existing corporate/AWS CIDRs and assign risk tier (typically Moderate–High for hybrid WAN changes).

### 2. Design & Planning (AIA / LLD)
- **Connectivity:** Define AWS Direct Connect (DX) / Site-to-Site VPN redundancy, Transit Gateway (TGW) attachments, and BGP ASN/MED preferences.
- **Addressing & Security:** Allocate non-overlapping VPC/subnet CIDRs, map Security Groups and NACLs, and document required on-prem perimeter firewall rules.
- **Gate:** Peer-reviewed LLD and Visio topology approved by Cloud, Network, and Security leads.

### 3. Build & Change (CAB)
- **Build:** Provision VPCs, TGW route tables, and BGP peering in non-prod first; validate end-to-end reachability and asymmetric routing prevention.
- **Change:** Submit CRQ with step-by-step cutover runbook, pre-checks (`show ip bgp summary`, TGW route propagation), and explicit backout steps (restore on-prem DNS/GTM weights and withdraw/deprioritize AWS prefixes).
- **Gate:** CAB approval and scheduled maintenance window.

### 4. Cutover & Validation
- **Cutover:** Execute DNS/F5 GTM traffic shift from on-prem to AWS ALB/NLB targets.
- **Validation:** Confirm active sessions, TLS handshake integrity, CloudWatch/Flow Logs, and application smoke tests.
- **Closure:** Decommission legacy on-prem VIPs/rules after soak period, update IPAM/CMDB, and complete operational handover.
