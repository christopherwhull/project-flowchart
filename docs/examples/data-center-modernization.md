# Data Center Network Modernization

**Project Name:** Data Center Network Modernization  
**Timeline:** 20 weeks  
**Budget:** $600,000  
**Status:** Planning Phase ✅ On Track

---

## Business Need

### Problem Statement

Current data center network is reaching capacity and running outdated equipment. Need to modernize infrastructure to support cloud integration, improve performance, and meet compliance requirements.

### Project Objectives

- Replace aging core/distribution switches (EOL in 6 months)
- Implement modern load balancing for application tier
- Add comprehensive network security (DPI, threat prevention)
- Enable seamless cloud/on-prem hybrid architecture
- Improve network performance (latency < 1ms, throughput 100Gbps+)

### Success Criteria

| Criteria | Target | How Measured |
|----------|--------|--------------|
| Network Uptime | 99.99% | Monitoring dashboard |
| Latency | < 1ms core-to-core | Netmon testing |
| Cloud Connectivity | Redundant paths active | BGP route validation |
| Security Incidents | 0 from known threats | SIEM alerts |

### Stakeholders

- **VP Infrastructure** — Executive Sponsor
- **Network Architecture Team** — Design Lead
- **Security Team** — Security Approval
- **Cloud Operations** — End User Functional Testing &amp; Validation
- **Application Teams** — Integration Functional Testing &amp; Validation

---

## Technical Specification

### Architecture Overview

**Design Approach:** Modern spine-leaf architecture with redundant core, load balancing tier, and security zone segmentation

### AIA (Application Integration Architecture)

Applications spanning on-premises and AWS cloud need seamless connectivity:

- **Web tier** (on-prem + AWS) — require L7 load balancing
- **Database tier** (on-prem) — require low-latency connectivity
- **Analytics tier** (AWS) — require high bandwidth for data sync
- **Development environments** — require isolated connectivity

**AIA Development Factor:** ⚠️ **100% (Added 4 weeks)**

### Equipment Requirements

| Category | Current | Proposed | Vendor |
|----------|---------|----------|--------|
| Core Switches | Cisco Nexus 7K (EOL) | Arista DCS 7280SE48.6 (Spine) | Arista |
| Distribution | Cisco Nexus 5500 (Aging) | Arista DCS 7050SX (Leaf) | Arista |
| Load Balancing | F5 BIG-IP 11000 (Legacy) | F5 BIG-IP 12800 (vCMP) | F5 |
| Firewall/Security | Palo Alto PA-5220 (Single) | Palo Alto PA-5440 (HA Pair) | Palo Alto Networks |

### Vendor Selection Summary

| Vendor | Score | Rationale |
|--------|-------|-----------|
| Arista (Switching) | 9.2/10 | Cloud-native, modern architecture, excellent support |
| F5 (Load Balancing) | 8.8/10 | Proven, enterprise features, good integration |
| Palo Alto (Security) | 9.5/10 | Advanced threat prevention, cloud integration |

---

## Project Flowchart & ITIL 4 Phases

