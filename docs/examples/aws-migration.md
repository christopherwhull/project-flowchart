# AWS Migration Example

This example walks through an end-to-end enterprise workload migration from an on-premises data center to AWS across the 4 ITIL phases.

## End-to-End Flowchart

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;overflow-x:auto;">
  <svg viewBox="0 0 860 150" width="100%" style="max-width:860px;display:block;margin:auto;font-family:Roboto,system-ui,sans-serif;">
    <defs>
      <marker id="arrow-aws" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/>
      </marker>
    </defs>
    <rect x="10" y="25" width="185" height="96" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="102" y="50" text-anchor="middle" fill="#4ea1ff" font-size="13" font-weight="700">1. Initiation &amp; Intake</text>
    <text x="102" y="72" text-anchor="middle" fill="#e2e8f0" font-size="11">PM Handoff Questionnaire</text>
    <text x="102" y="90" text-anchor="middle" fill="#94a3b8" font-size="11">Score Complexity &amp; Risk</text>
    <line x1="195" y1="73" x2="225" y2="73" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-aws)"/>

    <rect x="227" y="25" width="185" height="96" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="319" y="50" text-anchor="middle" fill="#4ea1ff" font-size="13" font-weight="700">2. AIA &amp; LLD</text>
    <text x="319" y="72" text-anchor="middle" fill="#e2e8f0" font-size="11">DX / TGW &amp; VPC CIDRs</text>
    <text x="319" y="90" text-anchor="middle" fill="#94a3b8" font-size="11">SGs, NACLs &amp; FW Rules</text>
    <line x1="412" y1="73" x2="442" y2="73" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-aws)"/>

    <rect x="444" y="25" width="185" height="96" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="536" y="50" text-anchor="middle" fill="#38d9a9" font-size="13" font-weight="700">3. Build &amp; CAB</text>
    <text x="536" y="72" text-anchor="middle" fill="#e2e8f0" font-size="11">Provision VPC, TGW &amp; BGP</text>
    <text x="536" y="90" text-anchor="middle" fill="#94a3b8" font-size="11">F5 GTM/LTM &amp; CAB Gate</text>
    <line x1="629" y1="73" x2="659" y2="73" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-aws)"/>

    <rect x="661" y="25" width="185" height="96" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="753" y="50" text-anchor="middle" fill="#38d9a9" font-size="13" font-weight="700">4. Cutover &amp; Ops</text>
    <text x="753" y="72" text-anchor="middle" fill="#e2e8f0" font-size="11">Shift DNS / GTM Weight</text>
    <text x="753" y="90" text-anchor="middle" fill="#94a3b8" font-size="11">Verify BGP &amp; Update CMDB</text>
  </svg>
</div>

## Migration Timeline

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;font-family:Roboto,system-ui,sans-serif;color:#e2e8f0;">
  <div style="font-size:13px;font-weight:700;color:#4ea1ff;margin-bottom:12px;">AWS Migration Phase Timeline (22 Days)</div>
  <div style="display:grid;grid-template-columns:190px 1fr;gap:10px 14px;align-items:center;font-size:12px;">
    <div>Phase 1: Intake &amp; Risk</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:0%;width:14%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">3d</div></div>
    <div>Phase 2: DX / TGW &amp; SGs</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:14%;width:41%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">9d</div></div>
    <div>Phase 3: Build &amp; CAB</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:55%;width:36%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">8d</div></div>
    <div>Phase 4: Cutover &amp; Verify</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:91%;width:9%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">2d</div></div>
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