### Gates, Choices, Requirement & Design Approvals

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;">
  <svg viewBox="0 0 1120 340" width="100%" style="max-width:1120px;display:block;margin:auto;font-family:Roboto,system-ui,sans-serif;">
    <defs>
      <marker id="arr-b-dc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/></marker>
      <marker id="arr-g-dc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/></marker>
      <marker id="arr-y-dc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/></marker>
      <marker id="arr-r-dc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/></marker>
    </defs>
    <!-- Legend -->
    <rect x="12" y="10" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="30" y="20" fill="#94a3b8" font-size="10.5">Stage / Build</text>
    <polygon points="122,10 130,16 122,22 114,16" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="138" y="20" fill="#94a3b8" font-size="10.5">Decision Gate</text>
    <line x1="230" y1="16" x2="252" y2="16" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-dc)"/>
    <text x="258" y="20" fill="#38d9a9" font-size="10.5">Approve</text>
    <line x1="322" y1="16" x2="344" y2="16" stroke="#ffd43b" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-y-dc)"/>
    <text x="350" y="20" fill="#ffd43b" font-size="10.5">Conditional / Rework</text>
    <line x1="472" y1="16" x2="494" y2="16" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arr-r-dc)"/>
    <text x="500" y="20" fill="#ff6b6b" font-size="10.5">Reject / Rollback</text>
    <!-- 1. Requirement Building -->
    <rect x="12" y="95" width="112" height="62" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="68" y="118" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Requirement</text>
    <text x="68" y="133" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Building</text>
    <text x="68" y="148" text-anchor="middle" fill="#94a3b8" font-size="9">EOL &amp; 100G NFRs</text>
    <line x1="124" y1="126" x2="146" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-dc)"/>
    <!-- Gate 0 -->
    <polygon points="188,88 228,126 188,164 148,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="188" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Gate 0</text>
    <text x="188" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">Bus. Case</text>
    <line x1="228" y1="126" x2="262" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-dc)"/>
    <text x="245" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 188 88 L 188 58 L 68 58 L 68 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-dc)"/>
    <text x="128" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Refine $600k ROI</text>
    <line x1="188" y1="164" x2="188" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-dc)"/>
    <rect x="140" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="188" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Defer Project</text>
    <!-- Design Gate 1 (AIA) -->
    <polygon points="304,88 344,126 304,164 264,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="304" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Design G1</text>
    <text x="304" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">AIA Appr.</text>
    <line x1="344" y1="126" x2="378" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-dc)"/>
    <text x="361" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 304 88 L 304 58 L 210 58 L 210 96" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-dc)"/>
    <text x="262" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Fix Hybrid AIA</text>
    <line x1="304" y1="164" x2="304" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-dc)"/>
    <rect x="256" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="304" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Redesign Fabric</text>
    <!-- Design Gate 2 (LLD) -->
    <polygon points="420,88 460,126 420,164 380,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="420" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Design G2</text>
    <text x="420" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">LLD Appr.</text>
    <line x1="460" y1="126" x2="494" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-dc)"/>
    <text x="477" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 420 88 L 420 58 L 326 58 L 326 96" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-dc)"/>
    <text x="378" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Tune BGP/vCMP</text>
    <line x1="420" y1="164" x2="420" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-dc)"/>
    <rect x="372" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="420" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Halt Procurement</text>
    <!-- Build & Testing -->
    <rect x="496" y="95" width="110" height="62" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="551" y="118" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Build &amp; Testing</text>
    <text x="551" y="133" text-anchor="middle" fill="#e2e8f0" font-size="9.5">Arista, F5 &amp; PA</text>
    <text x="551" y="147" text-anchor="middle" fill="#94a3b8" font-size="9">Lab &amp; Pilot</text>
    <line x1="606" y1="126" x2="634" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-dc)"/>
    <!-- Gate 2 (CAB) -->
    <polygon points="676,88 716,126 676,164 636,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="676" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Gate 2</text>
    <text x="676" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">CAB Appr.</text>
    <line x1="716" y1="126" x2="750" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-dc)"/>
    <text x="733" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 676 88 L 676 58 L 551 58 L 551 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-dc)"/>
    <text x="614" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Update Rollback</text>
    <line x1="676" y1="164" x2="676" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-dc)"/>
    <rect x="628" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="676" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Cancel Cutover</text>
    <!-- Project Owner Testing Signoff -->
    <polygon points="792,88 832,126 792,164 752,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="792" y="118" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700" font-size="9">PO Signoff</text>
    <text x="792" y="131" text-anchor="middle" fill="#e2e8f0" font-size="8.5" font-size="8.5">Testing</text>
    <line x1="832" y1="126" x2="876" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-dc)"/>
    <text x="854" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 792 88 L 792 58 L 580 58 L 580 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-dc)"/>
    <text x="735" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Fix UAT / Latency</text>
    <line x1="792" y1="164" x2="792" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-dc)"/>
    <rect x="744" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="792" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Revert to N7K</text>
    <!-- Acceptance -->
    <rect x="878" y="95" width="122" height="62" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
    <text x="939" y="118" text-anchor="middle" fill="#38d9a9" font-size="11" font-weight="700">Acceptance</text>
    <text x="939" y="133" text-anchor="middle" fill="#e2e8f0" font-size="9.5">Ops Handover &amp;</text>
    <text x="939" y="147" text-anchor="middle" fill="#94a3b8" font-size="9">Project Closure</text>
  </svg>
</div>

### Phase 1: Govern & Design (Weeks 1-6)
- Business case validation
- Architecture assessment
- AIA development kickoff
- Design document creation
- Security requirements gathering

**Decision Gate:** Design & Security Approval

### Phase 2: Authorize Change (Weeks 7-8)
- RFC (Request for Change) submission
- Risk assessment & mitigation planning
- Change Advisory Board approval
- Implementation scheduling
- Resource allocation

**Decision Gate:** Change Approved & Scheduled

### Phase 3: Implement & Validate (Weeks 9-16)
- **Week 9:** Equipment received, lab setup
- **Weeks 10-11:** Pilot deployment in test environment
- **Weeks 12-14:** Production build (parallel with pilot)
- **Week 15:** Integration testing
- **Week 16:** Acceptance testing & UAT

**Key Activities:**
- Readiness gate validation
- Performance baseline establishment
- Security hardening verification
- Documentation completion

### Phase 4: Transition & Improve (Weeks 17-20)
- Operations team handover
- Monitoring & alerting setup
- Production support enablement
- Lessons learned review
- Project closure

---

## Visual Flowcharts & Charts

### 1. End-to-End Governance Flowchart

<div style="background:#0b1020;padding:16px;border-radius:12px;border:1px solid #1e293b;margin:16px 0;">
<svg viewBox="0 0 960 260" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;">
  <defs>
    <marker id="arr-blue" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,1 L7,4 L0,7 Z" fill="#4ea1ff"/>
    </marker>
    <marker id="arr-teal" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,1 L7,4 L0,7 Z" fill="#38d9a9"/>
    </marker>
  </defs>
  <rect width="960" height="260" rx="10" fill="#0b1020"/>
  <text x="24" y="30" fill="#e2e8f0" font-size="15" font-weight="700">End-to-End Governance &amp; Stage-Gate Flow</text>
  <text x="24" y="48" fill="#94a3b8" font-size="11">ITIL 4 + Architecture &amp; Change Control Gates (Weeks 1–20)</text>
  <!-- Row 1: 4 nodes -->
  <!-- 1: Requirement Building -->
  <rect x="24" y="72" width="190" height="62" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
  <text x="119" y="97" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">1. Requirement Building</text>
  <text x="119" y="114" text-anchor="middle" fill="#cbd5e1" font-size="10">Business Case &amp; Scope</text>
  <text x="119" y="127" text-anchor="middle" fill="#94a3b8" font-size="9">Weeks 1–2</text>
  <line x1="214" y1="103" x2="248" y2="103" stroke="#4ea1ff" stroke-width="1.8" marker-end="url(#arr-blue)"/>
  <!-- 2: Gate 0 -->
  <rect x="252" y="72" width="190" height="62" rx="8" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
  <text x="347" y="97" text-anchor="middle" fill="#ffd43b" font-size="11" font-weight="700">Gate 0: Charter</text>
  <text x="347" y="114" text-anchor="middle" fill="#cbd5e1" font-size="10">Sponsor &amp; Budget Sign-off</text>
  <text x="347" y="127" text-anchor="middle" fill="#94a3b8" font-size="9">Week 2</text>
  <line x1="442" y1="103" x2="476" y2="103" stroke="#4ea1ff" stroke-width="1.8" marker-end="url(#arr-blue)"/>
  <!-- 3: Design Gate 1: AIA -->
  <rect x="480" y="72" width="190" height="62" rx="8" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
  <text x="575" y="97" text-anchor="middle" fill="#ffd43b" font-size="11" font-weight="700">Design Gate 1: AIA</text>
  <text x="575" y="114" text-anchor="middle" fill="#cbd5e1" font-size="10">App Integration &amp; AWS</text>
  <text x="575" y="127" text-anchor="middle" fill="#94a3b8" font-size="9">Weeks 3–5</text>
  <line x1="670" y1="103" x2="704" y2="103" stroke="#4ea1ff" stroke-width="1.8" marker-end="url(#arr-blue)"/>
  <!-- 4: Design Gate 2: LLD -->
  <rect x="708" y="72" width="224" height="62" rx="8" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
  <text x="820" y="97" text-anchor="middle" fill="#ffd43b" font-size="11" font-weight="700">Design Gate 2: LLD</text>
  <text x="820" y="114" text-anchor="middle" fill="#cbd5e1" font-size="10">Low-Level Design &amp; Security</text>
  <text x="820" y="127" text-anchor="middle" fill="#94a3b8" font-size="9">Week 6</text>
  <!-- Connector Row 1 -> Row 2 -->
  <path d="M820,134 L820,154 L119,154 L119,170" fill="none" stroke="#4ea1ff" stroke-width="1.8" marker-end="url(#arr-blue)"/>
  <!-- Row 2: 4 nodes -->
  <!-- 5: Build/Rack & Stack -->
  <rect x="24" y="174" width="190" height="62" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
  <text x="119" y="199" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Build / Rack &amp; Stack</text>
  <text x="119" y="216" text-anchor="middle" fill="#cbd5e1" font-size="10">Pilot &amp; Prod Hardware</text>
  <text x="119" y="229" text-anchor="middle" fill="#94a3b8" font-size="9">Weeks 9–14</text>
  <line x1="214" y1="205" x2="248" y2="205" stroke="#4ea1ff" stroke-width="1.8" marker-end="url(#arr-blue)"/>
  <!-- 6: Gate 2: CAB -->
  <rect x="252" y="174" width="190" height="62" rx="8" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
  <text x="347" y="199" text-anchor="middle" fill="#ffd43b" font-size="11" font-weight="700">Gate 2: CAB</text>
  <text x="347" y="216" text-anchor="middle" fill="#cbd5e1" font-size="10">RFC &amp; Change Authorization</text>
  <text x="347" y="229" text-anchor="middle" fill="#94a3b8" font-size="9">Weeks 7–8</text>
  <line x1="442" y1="205" x2="476" y2="205" stroke="#4ea1ff" stroke-width="1.8" marker-end="url(#arr-blue)"/>
  <!-- 7: Readiness Gate -->
  <rect x="480" y="174" width="190" height="62" rx="8" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
  <text x="575" y="199" text-anchor="middle" fill="#ffd43b" font-size="11" font-weight="700">Readiness Gate</text>
  <text x="575" y="216" text-anchor="middle" fill="#cbd5e1" font-size="10">UAT, Failover &amp; Runbooks</text>
  <text x="575" y="229" text-anchor="middle" fill="#94a3b8" font-size="9">Weeks 15–16</text>
  <line x1="670" y1="205" x2="704" y2="205" stroke="#38d9a9" stroke-width="1.8" marker-end="url(#arr-teal)"/>
  <!-- 8: Cutover & Acceptance -->
  <rect x="708" y="174" width="224" height="62" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
  <text x="820" y="199" text-anchor="middle" fill="#38d9a9" font-size="11" font-weight="700">Cutover &amp; Acceptance</text>
  <text x="820" y="216" text-anchor="middle" fill="#cbd5e1" font-size="10">Traffic Shift &amp; Ops Handover</text>
  <text x="820" y="229" text-anchor="middle" fill="#94a3b8" font-size="9">Weeks 17–20</text>
</svg>
</div>

### 2. 12-Week Implementation Timeline / Gantt

<div style="background:#0b1020;padding:16px;border-radius:12px;border:1px solid #1e293b;margin:16px 0;">
<svg viewBox="0 0 960 270" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;">
  <rect width="960" height="270" rx="10" fill="#0b1020"/>
  <text x="24" y="30" fill="#e2e8f0" font-size="15" font-weight="700">12-Week Implementation Timeline (Parallel Execution Tracks)</text>
  <text x="24" y="48" fill="#94a3b8" font-size="11">Execution window from hardware order through production cutover</text>
  <!-- Week headers W1..W12 -->
  <!-- Chart area x=260..932 (672px / 12 = 56px per week) -->
  <g fill="#94a3b8" font-size="11" font-weight="600" text-anchor="middle">
    <text x="288" y="72">W1</text><text x="344" y="72">W2</text><text x="400" y="72">W3</text>
    <text x="456" y="72">W4</text><text x="512" y="72">W5</text><text x="568" y="72">W6</text>
    <text x="624" y="72">W7</text><text x="680" y="72">W8</text><text x="736" y="72">W9</text>
    <text x="792" y="72">W10</text><text x="848" y="72">W11</text><text x="904" y="72">W12</text>
  </g>
  <!-- Vertical gridlines -->
  <g stroke="#1e293b" stroke-width="1">
    <line x1="260" y1="80" x2="260" y2="246"/><line x1="316" y1="80" x2="316" y2="246"/>
    <line x1="372" y1="80" x2="372" y2="246"/><line x1="428" y1="80" x2="428" y2="246"/>
    <line x1="484" y1="80" x2="484" y2="246"/><line x1="540" y1="80" x2="540" y2="246"/>
    <line x1="596" y1="80" x2="596" y2="246"/><line x1="652" y1="80" x2="652" y2="246"/>
    <line x1="708" y1="80" x2="708" y2="246"/><line x1="764" y1="80" x2="764" y2="246"/>
    <line x1="820" y1="80" x2="820" y2="246"/><line x1="876" y1="80" x2="876" y2="246"/>
    <line x1="932" y1="80" x2="932" y2="246"/>
  </g>
  <!-- Track 1: Procurement / Lead Times (W1-W4) -->
  <rect x="20" y="88" width="228" height="26" rx="6" fill="#131a2e"/>
  <text x="32" y="105" fill="#e2e8f0" font-size="11" font-weight="600">Procurement / Lead Times</text>
  <rect x="262" y="90" width="220" height="22" rx="5" fill="#ffd43b" fill-opacity="0.88"/>
  <text x="372" y="105" text-anchor="middle" fill="#0b1020" font-size="10" font-weight="700">W1–W4: Arista, F5, PA-5440</text>
  <!-- Track 2: Rack & Stack / Cabling (W3-W6) -->
  <rect x="20" y="122" width="228" height="26" rx="6" fill="#131a2e"/>
  <text x="32" y="139" fill="#e2e8f0" font-size="11" font-weight="600">Rack &amp; Stack / Cabling</text>
  <rect x="374" y="124" width="220" height="22" rx="5" fill="#4ea1ff" fill-opacity="0.88"/>
  <text x="484" y="139" text-anchor="middle" fill="#0b1020" font-size="10" font-weight="700">W3–W6: Power, Fiber, Labeling</text>
  <!-- Track 3: Core/Leaf-Spine & F5 Config (W5-W9) -->
  <rect x="20" y="156" width="228" height="26" rx="6" fill="#131a2e"/>
  <text x="32" y="173" fill="#e2e8f0" font-size="11" font-weight="600">Core/Leaf-Spine &amp; F5 Config</text>
  <rect x="486" y="158" width="276" height="22" rx="5" fill="#4ea1ff" fill-opacity="0.95"/>
  <text x="624" y="173" text-anchor="middle" fill="#0b1020" font-size="10" font-weight="700">W5–W9: EOS, BGP, vCMP, PA-HA</text>
  <!-- Track 4: Testing / Failover (W8-W11) -->
  <rect x="20" y="190" width="228" height="26" rx="6" fill="#131a2e"/>
  <text x="32" y="207" fill="#e2e8f0" font-size="11" font-weight="600">Testing / Failover</text>
  <rect x="654" y="192" width="220" height="22" rx="5" fill="#38d9a9" fill-opacity="0.85"/>
  <text x="764" y="207" text-anchor="middle" fill="#0b1020" font-size="10" font-weight="700">W8–W11: HA, &lt;1ms, AWS BGP</text>
  <!-- Track 5: Cutover (W11-W12) -->
  <rect x="20" y="224" width="228" height="26" rx="6" fill="#131a2e"/>
  <text x="32" y="241" fill="#e2e8f0" font-size="11" font-weight="600">Cutover</text>
  <rect x="822" y="226" width="108" height="22" rx="5" fill="#38d9a9"/>
  <text x="876" y="241" text-anchor="middle" fill="#0b1020" font-size="10" font-weight="700">W11–W12: Go-Live</text>
</svg>
</div>

### 3. Cutover & Rollback Decision Flowchart

<div style="background:#0b1020;padding:16px;border-radius:12px;border:1px solid #1e293b;margin:16px 0;">
<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;">
  <defs>
    <marker id="arr-c1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,1 L7,4 L0,7 Z" fill="#4ea1ff"/>
    </marker>
    <marker id="arr-c2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,1 L7,4 L0,7 Z" fill="#38d9a9"/>
    </marker>
    <marker id="arr-c3" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <path d="M0,1 L7,4 L0,7 Z" fill="#ffd43b"/>
    </marker>
  </defs>
  <rect width="960" height="230" rx="10" fill="#0b1020"/>
  <text x="24" y="30" fill="#e2e8f0" font-size="15" font-weight="700">Cutover &amp; Rollback Decision Flow</text>
  <text x="24" y="48" fill="#94a3b8" font-size="11">Zero-downtime migration sequence with deterministic Go/No-Go rollback</text>
  <!-- 1. Pre-checks -->
  <rect x="24" y="76" width="150" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
  <text x="99" y="101" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">Pre-checks</text>
  <text x="99" y="118" text-anchor="middle" fill="#cbd5e1" font-size="10">Backups, Optics, BGP</text>
  <line x1="174" y1="106" x2="206" y2="106" stroke="#4ea1ff" stroke-width="1.8" marker-end="url(#arr-c1)"/>
  <!-- 2. Parallel Build -->
  <rect x="210" y="76" width="150" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
  <text x="285" y="101" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">Parallel Build</text>
  <text x="285" y="118" text-anchor="middle" fill="#cbd5e1" font-size="10">Spine/Leaf + F5 + PA</text>
  <line x1="360" y1="106" x2="392" y2="106" stroke="#4ea1ff" stroke-width="1.8" marker-end="url(#arr-c1)"/>
  <!-- 3. Traffic Shift -->
  <rect x="396" y="76" width="150" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
  <text x="471" y="101" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">Traffic Shift</text>
  <text x="471" y="118" text-anchor="middle" fill="#cbd5e1" font-size="10">Weighted BGP / VIPs</text>
  <line x1="546" y1="106" x2="578" y2="106" stroke="#4ea1ff" stroke-width="1.8" marker-end="url(#arr-c1)"/>
  <!-- 4. Functional Testing &amp; Validation -->
  <rect x="582" y="76" width="150" height="60" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
  <text x="657" y="101" text-anchor="middle" fill="#38d9a9" font-size="12" font-weight="700">Functional Testing &amp; Validation</text>
  <text x="657" y="118" text-anchor="middle" fill="#cbd5e1" font-size="10">&lt;1ms Latency &amp; UAT</text>
  <line x1="732" y1="106" x2="764" y2="106" stroke="#38d9a9" stroke-width="1.8" marker-end="url(#arr-c2)"/>
  <!-- 5. Go / No-Go -->
  <rect x="768" y="76" width="168" height="60" rx="8" fill="#131a2e" stroke="#ffd43b" stroke-width="2"/>
  <text x="852" y="101" text-anchor="middle" fill="#ffd43b" font-size="12" font-weight="700">Go / No-Go Gate</text>
  <text x="852" y="118" text-anchor="middle" fill="#cbd5e1" font-size="10">All KPIs Green?</text>
  <!-- GO branch -->
  <line x1="852" y1="136" x2="852" y2="164" stroke="#38d9a9" stroke-width="1.8" marker-end="url(#arr-c2)"/>
  <rect x="768" y="168" width="168" height="42" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
  <text x="852" y="193" text-anchor="middle" fill="#38d9a9" font-size="11" font-weight="700">GO: Decommission Legacy</text>
  <!-- NO-GO Rollback branch -->
  <path d="M768,190 L520,190 L520,190" fill="none" stroke="#ffd43b" stroke-width="1.8"/>
  <rect x="360" y="168" width="240" height="42" rx="8" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
  <text x="480" y="193" text-anchor="middle" fill="#ffd43b" font-size="11" font-weight="700">NO-GO: Rollback BGP/VIPs (&lt;15m)</text>
  <path d="M852,136 L852,152 L480,152 L480,164" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arr-c3)"/>
</svg>
</div>

### 4. Resource & Budget S-Curve / FTE Allocation

<div style="background:#0b1020;padding:16px;border-radius:12px;border:1px solid #1e293b;margin:16px 0;">
<svg viewBox="0 0 960 290" xmlns="http://www.w3.org/2000/svg" width="100%" style="width:100%;height:auto;display:block;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;">
  <rect width="960" height="290" rx="10" fill="#0b1020"/>
  <text x="24" y="30" fill="#e2e8f0" font-size="15" font-weight="700">Resource &amp; Budget S-Curve: Equipment Spend vs. Labor</text>
  <text x="24" y="48" fill="#94a3b8" font-size="11">Equipment CapEx ($320K, sharp PO → Delivery → Invoice step-up W4–W7) vs. Labor Spend ($160K–$220K, ~1 wk per $50K labor)</text>
  <!-- Legend -->
  <line x1="600" y1="28" x2="622" y2="28" stroke="#4ea1ff" stroke-width="3"/>
  <circle cx="611" cy="28" r="3.5" fill="#4ea1ff"/>
  <text x="628" y="32" fill="#cbd5e1" font-size="11">Equipment Spend (CapEx)</text>
  <line x1="775" y1="28" x2="797" y2="28" stroke="#38d9a9" stroke-width="3"/>
  <circle cx="786" cy="28" r="3.5" fill="#38d9a9"/>
  <text x="803" y="32" fill="#cbd5e1" font-size="11">Labor Spend (33%–50%)</text>
  <!-- Horizontal Gridlines -->
  <g stroke="#1e293b" stroke-width="1">
    <line x1="80" y1="184" x2="880" y2="184"/>
    <line x1="80" y1="148" x2="880" y2="148"/>
    <line x1="80" y1="112" x2="880" y2="112"/>
    <line x1="80" y1="76" x2="880" y2="76"/>
  </g>
  <!-- Axes -->
  <line x1="80" y1="220" x2="880" y2="220" stroke="#334155" stroke-width="1.5"/>
  <line x1="80" y1="72" x2="80" y2="220" stroke="#334155" stroke-width="1.5"/>
  <line x1="880" y1="72" x2="880" y2="220" stroke="#334155" stroke-width="1.5"/>
  <!-- Y-axis Left: Cumulative Spend -->
  <g fill="#94a3b8" font-size="10" text-anchor="end">
    <text x="72" y="223">$0</text>
    <text x="72" y="187">$80K</text>
    <text x="72" y="151">$160K</text>
    <text x="72" y="115">$240K</text>
    <text x="72" y="79">$320K</text>
  </g>
  <!-- Y-axis Right: % CapEx -->
  <g fill="#94a3b8" font-size="10" text-anchor="start">
    <text x="888" y="223">0%</text>
    <text x="888" y="187">25%</text>
    <text x="888" y="151">50%</text>
    <text x="888" y="115">75%</text>
    <text x="888" y="79">100% CapEx</text>
  </g>
  <!-- PO → Delivery → Invoice Window Highlight (W4-W7) -->
  <rect x="200" y="76" width="120" height="144" fill="#4ea1ff" fill-opacity="0.07"/>
  <text x="260" y="90" text-anchor="middle" fill="#4ea1ff" font-size="9.5" font-weight="600">PO → Delivery → Invoice (W4–W7)</text>
  <!-- Equipment Spend Curve (#4ea1ff): low W1-W3, sharp step-up W4-W7, plateau 100% CapEx ($320K) -->
  <path d="M 80,220 L 160,214 C 195,212 205,208 220,192 C 245,160 275,92 320,78 L 880,76" fill="none" stroke="#4ea1ff" stroke-width="3"/>
  <circle cx="160" cy="214" r="4" fill="#4ea1ff"/>
  <circle cx="240" cy="166" r="4" fill="#4ea1ff"/>
  <circle cx="320" cy="78" r="4.5" fill="#4ea1ff"/>
  <text x="328" y="70" fill="#4ea1ff" font-size="10" font-weight="700">$320K (100% CapEx Plateau)</text>
  <circle cx="880" cy="76" r="4" fill="#4ea1ff"/>
  <!-- Labor Spend Curve (#38d9a9): 33%-50% of hardware spend, steady ramp through AIA/LLD, Rack & Stack, Testing, Cutover -->
  <path d="M 80,220 C 160,210 240,196 320,180 C 440,158 560,138 680,126 C 780,118 830,114 880,112" fill="none" stroke="#38d9a9" stroke-width="3"/>
  <circle cx="200" cy="204" r="4" fill="#38d9a9"/>
  <text x="200" y="195" text-anchor="middle" fill="#38d9a9" font-size="9.5" font-weight="600">$35K</text>
  <circle cx="360" cy="172" r="4" fill="#38d9a9"/>
  <text x="360" y="163" text-anchor="middle" fill="#38d9a9" font-size="9.5" font-weight="600">$85K</text>
  <circle cx="560" cy="138" r="4" fill="#38d9a9"/>
  <text x="560" y="129" text-anchor="middle" fill="#38d9a9" font-size="9.5" font-weight="600">$145K</text>
  <circle cx="720" cy="123" r="4" fill="#38d9a9"/>
  <text x="720" y="114" text-anchor="middle" fill="#38d9a9" font-size="9.5" font-weight="600">$195K</text>
  <circle cx="880" cy="112" r="4.5" fill="#38d9a9"/>
  <text x="845" y="103" text-anchor="end" fill="#38d9a9" font-size="10" font-weight="700">$220K Labor (50% CapEx)</text>
  <!-- X-Axis Week & Phase Labels -->
  <g fill="#cbd5e1" font-size="10.5" font-weight="600" text-anchor="middle">
    <text x="80" y="238">W1</text>
    <text x="200" y="238">W4</text>
    <text x="320" y="238">W7</text>
    <text x="480" y="238">W11</text>
    <text x="640" y="238">W15</text>
    <text x="760" y="238">W18</text>
    <text x="880" y="238">W20</text>
  </g>
  <g fill="#94a3b8" font-size="10" text-anchor="middle">
    <text x="130" y="258">Initiation / AIA &amp; LLD</text>
    <text x="275" y="258">PO → Delivery → Invoice</text>
    <text x="440" y="258">Rack &amp; Stack</text>
    <text x="640" y="258">Functional Testing</text>
    <text x="820" y="258">Cutover / Handover</text>
  </g>
</svg>
</div>

---

## Milestone Tracking

| Phase | Milestone | Week | Owner | Status |
|-------|-----------|------|-------|--------|
| Govern & Design | Design Document Complete | 4 | Network Architect | Planning |
| Govern & Design | AIA Document Complete | 5 | Solutions Architect | Planning |
| Govern & Design | Design & Security Approved | 6 | Architect + Security Lead | Planning |
| Authorize Change | RFC Submitted | 7 | Change Manager | Planning |
| Authorize Change | Change Approved & Scheduled | 8 | Change Advisory Board | Planning |
| Implement & Validate | Equipment Received | 9 | Procurement | Planning |
| Implement & Validate | Pilot Build Complete | 11 | Senior Network Engineer | Planning |
| Implement & Validate | Pilot Testing Complete | 12 | QA Engineer | Planning |
| Implement & Validate | Production Build Complete | 15 | Senior Network Engineer | Planning |
| Implement & Validate | Acceptance Tests Passed | 16 | QA + Cloud Operations | Planning |
| Transition & Improve | Operations Handover Complete | 18 | Ops Manager | Planning |
| Transition & Improve | Project Closed | 20 | Project Manager | Planning |

---

## Risk Assessment

| Risk ID | Description | Phase | Severity | Mitigation |
|---------|-------------|-------|----------|-----------|
| R001 | Equipment delivery delays | Implement | 🔴 HIGH | Order early (Week 1), establish backup vendor |
| R002 | AIA complexity delays design | Design | 🔴 HIGH | Start AIA assessment Week 1, engage vendors early |
| R003 | Cloud connectivity issues | Implement | 🔴 HIGH | Pilot AWS connectivity Week 10, have AWS TAM engaged |
| R004 | Performance doesn't meet baselines | Validate | 🟠 MEDIUM | Establish baselines in pilot, optimize before prod |
| R005 | Operations team not trained | Transition | 🟠 MEDIUM | Start ops training Week 14, vendor-led hands-on |

---

## Team Composition & Skills

### Required Team

| Role | Level | FTE | Responsibility |
|------|-------|-----|-----------------|
| Network Architect | Advanced (4-5) | 1.0 | Design, vendor selection, architecture decisions |
| Solutions Architect | Advanced (4) | 0.5 | AIA design, cloud integration, app connectivity |
| Senior Network Engineer | Advanced (3-4) | 1.0 | Implementation lead, pilot & production build |
| Network Engineer | Intermediate (2-3) | 1.5 | Implementation support, testing |
| QA/Test Engineer | Intermediate (3) | 1.0 | Test planning, acceptance testing, validation |
| Project Manager | Intermediate (3) | 1.0 | Timeline, resources, stakeholder communications |

**Total FTE:** 6.5 people for 20 weeks

### Critical Skills Required

- **Arista EOS Configuration & Troubleshooting**
- **F5 BIG-IP Load Balancing & HA Setup**
- **Palo Alto Networks Firewall Configuration**
- **BGP & OSPF Routing Protocols**
- **AWS Networking & Connectivity**
- **Application Architecture Design (AIA)**
- **ITIL 4 Change Management**

### Training Plan (Weeks 1-8)

- **Week 2:** Arista vendor training (2 days)
- **Week 2:** F5 advanced configuration (2 days)
- **Week 3:** Palo Alto security features (1 day)
- **Week 3:** AWS networking hands-on (2 days)
- **Week 14:** Operations team training (2 days)

---

## Cost & Timeline Analysis

### Timeline Calculation

| Factor | Weeks |
|--------|-------|
| Base Infrastructure Project | 16 |
| AIA Development Factor | +4 (100%) |
| **Total Project Duration** | **20 weeks** |

### Cost Breakdown

| Category | Cost | % |
|----------|------|---|
| Equipment (Switching, LB, Firewall) | $320,000 | 53% |
| Personnel (20 weeks × team) | $220,000 | 37% |
| Consulting & Professional Services | $40,000 | 7% |
| Training & Certification | $20,000 | 3% |
| **TOTAL BUDGET** | **$600,000** | **100%** |

### Cost Drivers

- **AIA Development:** +$100,000 (100% factor due to multi-platform complexity)
- **Vendor Equipment:** $320,000 (Arista, F5, Palo Alto hardware & licenses)
- **Team Labor:** $220,000 (1.33 FTE × $165K average × 20 weeks)
- **Professional Services:** $40,000 (vendor implementation assistance, AWS TAM)

---

## Implementation Schedule

### Weeks 1-2: Kickoff & Planning
- Project initiation meeting
- Team onboarding
- Vendor RFI issued
- Lab environment provisioning

### Weeks 3-5: Design & AIA Development
- Architecture design documentation
- AIA document creation (application integration patterns)
- Vendor evaluation complete
- Security review begins
- Training delivery starts

### Weeks 6-8: Design Approval & Change Authorization
- Design approval gate
- Security approval gate
- RFC creation & submission
- Change Advisory Board meeting
- Implementation scheduling

### Weeks 9-11: Pilot Deployment
- Equipment receipt & staging
- Pilot lab build
- Configuration testing
- Performance baseline establishment
- Pilot acceptance testing

### Weeks 12-16: Production Build & Functional Testing &amp; Validation
- Production build execution (parallel with pilot support)
- Integration testing (on-prem ↔ AWS)
- Acceptance testing completion
- Security validation
- Performance verification

### Weeks 17-20: Transition & Closure
- Operations team handover
- Monitoring & alerting setup
- Support documentation completion
- Lessons learned review
- Project closure & sign-off

---

## Success Factors

✅ **Early AIA Assessment** — Start application integration architecture review in Week 1  
✅ **Vendor Engagement** — Establish vendor TAM relationships and support contracts  
✅ **Pilot Functional Testing &amp; Validation** — Use pilot to verify design and catch issues before production  
✅ **Team Preparation** — Complete training before production build phase  
✅ **Communication** — Weekly stakeholder updates and risk reviews  
✅ **Documentation** — Maintain runbooks and architecture diagrams throughout  

---

## Next Steps

### Immediate (Week 1)
- [ ] Kickoff meeting scheduled
- [ ] Team assigned and notifications sent
- [ ] Vendor RFI issued
- [ ] Lab environment requirements defined

### Short-term (Weeks 2-3)
- [ ] Architecture assessment complete
- [ ] AIA development framework established
- [ ] Vendor training scheduled
- [ ] Design document outline created

### Medium-term (Weeks 4-6)
- [ ] Design document completed
- [ ] AIA document completed
- [ ] Security review complete
- [ ] Design approval gate passed

### Pre-implementation (Weeks 7-9)
- [ ] Change authorized and scheduled
- [ ] Equipment procurement finalized
- [ ] Lab setup and testing environment ready
- [ ] Team training complete

---

## Related Documentation

- [ITIL 4 Framework Reference](../reference/itil-framework.md)
- [Project Types (AIA, LLD, DMZ, VPN, Branch)](../networking/project-types-advanced.md)
- [Network Skills Framework](../networking/skills-framework.md)
- [Vendor Selection Guide](../networking/vendor-selection.md)
- [Creating a Project Plan Guide](../guide/creating-project-plan.md)

---

**Last Updated:** December 2026  
**Status:** Example Plan for Reference  
**Classification:** Internal Use Only
