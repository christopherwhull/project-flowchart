# SVG Cutsheet (All Charts)

A consolidated visual reference of all 28 responsive `<svg>` charts extracted from the [Examples](rfp-to-handoff.md) pages, organized by chart type.

## 1. Gated Governance Flowcharts

### RFP/RFQ to Handoff — Gated Governance Flowchart

Source: [rfp-to-handoff.md](rfp-to-handoff.md)

<svg viewBox="0 0 1180 640" xmlns="http://www.w3.org/2000/svg" width="100%" style="width:100%;height:auto;display:block;">
    <defs>
      <marker id="arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/>
      </marker>
      <marker id="arrow-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/>
      </marker>
      <marker id="arrow-yellow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/>
      </marker>
      <marker id="arrow-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/>
      </marker>
    </defs>

    <!-- Background -->
    <rect x="0" y="0" width="1180" height="640" rx="10" fill="#0b1020"/>

    <!-- Title -->
    <text x="24" y="34" fill="#e6edf7" font-size="18" font-weight="700">RFP/RFQ to Handoff — Gated Governance Flowchart</text>
    <text x="24" y="54" fill="#8b9bb8" font-size="12">Approve (green) advances stage · Rework (yellow) loops back · Reject (red) halts or returns to scope</text>

    <!-- Legend -->
    <g transform="translate(760,22)">
      <rect x="0" y="0" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
      <text x="18" y="10" fill="#b8c4db" font-size="11">Stage</text>
      <polygon points="78,0 86,6 78,12 70,6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
      <text x="92" y="10" fill="#b8c4db" font-size="11">Decision Gate</text>
      <line x1="180" y1="6" x2="202" y2="6" stroke="#38d9a9" stroke-width="2"/>
      <text x="208" y="10" fill="#38d9a9" font-size="11">Approve</text>
      <line x1="264" y1="6" x2="286" y2="6" stroke="#ffd43b" stroke-width="2"/>
      <text x="292" y="10" fill="#ffd43b" font-size="11">Rework</text>
      <line x1="344" y1="6" x2="366" y2="6" stroke="#ff6b6b" stroke-width="2"/>
      <text x="372" y="10" fill="#ff6b6b" font-size="11">Reject</text>
    </g>

    <!-- ROW 1: RFP/RFQ -> Requirements -> Gate 0 -> AIA (Design Gate 1) -> LLD (Design Gate 2) -->
    <!-- 1. RFP/RFQ -->
    <rect x="30" y="105" width="150" height="64" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="2"/>
    <text x="105" y="133" text-anchor="middle" fill="#e6edf7" font-size="13" font-weight="700">RFP / RFQ</text>
    <text x="105" y="152" text-anchor="middle" fill="#8b9bb8" font-size="11">Vendor &amp; Scope Intake</text>

    <!-- Arrow RFP -> Requirements -->
    <line x1="180" y1="137" x2="225" y2="137" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-blue)"/>

    <!-- 2. Requirements -->
    <rect x="228" y="105" width="165" height="64" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="2"/>
    <text x="310" y="133" text-anchor="middle" fill="#e6edf7" font-size="13" font-weight="700">Requirements</text>
    <text x="310" y="152" text-anchor="middle" fill="#8b9bb8" font-size="11">Business &amp; Tech Specs</text>

    <!-- Arrow Requirements -> Gate 0 -->
    <line x1="393" y1="137" x2="438" y2="137" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-blue)"/>

    <!-- 3. Gate 0 Diamond -->
    <polygon points="505,92 570,137 505,182 440,137" fill="#131a2e" stroke="#ffd43b" stroke-width="2"/>
    <text x="505" y="134" text-anchor="middle" fill="#ffd43b" font-size="12" font-weight="700">Gate 0</text>
    <text x="505" y="150" text-anchor="middle" fill="#b8c4db" font-size="10">Intake &amp; Funding</text>

    <!-- Gate 0 Approve -> AIA -->
    <line x1="570" y1="137" x2="625" y2="137" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrow-green)"/>
    <text x="597" y="128" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">Approve</text>

    <!-- Gate 0 Rework -> Requirements -->
    <path d="M 505 92 L 505 72 L 310 72 L 310 102" fill="none" stroke="#ffd43b" stroke-width="1.8" stroke-dasharray="5,4" marker-end="url(#arrow-yellow)"/>
    <text x="408" y="66" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Rework</text>

    <!-- Gate 0 Reject -->
    <line x1="505" y1="182" x2="505" y2="224" stroke="#ff6b6b" stroke-width="1.8" marker-end="url(#arrow-red)"/>
    <rect x="455" y="226" width="100" height="30" rx="6" fill="#2a1218" stroke="#ff6b6b" stroke-width="1.5"/>
    <text x="505" y="245" text-anchor="middle" fill="#ff6b6b" font-size="11" font-weight="700">Reject / Close</text>

    <!-- 4. AIA (Design Gate 1) -->
    <rect x="628" y="105" width="185" height="64" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="2"/>
    <text x="720" y="131" text-anchor="middle" fill="#e6edf7" font-size="13" font-weight="700">AIA (Design Gate 1)</text>
    <text x="720" y="150" text-anchor="middle" fill="#8b9bb8" font-size="11">Architecture Impact</text>

    <!-- AIA Gate 1 Diamond -->
    <line x1="813" y1="137" x2="848" y2="137" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-blue)"/>
    <polygon points="905,97 960,137 905,177 850,137" fill="#131a2e" stroke="#ffd43b" stroke-width="2"/>
    <text x="905" y="134" text-anchor="middle" fill="#ffd43b" font-size="11" font-weight="700">Gate 1</text>
    <text x="905" y="149" text-anchor="middle" fill="#b8c4db" font-size="10">AIA Signoff</text>

    <!-- Gate 1 Rework -> AIA -->
    <path d="M 905 97 L 905 74 L 720 74 L 720 102" fill="none" stroke="#ffd43b" stroke-width="1.8" stroke-dasharray="5,4" marker-end="url(#arrow-yellow)"/>
    <text x="812" y="68" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Rework</text>

    <!-- Gate 1 Reject -->
    <line x1="905" y1="177" x2="905" y2="224" stroke="#ff6b6b" stroke-width="1.8" marker-end="url(#arrow-red)"/>
    <rect x="855" y="226" width="100" height="30" rx="6" fill="#2a1218" stroke="#ff6b6b" stroke-width="1.5"/>
    <text x="905" y="245" text-anchor="middle" fill="#ff6b6b" font-size="11" font-weight="700">Reject</text>

    <!-- Gate 1 Approve -> LLD (Design Gate 2) -->
    <path d="M 960 137 L 1110 137 L 1110 295 L 1065 295" fill="none" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrow-green)"/>
    <text x="1035" y="128" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">Approve</text>

    <!-- ROW 2 (Right to Left): LLD (Design Gate 2) -> Detailed Documentation & Build -> Testing & PO Signoff -->
    <!-- 5. LLD (Design Gate 2) -->
    <rect x="875" y="263" width="185" height="64" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="2"/>
    <text x="967" y="289" text-anchor="middle" fill="#e6edf7" font-size="13" font-weight="700">LLD (Design Gate 2)</text>
    <text x="967" y="308" text-anchor="middle" fill="#8b9bb8" font-size="11">Low-Level Design</text>

    <!-- LLD -> Detailed Documentation & Build -->
    <line x1="875" y1="295" x2="815" y2="295" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrow-green)"/>
    <text x="845" y="286" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">Approve</text>

    <!-- 6. Detailed Documentation & Build -->
    <rect x="595" y="263" width="215" height="64" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="2"/>
    <text x="702" y="289" text-anchor="middle" fill="#e6edf7" font-size="13" font-weight="700">Detailed Docs &amp; Build</text>
    <text x="702" y="308" text-anchor="middle" fill="#8b9bb8" font-size="11">BOM, Configs, Rack &amp; Stack</text>

    <!-- Build -> Testing & PO Signoff -->
    <line x1="595" y1="295" x2="535" y2="295" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-blue)"/>

    <!-- 7. Testing & Project Owner Testing Signoff -->
    <rect x="275" y="263" width="255" height="64" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="2"/>
    <text x="402" y="289" text-anchor="middle" fill="#e6edf7" font-size="13" font-weight="700">Testing &amp; PO Testing Signoff</text>
    <text x="402" y="308" text-anchor="middle" fill="#8b9bb8" font-size="11">Load, DR, Failover &amp; Acceptance</text>

    <!-- Testing -> Gate 2 (CAB) -->
    <path d="M 275 295 L 125 295 L 125 430" fill="none" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-blue)"/>

    <!-- ROW 3: Gate 2 (CAB) -> Readiness Gate -> Handoff & Operations -->
    <!-- 8. Gate 2 (CAB) Diamond -->
    <polygon points="125,433 200,480 125,527 50,480" fill="#131a2e" stroke="#ffd43b" stroke-width="2"/>
    <text x="125" y="476" text-anchor="middle" fill="#ffd43b" font-size="12" font-weight="700">Gate 2 (CAB)</text>
    <text x="125" y="492" text-anchor="middle" fill="#b8c4db" font-size="10">Change Approval</text>

    <!-- CAB Rework -> Build -->
    <path d="M 125 433 L 125 365 L 702 365 L 702 330" fill="none" stroke="#ffd43b" stroke-width="1.8" stroke-dasharray="5,4" marker-end="url(#arrow-yellow)"/>
    <text x="415" y="357" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Rework (Failed Test / Missing Evidence)</text>

    <!-- CAB Reject -->
    <line x1="125" y1="527" x2="125" y2="572" stroke="#ff6b6b" stroke-width="1.8" marker-end="url(#arrow-red)"/>
    <rect x="65" y="575" width="120" height="30" rx="6" fill="#2a1218" stroke="#ff6b6b" stroke-width="1.5"/>
    <text x="125" y="594" text-anchor="middle" fill="#ff6b6b" font-size="11" font-weight="700">Reject / Defer</text>

    <!-- CAB Approve -> Readiness Gate -->
    <line x1="200" y1="480" x2="365" y2="480" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrow-green)"/>
    <text x="282" y="470" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">Approve</text>

    <!-- 9. Readiness Gate Diamond -->
    <polygon points="445,433 525,480 445,527 365,480" fill="#131a2e" stroke="#ffd43b" stroke-width="2"/>
    <text x="445" y="476" text-anchor="middle" fill="#ffd43b" font-size="12" font-weight="700">Readiness Gate</text>
    <text x="445" y="492" text-anchor="middle" fill="#b8c4db" font-size="10">Ops &amp; Monitoring</text>

    <!-- Readiness Rework -> Testing -->
    <path d="M 445 433 L 445 395 L 402 395 L 402 330" fill="none" stroke="#ffd43b" stroke-width="1.8" stroke-dasharray="5,4" marker-end="url(#arrow-yellow)"/>
    <text x="425" y="388" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Rework</text>

    <!-- Readiness Reject -->
    <line x1="445" y1="527" x2="445" y2="572" stroke="#ff6b6b" stroke-width="1.8" marker-end="url(#arrow-red)"/>
    <rect x="385" y="575" width="120" height="30" rx="6" fill="#2a1218" stroke="#ff6b6b" stroke-width="1.5"/>
    <text x="445" y="594" text-anchor="middle" fill="#ff6b6b" font-size="11" font-weight="700">Reject / Hold</text>

    <!-- Readiness Approve -> Handoff & Operations -->
    <line x1="525" y1="480" x2="690" y2="480" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrow-green)"/>
    <text x="608" y="470" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">Approve</text>

    <!-- 10. Handoff & Operations -->
    <rect x="693" y="446" width="235" height="68" rx="8" fill="#112b26" stroke="#38d9a9" stroke-width="2.2"/>
    <text x="810" y="475" text-anchor="middle" fill="#38d9a9" font-size="14" font-weight="700">Handoff &amp; Operations</text>
    <text x="810" y="495" text-anchor="middle" fill="#b8c4db" font-size="11">Runbooks, CMDB, PIR &amp; BAU</text>
  </svg>

### Data Center Modernization — Gates, Choices, Requirement & Design Approvals

Source: [data-center-modernization.md](data-center-modernization.md)

<svg viewBox="0 0 1120 340" width="100%" style="width:100%;height:auto;display:block;">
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
    <text x="792" y="118" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Project Owner</text>
    <text x="792" y="131" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Testing Signoff</text>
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

### Data Center Modernization — End-to-End Governance Flowchart

Source: [data-center-modernization.md](data-center-modernization.md)

<svg viewBox="0 0 960 260" xmlns="http://www.w3.org/2000/svg" width="100%" style="width:100%;height:auto;display:block;">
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

### Audit Comparison Timeline — Gated Governance Flowchart

Source: [audit-comparison-timeline.md](audit-comparison-timeline.md)

<svg viewBox="0 0 1160 330" width="100%" style="width:100%;height:auto;display:block;">
    <defs>
      <marker id="arr-b-aud" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/></marker>
      <marker id="arr-g-aud" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/></marker>
      <marker id="arr-y-aud" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/></marker>
      <marker id="arr-r-aud" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/></marker>
    </defs>

    <!-- Legend -->
    <rect x="12" y="10" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="30" y="20" fill="#94a3b8" font-size="10.5">Stage / Build</text>
    <polygon points="122,10 130,16 122,22 114,16" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="138" y="20" fill="#94a3b8" font-size="10.5">Decision Gate</text>
    <line x1="230" y1="16" x2="252" y2="16" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-aud)"/>
    <text x="258" y="20" fill="#38d9a9" font-size="10.5">Approve</text>
    <line x1="322" y1="16" x2="344" y2="16" stroke="#ffd43b" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-y-aud)"/>
    <text x="350" y="20" fill="#ffd43b" font-size="10.5">Rework</text>
    <line x1="408" y1="16" x2="430" y2="16" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arr-r-aud)"/>
    <text x="436" y="20" fill="#ff6b6b" font-size="10.5">Reject</text>

    <!-- 1. Audit Scope & Targets -->
    <rect x="10" y="96" width="104" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="62" y="118" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">Audit Scope</text>
    <text x="62" y="132" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">&amp; Targets</text>
    <text x="62" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">Fleet &amp; EoL</text>
    <line x1="114" y1="126" x2="134" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-aud)"/>

    <!-- Gate 0 -->
    <polygon points="172,90 208,126 172,162 136,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="172" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 0</text>
    <text x="172" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Creds/Scope</text>
    <line x1="208" y1="126" x2="236" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-aud)"/>
    <text x="222" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 172 90 L 172 60 L 62 60 L 62 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-aud)"/>
    <text x="117" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="172" y1="162" x2="172" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-aud)"/>
    <rect x="132" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="172" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <!-- Design Gate 1: AIA -->
    <polygon points="274,90 310,126 274,162 238,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="274" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 1</text>
    <text x="274" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">SWQL/API</text>
    <line x1="310" y1="126" x2="338" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-aud)"/>
    <text x="324" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 274 90 L 274 60 L 194 60 L 194 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-aud)"/>
    <text x="234" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="274" y1="162" x2="274" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-aud)"/>
    <rect x="234" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="274" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <!-- Design Gate 2: LLD -->
    <polygon points="376,90 412,126 376,162 340,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="376" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 2</text>
    <text x="376" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">EoL &amp; Docs</text>
    <line x1="412" y1="126" x2="440" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-aud)"/>
    <text x="426" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 376 90 L 376 60 L 296 60 L 296 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-aud)"/>
    <text x="336" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="376" y1="162" x2="376" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-aud)"/>
    <rect x="336" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="376" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <!-- Automated Diff & Project Owner Testing Signoff -->
    <rect x="442" y="96" width="124" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="504" y="116" text-anchor="middle" fill="#4ea1ff" font-size="10" font-weight="700">Automated Diff</text>
    <text x="504" y="130" text-anchor="middle" fill="#e2e8f0" font-size="9">&amp; Project Owner</text>
    <text x="504" y="144" text-anchor="middle" fill="#94a3b8" font-size="8.5">Testing Signoff</text>
    <line x1="566" y1="126" x2="588" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-aud)"/>

    <!-- Gate 2: CAB -->
    <polygon points="626,90 662,126 626,162 590,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="626" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 3</text>
    <text x="626" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Remed. CAB</text>
    <line x1="662" y1="126" x2="690" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-aud)"/>
    <text x="676" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 626 90 L 626 60 L 504 60 L 504 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-aud)"/>
    <text x="565" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="626" y1="162" x2="626" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-aud)"/>
    <rect x="586" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="626" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <!-- Readiness Gate -->
    <polygon points="728,90 764,126 728,162 692,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="728" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Readiness</text>
    <text x="728" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Audit Signoff</text>
    <line x1="764" y1="126" x2="800" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-aud)"/>
    <text x="782" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 728 90 L 728 60 L 530 60 L 530 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-aud)"/>
    <text x="676" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="728" y1="162" x2="728" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-aud)"/>
    <rect x="688" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="728" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <!-- Audit Closed -->
    <rect x="802" y="96" width="114" height="60" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
    <text x="859" y="118" text-anchor="middle" fill="#38d9a9" font-size="10.5" font-weight="700">Audit Closed</text>
    <text x="859" y="132" text-anchor="middle" fill="#e2e8f0" font-size="9">Evidence Pack</text>
    <text x="859" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">Ops Handover</text>
  </svg>

### AWS Migration — End-to-End Flowchart

Source: [aws-migration.md](aws-migration.md)

<svg viewBox="0 0 960 230" width="100%" style="width:100%;height:auto;display:block;">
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
    <text x="677" y="42" text-anchor="middle" fill="#38d9a9" font-size="12" font-weight="700">4. Build &amp; Testing</text>
    <text x="677" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Provision VPC, TGW &amp; BGP</text>
    <text x="677" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Testing, CRQ &amp; Backout</text>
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
    <text x="716" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Testing &amp; PO Signoff</text>
    <text x="716" y="188" text-anchor="middle" fill="#94a3b8" font-size="9">Project Owner Testing Signoff</text>

    <rect x="800" y="152" width="150" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="875" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Acceptance / Handover</text>
    <text x="875" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">CMDB &amp; Ops Transition</text>
  </svg>

### AWS Migration — Gates, Choices, Requirement & Design Approvals

Source: [aws-migration.md](aws-migration.md)

<svg viewBox="0 0 1120 340" width="100%" style="width:100%;height:auto;display:block;">
    <defs>
      <marker id="arr-b-aws" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/></marker>
      <marker id="arr-g-aws" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/></marker>
      <marker id="arr-y-aws" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/></marker>
      <marker id="arr-r-aws" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/></marker>
    </defs>

    <!-- Legend -->
    <rect x="12" y="10" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="30" y="20" fill="#94a3b8" font-size="10.5">Stage / Build</text>
    <polygon points="122,10 130,16 122,22 114,16" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="138" y="20" fill="#94a3b8" font-size="10.5">Decision Gate</text>
    <line x1="230" y1="16" x2="252" y2="16" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-aws)"/>
    <text x="258" y="20" fill="#38d9a9" font-size="10.5">Approve</text>
    <line x1="322" y1="16" x2="344" y2="16" stroke="#ffd43b" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-y-aws)"/>
    <text x="350" y="20" fill="#ffd43b" font-size="10.5">Conditional / Rework</text>
    <line x1="472" y1="16" x2="494" y2="16" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arr-r-aws)"/>
    <text x="500" y="20" fill="#ff6b6b" font-size="10.5">Reject / Rollback</text>

    <!-- 1. Requirement Building -->
    <rect x="12" y="95" width="112" height="62" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="68" y="118" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Requirement</text>
    <text x="68" y="133" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Building</text>
    <text x="68" y="148" text-anchor="middle" fill="#94a3b8" font-size="9">Latency &amp; NFRs</text>
    <line x1="124" y1="126" x2="146" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-aws)"/>

    <!-- Gate 0 -->
    <polygon points="188,88 228,126 188,164 148,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="188" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Gate 0</text>
    <text x="188" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">Bus. Case</text>
    <line x1="228" y1="126" x2="262" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-aws)"/>
    <text x="245" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 188 88 L 188 58 L 68 58 L 68 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-aws)"/>
    <text x="128" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Rework: Clarify NFRs</text>
    <line x1="188" y1="164" x2="188" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-aws)"/>
    <rect x="140" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="188" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Defer Migration</text>

    <!-- Design Gate 1 (AIA) -->
    <polygon points="304,88 344,126 304,164 264,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="304" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Design G1</text>
    <text x="304" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">AIA Appr.</text>
    <line x1="344" y1="126" x2="378" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-aws)"/>
    <text x="361" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 304 88 L 304 58 L 210 58 L 210 96" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-aws)"/>
    <text x="262" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Fix CIDRs / DX</text>
    <line x1="304" y1="164" x2="304" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-aws)"/>
    <rect x="256" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="304" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Redesign WAN</text>

    <!-- Design Gate 2 (LLD) -->
    <polygon points="420,88 460,126 420,164 380,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="420" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Design G2</text>
    <text x="420" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">LLD Appr.</text>
    <line x1="460" y1="126" x2="494" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-aws)"/>
    <text x="477" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 420 88 L 420 58 L 326 58 L 326 96" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-aws)"/>
    <text x="378" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Tighten SGs/BGP</text>
    <line x1="420" y1="164" x2="420" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-aws)"/>
    <rect x="372" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="420" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Halt Build</text>

    <!-- Build & Testing -->
    <rect x="496" y="95" width="110" height="62" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="551" y="118" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Build &amp; Testing</text>
    <text x="551" y="133" text-anchor="middle" fill="#e2e8f0" font-size="9.5">VPC, TGW &amp; BGP</text>
    <text x="551" y="147" text-anchor="middle" fill="#94a3b8" font-size="9">CRQ &amp; Runbook</text>
    <line x1="606" y1="126" x2="634" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-aws)"/>

    <!-- Gate 2 (CAB) -->
    <polygon points="676,88 716,126 676,164 636,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="676" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Gate 2</text>
    <text x="676" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">CAB Appr.</text>
    <line x1="716" y1="126" x2="750" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-aws)"/>
    <text x="733" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 676 88 L 676 58 L 551 58 L 551 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-aws)"/>
    <text x="614" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Update Backout</text>
    <line x1="676" y1="164" x2="676" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-aws)"/>
    <rect x="628" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="676" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Cancel Window</text>

    <!-- Project Owner Testing Signoff -->
    <polygon points="792,88 832,126 792,164 752,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="792" y="118" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Project Owner</text>
    <text x="792" y="131" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Testing Signoff</text>
    <line x1="832" y1="126" x2="876" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-aws)"/>
    <text x="854" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 792 88 L 792 58 L 580 58 L 580 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-aws)"/>
    <text x="735" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Fix BGP / Probe</text>
    <line x1="792" y1="164" x2="792" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-aws)"/>
    <rect x="744" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="792" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Revert DNS/GTM</text>

    <!-- Acceptance -->
    <rect x="878" y="95" width="122" height="62" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
    <text x="939" y="118" text-anchor="middle" fill="#38d9a9" font-size="11" font-weight="700">Acceptance</text>
    <text x="939" y="133" text-anchor="middle" fill="#e2e8f0" font-size="9.5">CMDB &amp; Ops</text>
    <text x="939" y="147" text-anchor="middle" fill="#94a3b8" font-size="9">Handover Complete</text>
  </svg>

### Citrix VDI Rollout — Project Flowchart (Gated Governance)

Source: [citrix-vdi.md](citrix-vdi.md)

<svg viewBox="0 0 1160 330" width="100%" style="width:100%;height:auto;display:block;">
    <defs>
      <marker id="arr-b-vdi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/></marker>
      <marker id="arr-g-vdi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/></marker>
      <marker id="arr-y-vdi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/></marker>
      <marker id="arr-r-vdi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/></marker>
    </defs>

    <!-- Legend -->
    <rect x="12" y="10" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="30" y="20" fill="#94a3b8" font-size="10.5">Stage / Build</text>
    <polygon points="122,10 130,16 122,22 114,16" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="138" y="20" fill="#94a3b8" font-size="10.5">Decision Gate</text>
    <line x1="230" y1="16" x2="252" y2="16" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-vdi)"/>
    <text x="258" y="20" fill="#38d9a9" font-size="10.5">Approve</text>
    <line x1="322" y1="16" x2="344" y2="16" stroke="#ffd43b" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-y-vdi)"/>
    <text x="350" y="20" fill="#ffd43b" font-size="10.5">Rework</text>
    <line x1="408" y1="16" x2="430" y2="16" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arr-r-vdi)"/>
    <text x="436" y="20" fill="#ff6b6b" font-size="10.5">Reject</text>

    <!-- 1. Requirement Building -->
    <rect x="10" y="96" width="104" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="62" y="118" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">Requirement</text>
    <text x="62" y="132" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">Building</text>
    <text x="62" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">VDI &amp; Apps</text>
    <line x1="114" y1="126" x2="134" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-vdi)"/>

    <!-- Gate 0 -->
    <polygon points="172,90 208,126 172,162 136,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="172" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 0</text>
    <text x="172" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Intake</text>
    <line x1="208" y1="126" x2="236" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-vdi)"/>
    <text x="222" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 172 90 L 172 60 L 62 60 L 62 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-vdi)"/>
    <text x="117" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Clarify App List</text>
    <line x1="172" y1="162" x2="172" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-vdi)"/>
    <rect x="132" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="172" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Defer VDI</text>

    <!-- Design Gate 1: AIA -->
    <polygon points="274,90 310,126 274,162 238,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="274" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G1</text>
    <text x="274" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">AIA</text>
    <line x1="310" y1="126" x2="338" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-vdi)"/>
    <text x="324" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 274 90 L 274 60 L 194 60 L 194 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-vdi)"/>
    <text x="234" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Fix NetScaler/F5</text>
    <line x1="274" y1="162" x2="274" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-vdi)"/>
    <rect x="234" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="274" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Redesign Pod</text>

    <!-- Design Gate 2: LLD -->
    <polygon points="376,90 412,126 376,162 340,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="376" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G2</text>
    <text x="376" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">LLD</text>
    <line x1="412" y1="126" x2="440" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-vdi)"/>
    <text x="426" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 376 90 L 376 60 L 296 60 L 296 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-vdi)"/>
    <text x="336" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Fix MCS/GPO/FW</text>
    <line x1="376" y1="162" x2="376" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-vdi)"/>
    <rect x="336" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="376" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Halt Image</text>

    <!-- Build/Test & Project Owner Testing Signoff -->
    <rect x="442" y="96" width="124" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="504" y="116" text-anchor="middle" fill="#4ea1ff" font-size="10" font-weight="700">Golden Image &amp;</text>
    <text x="504" y="130" text-anchor="middle" fill="#e2e8f0" font-size="9">Pilot UAT &amp; PO</text>
    <text x="504" y="144" text-anchor="middle" fill="#94a3b8" font-size="8.5">Testing Signoff</text>
    <line x1="566" y1="126" x2="588" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-vdi)"/>

    <!-- Gate 2: CAB -->
    <polygon points="626,90 662,126 626,162 590,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="626" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 2</text>
    <text x="626" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">CAB</text>
    <line x1="662" y1="126" x2="690" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-vdi)"/>
    <text x="676" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 626 90 L 626 60 L 504 60 L 504 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-vdi)"/>
    <text x="565" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Update Wave Plan</text>
    <line x1="626" y1="162" x2="626" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-vdi)"/>
    <rect x="586" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="626" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Cancel Window</text>

    <!-- Readiness Gate -->
    <polygon points="728,90 764,126 728,162 692,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="728" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Readiness</text>
    <text x="728" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Gate</text>
    <line x1="764" y1="126" x2="800" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-vdi)"/>
    <text x="782" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 728 90 L 728 60 L 530 60 L 530 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-vdi)"/>
    <text x="676" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Fix Profile/Latency</text>
    <line x1="728" y1="162" x2="728" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-vdi)"/>
    <rect x="688" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="728" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Revert Wave 1</text>

    <!-- Acceptance -->
    <rect x="802" y="96" width="114" height="60" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
    <text x="859" y="118" text-anchor="middle" fill="#38d9a9" font-size="10.5" font-weight="700">Acceptance</text>
    <text x="859" y="132" text-anchor="middle" fill="#e2e8f0" font-size="9">Wave 1 &amp; 2</text>
    <text x="859" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">Help Desk Handover</text>
  </svg>

### Mobile App Release — End-to-End Flowchart

Source: [mobile-app.md](mobile-app.md)

<svg viewBox="0 0 960 230" width="100%" style="width:100%;height:auto;display:block;">
    <defs>
      <marker id="arrow-mob" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/>
      </marker>
    </defs>
    <!-- Phase Boxes -->
    <rect x="10" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="95" y="42" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">1. Requirement Building</text>
    <text x="95" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Intake &amp; Stakeholder Reqs</text>
    <text x="95" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Peak RPS, TLS &amp; NFRs</text>
    <line x1="180" y1="64" x2="202" y2="64" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-mob)"/>

    <rect x="204" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="289" y="42" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">2. Architecture (AIA)</text>
    <text x="289" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">CDN Cache &amp; WAF Rules</text>
    <text x="289" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">VIP Reuse &amp; Certs</text>
    <line x1="374" y1="64" x2="396" y2="64" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-mob)"/>

    <rect x="398" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="483" y="42" text-anchor="middle" fill="#4ea1ff" font-size="12" font-weight="700">3. Detailed Design (LLD)</text>
    <text x="483" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">F5 VIP, Pool &amp; iRule</text>
    <text x="483" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">SNAT &amp; TCP Profiles</text>
    <line x1="568" y1="64" x2="590" y2="64" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-mob)"/>

    <rect x="592" y="18" width="170" height="92" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="677" y="42" text-anchor="middle" fill="#38d9a9" font-size="12" font-weight="700">4. Build &amp; Testing</text>
    <text x="677" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Stage VIPs &amp; Monitors</text>
    <text x="677" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Testing, TLS &amp; CAB</text>
    <line x1="762" y1="64" x2="784" y2="64" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrow-mob)"/>

    <rect x="786" y="18" width="164" height="92" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="868" y="42" text-anchor="middle" fill="#38d9a9" font-size="12" font-weight="700">5. Canary &amp; Ops</text>
    <text x="868" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Canary 5% -&gt; 100%</text>
    <text x="868" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Verify p95, 5xx &amp; TLS</text>

    <!-- Governance Gates Row -->
    <text x="10" y="142" fill="#ffd43b" font-size="11" font-weight="700">GOVERNANCE GATES:</text>
    <rect x="10" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="84" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Gate 0: Business Case</text>
    <text x="84" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">API Scope &amp; NFRs</text>

    <rect x="168" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="242" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Design Gate 1: AIA</text>
    <text x="242" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">CDN, WAF &amp; TLS Plan</text>

    <rect x="326" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="400" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Design Gate 2: LLD</text>
    <text x="400" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">F5 VIP &amp; SNAT Review</text>

    <rect x="484" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="558" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Gate 2: CAB</text>
    <text x="558" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Canary &amp; Rollback CRQ</text>

    <rect x="642" y="152" width="148" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="716" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Testing &amp; PO Signoff</text>
    <text x="716" y="188" text-anchor="middle" fill="#94a3b8" font-size="9">Project Owner Testing Signoff</text>

    <rect x="800" y="152" width="150" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="875" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Acceptance / Handover</text>
    <text x="875" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Dashboards to Ops</text>
  </svg>

### Mobile App Release — Gates, Choices, Requirement & Design Approvals

Source: [mobile-app.md](mobile-app.md)

<svg viewBox="0 0 1120 340" width="100%" style="width:100%;height:auto;display:block;">
    <defs>
      <marker id="arr-b-mob" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/></marker>
      <marker id="arr-g-mob" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/></marker>
      <marker id="arr-y-mob" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/></marker>
      <marker id="arr-r-mob" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/></marker>
    </defs>

    <!-- Legend -->
    <rect x="12" y="10" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="30" y="20" fill="#94a3b8" font-size="10.5">Stage / Build</text>
    <polygon points="122,10 130,16 122,22 114,16" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="138" y="20" fill="#94a3b8" font-size="10.5">Decision Gate</text>
    <line x1="230" y1="16" x2="252" y2="16" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-mob)"/>
    <text x="258" y="20" fill="#38d9a9" font-size="10.5">Approve</text>
    <line x1="322" y1="16" x2="344" y2="16" stroke="#ffd43b" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-y-mob)"/>
    <text x="350" y="20" fill="#ffd43b" font-size="10.5">Conditional / Rework</text>
    <line x1="472" y1="16" x2="494" y2="16" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arr-r-mob)"/>
    <text x="500" y="20" fill="#ff6b6b" font-size="10.5">Reject / Rollback</text>

    <!-- 1. Requirement Building -->
    <rect x="12" y="95" width="112" height="62" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="68" y="118" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Requirement</text>
    <text x="68" y="133" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Building</text>
    <text x="68" y="148" text-anchor="middle" fill="#94a3b8" font-size="9">Peak RPS &amp; TLS</text>
    <line x1="124" y1="126" x2="146" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-mob)"/>

    <!-- Gate 0 -->
    <polygon points="188,88 228,126 188,164 148,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="188" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Gate 0</text>
    <text x="188" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">Bus. Case</text>
    <line x1="228" y1="126" x2="262" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-mob)"/>
    <text x="245" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 188 88 L 188 58 L 68 58 L 68 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-mob)"/>
    <text x="128" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Clarify API Scope</text>
    <line x1="188" y1="164" x2="188" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-mob)"/>
    <rect x="140" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="188" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Defer Release</text>

    <!-- Design Gate 1 (AIA) -->
    <polygon points="304,88 344,126 304,164 264,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="304" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Design G1</text>
    <text x="304" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">AIA Appr.</text>
    <line x1="344" y1="126" x2="378" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-mob)"/>
    <text x="361" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 304 88 L 304 58 L 210 58 L 210 96" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-mob)"/>
    <text x="262" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Adjust CDN/WAF</text>
    <line x1="304" y1="164" x2="304" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-mob)"/>
    <rect x="256" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="304" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Redesign Edge</text>

    <!-- Design Gate 2 (LLD) -->
    <polygon points="420,88 460,126 420,164 380,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="420" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Design G2</text>
    <text x="420" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">LLD Appr.</text>
    <line x1="460" y1="126" x2="494" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-mob)"/>
    <text x="477" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 420 88 L 420 58 L 326 58 L 326 96" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-mob)"/>
    <text x="378" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Fix SNAT/iRule</text>
    <line x1="420" y1="164" x2="420" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-mob)"/>
    <rect x="372" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="420" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Halt Build</text>

    <!-- Build & Testing -->
    <rect x="496" y="95" width="110" height="62" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="551" y="118" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Build &amp; Testing</text>
    <text x="551" y="133" text-anchor="middle" fill="#e2e8f0" font-size="9.5">Stage VIPs &amp; TLS</text>
    <text x="551" y="147" text-anchor="middle" fill="#94a3b8" font-size="9">Synthetic Probes</text>
    <line x1="606" y1="126" x2="634" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-mob)"/>

    <!-- Gate 2 (CAB) -->
    <polygon points="676,88 716,126 676,164 636,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="676" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Gate 2</text>
    <text x="676" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">CAB Appr.</text>
    <line x1="716" y1="126" x2="750" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-mob)"/>
    <text x="733" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 676 88 L 676 58 L 551 58 L 551 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-mob)"/>
    <text x="614" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Refine Canary %</text>
    <line x1="676" y1="164" x2="676" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-mob)"/>
    <rect x="628" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="676" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Cancel Release</text>

    <!-- Project Owner Testing Signoff -->
    <polygon points="792,88 832,126 792,164 752,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="792" y="118" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Project Owner</text>
    <text x="792" y="131" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Testing Signoff</text>
    <line x1="832" y1="126" x2="876" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-mob)"/>
    <text x="854" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 792 88 L 792 58 L 580 58 L 580 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-mob)"/>
    <text x="735" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Fix TLS / Monitor</text>
    <line x1="792" y1="164" x2="792" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-mob)"/>
    <rect x="744" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="792" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Revert VIP/Pool</text>

    <!-- Acceptance -->
    <rect x="878" y="95" width="122" height="62" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
    <text x="939" y="118" text-anchor="middle" fill="#38d9a9" font-size="11" font-weight="700">Acceptance</text>
    <text x="939" y="133" text-anchor="middle" fill="#e2e8f0" font-size="9.5">100% Canary &amp;</text>
    <text x="939" y="147" text-anchor="middle" fill="#94a3b8" font-size="9">Dashboards to Ops</text>
  </svg>

### Bill of Materials & Procurement — Gates, Choices, Requirement & Design Approvals

Source: [procurement-bom.md](procurement-bom.md)

<svg viewBox="0 0 1160 330" width="100%" style="width:100%;height:auto;display:block;">
    <defs>
      <marker id="arr-b-bom" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/></marker>
      <marker id="arr-g-bom" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/></marker>
      <marker id="arr-y-bom" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/></marker>
      <marker id="arr-r-bom" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/></marker>
    </defs>
    <rect x="12" y="10" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="30" y="20" fill="#94a3b8" font-size="10.5">Stage / Build</text>
    <polygon points="122,10 130,16 122,22 114,16" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="138" y="20" fill="#94a3b8" font-size="10.5">Decision Gate</text>
    <line x1="230" y1="16" x2="252" y2="16" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-bom)"/>
    <text x="258" y="20" fill="#38d9a9" font-size="10.5">Approve</text>
    <line x1="322" y1="16" x2="344" y2="16" stroke="#ffd43b" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-y-bom)"/>
    <text x="350" y="20" fill="#ffd43b" font-size="10.5">Rework</text>
    <line x1="408" y1="16" x2="430" y2="16" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arr-r-bom)"/>
    <text x="436" y="20" fill="#ff6b6b" font-size="10.5">Reject</text>

    <rect x="10" y="96" width="104" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="62" y="118" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">BOM &amp; Specs</text>
    <text x="62" y="132" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">$320K CapEx</text>
    <text x="62" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">+10% Cont.</text>
    <line x1="114" y1="126" x2="134" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-bom)"/>

    <polygon points="172,90 208,126 172,162 136,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="172" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 0</text>
    <text x="172" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Budget/CapEx</text>
    <line x1="208" y1="126" x2="236" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-bom)"/>
    <text x="222" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 172 90 L 172 60 L 62 60 L 62 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-bom)"/>
    <text x="117" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="172" y1="162" x2="172" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-bom)"/>
    <rect x="132" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="172" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="274,90 310,126 274,162 238,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="274" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G1</text>
    <text x="274" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">BOM / Vendor</text>
    <line x1="310" y1="126" x2="338" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-bom)"/>
    <text x="324" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 274 90 L 274 60 L 194 60 L 194 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-bom)"/>
    <text x="234" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="274" y1="162" x2="274" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-bom)"/>
    <rect x="234" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="274" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="376,90 412,126 376,162 340,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="376" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G2</text>
    <text x="376" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">PO &amp; Lead</text>
    <line x1="412" y1="126" x2="440" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-bom)"/>
    <text x="426" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 376 90 L 376 60 L 296 60 L 296 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-bom)"/>
    <text x="336" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="376" y1="162" x2="376" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-bom)"/>
    <rect x="336" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="376" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <rect x="442" y="96" width="124" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="504" y="116" text-anchor="middle" fill="#4ea1ff" font-size="10" font-weight="700">Staging, Burn-in</text>
    <text x="504" y="130" text-anchor="middle" fill="#e2e8f0" font-size="9">&amp; Owner Testing</text>
    <text x="504" y="144" text-anchor="middle" fill="#94a3b8" font-size="8.5">W11–W16 QA</text>
    <line x1="566" y1="126" x2="588" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-bom)"/>

    <polygon points="626,90 662,126 626,162 590,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="626" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 2</text>
    <text x="626" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">CAB Cutover</text>
    <line x1="662" y1="126" x2="690" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-bom)"/>
    <text x="676" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 626 90 L 626 60 L 504 60 L 504 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-bom)"/>
    <text x="565" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="626" y1="162" x2="626" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-bom)"/>
    <rect x="586" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="626" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="728,90 764,126 728,162 692,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="728" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Readiness</text>
    <text x="728" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Spares &amp; RMA</text>
    <line x1="764" y1="126" x2="800" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-bom)"/>
    <text x="782" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 728 90 L 728 60 L 530 60 L 530 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-bom)"/>
    <text x="676" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="728" y1="162" x2="728" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-bom)"/>
    <rect x="688" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="728" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <rect x="802" y="96" width="114" height="60" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
    <text x="859" y="118" text-anchor="middle" fill="#38d9a9" font-size="10.5" font-weight="700">Asset Handover</text>
    <text x="859" y="132" text-anchor="middle" fill="#e2e8f0" font-size="9">CMDB &amp; Warranty</text>
    <text x="859" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">W20 Close</text>
  </svg>

### Project Checklist — Readiness Gate Flowchart

Source: [project-checklist.md](project-checklist.md)

<svg viewBox="0 0 960 230" width="100%" style="width:100%;height:auto;display:block;">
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

### Project Checklist — Gates, Choices, Requirement & Design Approvals

Source: [project-checklist.md](project-checklist.md)

<svg viewBox="0 0 1120 340" width="100%" style="width:100%;height:auto;display:block;">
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

### Project Timeline — Gates, Choices, Requirement & Design Approvals

Source: [project-timeline.md](project-timeline.md)

<svg viewBox="0 0 1160 330" width="100%" style="width:100%;height:auto;display:block;">
    <defs>
      <marker id="arr-b-ptl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/></marker>
      <marker id="arr-g-ptl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/></marker>
      <marker id="arr-y-ptl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/></marker>
      <marker id="arr-r-ptl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/></marker>
    </defs>
    <rect x="12" y="10" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="30" y="20" fill="#94a3b8" font-size="10.5">Stage / Build</text>
    <polygon points="122,10 130,16 122,22 114,16" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="138" y="20" fill="#94a3b8" font-size="10.5">Decision Gate</text>
    <line x1="230" y1="16" x2="252" y2="16" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-ptl)"/>
    <text x="258" y="20" fill="#38d9a9" font-size="10.5">Approve</text>
    <line x1="322" y1="16" x2="344" y2="16" stroke="#ffd43b" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-y-ptl)"/>
    <text x="350" y="20" fill="#ffd43b" font-size="10.5">Rework</text>
    <line x1="408" y1="16" x2="430" y2="16" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arr-r-ptl)"/>
    <text x="436" y="20" fill="#ff6b6b" font-size="10.5">Reject</text>

    <rect x="10" y="96" width="104" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="62" y="118" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">Contract &amp;</text>
    <text x="62" y="132" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">Scope</text>
    <text x="62" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">Intake &amp; RACI</text>
    <line x1="114" y1="126" x2="134" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-ptl)"/>

    <polygon points="172,90 208,126 172,162 136,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="172" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 0</text>
    <text x="172" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Charter</text>
    <line x1="208" y1="126" x2="236" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-ptl)"/>
    <text x="222" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 172 90 L 172 60 L 62 60 L 62 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-ptl)"/>
    <text x="117" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="172" y1="162" x2="172" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-ptl)"/>
    <rect x="132" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="172" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="274,90 310,126 274,162 238,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="274" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G1</text>
    <text x="274" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">AIA (W1–W3)</text>
    <line x1="310" y1="126" x2="338" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-ptl)"/>
    <text x="324" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 274 90 L 274 60 L 194 60 L 194 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-ptl)"/>
    <text x="234" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="274" y1="162" x2="274" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-ptl)"/>
    <rect x="234" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="274" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="376,90 412,126 376,162 340,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="376" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G2</text>
    <text x="376" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">LLD &amp; BOM</text>
    <line x1="412" y1="126" x2="440" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-ptl)"/>
    <text x="426" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 376 90 L 376 60 L 296 60 L 296 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-ptl)"/>
    <text x="336" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="376" y1="162" x2="376" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-ptl)"/>
    <rect x="336" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="376" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <rect x="442" y="96" width="124" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="504" y="116" text-anchor="middle" fill="#4ea1ff" font-size="10" font-weight="700">Build, Test &amp;</text>
    <text x="504" y="130" text-anchor="middle" fill="#e2e8f0" font-size="9">Owner Signoff</text>
    <text x="504" y="144" text-anchor="middle" fill="#94a3b8" font-size="8.5">Runbooks &amp; UAT</text>
    <line x1="566" y1="126" x2="588" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-ptl)"/>

    <polygon points="626,90 662,126 626,162 590,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="626" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 2</text>
    <text x="626" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">CAB (RFC)</text>
    <line x1="662" y1="126" x2="690" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-ptl)"/>
    <text x="676" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 626 90 L 626 60 L 504 60 L 504 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-ptl)"/>
    <text x="565" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="626" y1="162" x2="626" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-ptl)"/>
    <rect x="586" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="626" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="728,90 764,126 728,162 692,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="728" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Readiness</text>
    <text x="728" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Ops Check</text>
    <line x1="764" y1="126" x2="800" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-ptl)"/>
    <text x="782" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 728 90 L 728 60 L 530 60 L 530 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-ptl)"/>
    <text x="676" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="728" y1="162" x2="728" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-ptl)"/>
    <rect x="688" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="728" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <rect x="802" y="96" width="114" height="60" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
    <text x="859" y="118" text-anchor="middle" fill="#38d9a9" font-size="10.5" font-weight="700">Ops Handover</text>
    <text x="859" y="132" text-anchor="middle" fill="#e2e8f0" font-size="9">As-Built Docs</text>
    <text x="859" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">W16+ Close</text>
  </svg>

### Rack and Stack Implementation — Gates, Choices, Requirement & Design Approvals

Source: [rack-and-stack.md](rack-and-stack.md)

<svg viewBox="0 0 1590 330" width="100%" style="width:100%;height:auto;display:block;">
    <defs>
      <marker id="arr-b-rns" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/></marker>
      <marker id="arr-g-rns" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/></marker>
      <marker id="arr-y-rns" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/></marker>
      <marker id="arr-r-rns" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/></marker>
    </defs>
    <rect x="12" y="10" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="30" y="20" fill="#94a3b8" font-size="10.5">Stage / Build</text>
    <polygon points="122,10 130,16 122,22 114,16" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="138" y="20" fill="#94a3b8" font-size="10.5">Decision Gate</text>
    <line x1="230" y1="16" x2="252" y2="16" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-rns)"/>
    <text x="258" y="20" fill="#38d9a9" font-size="10.5">Approve</text>
    <line x1="322" y1="16" x2="344" y2="16" stroke="#ffd43b" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-y-rns)"/>
    <text x="350" y="20" fill="#ffd43b" font-size="10.5">Rework</text>
    <line x1="408" y1="16" x2="430" y2="16" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arr-r-rns)"/>
    <text x="436" y="20" fill="#ff6b6b" font-size="10.5">Reject</text>

    <rect x="10" y="96" width="104" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="62" y="118" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">Site &amp; Power</text>
    <text x="62" y="132" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">Survey</text>
    <text x="62" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">RU &amp; Cooling</text>
    <line x1="114" y1="126" x2="134" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-rns)"/>

    <polygon points="172,90 208,126 172,162 136,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="172" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 0</text>
    <text x="172" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Space/Power</text>
    <line x1="208" y1="126" x2="236" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-rns)"/>
    <text x="222" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 172 90 L 172 60 L 62 60 L 62 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-rns)"/>
    <text x="117" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="172" y1="162" x2="172" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-rns)"/>
    <rect x="132" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="172" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="274,90 310,126 274,162 238,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="274" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G1</text>
    <text x="274" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Rack Elev.</text>
    <line x1="310" y1="126" x2="338" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-rns)"/>
    <text x="324" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 274 90 L 274 60 L 194 60 L 194 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-rns)"/>
    <text x="234" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="274" y1="162" x2="274" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-rns)"/>
    <rect x="234" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="274" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="376,90 412,126 376,162 340,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="376" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G2</text>
    <text x="376" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Cabling/Port</text>
    <line x1="412" y1="126" x2="440" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-rns)"/>
    <text x="426" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 376 90 L 376 60 L 296 60 L 296 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-rns)"/>
    <text x="336" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="376" y1="162" x2="376" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-rns)"/>
    <rect x="336" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="376" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="478,90 514,126 478,162 442,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="478" y="120" text-anchor="middle" fill="#ffd43b" font-size="9" font-weight="700">BOM Gap</text>
    <text x="478" y="132" text-anchor="middle" fill="#e2e8f0" font-size="8">Check</text>
    <text x="478" y="143" text-anchor="middle" fill="#94a3b8" font-size="7.5">SFPs/Rails/Cables</text>
    <line x1="514" y1="126" x2="542" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-rns)"/>
    <text x="528" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Complete</text>
    <line x1="478" y1="162" x2="478" y2="196" stroke="#ffd43b" stroke-width="1.6" stroke-dasharray="4,2" marker-end="url(#arr-y-rns)"/>
    <text x="512" y="183" text-anchor="middle" fill="#ffd43b" font-size="8">Missing Items</text>
    <rect x="414" y="198" width="128" height="44" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.4"/>
    <text x="478" y="216" text-anchor="middle" fill="#ffd43b" font-size="8.5" font-weight="700">Expedite PO /</text>
    <text x="478" y="229" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Pull from Spares</text>
    <line x1="478" y1="242" x2="478" y2="264" stroke="#4ea1ff" stroke-width="1.5" marker-end="url(#arr-b-rns)"/>
    <rect x="414" y="266" width="128" height="34" rx="6" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.4"/>
    <text x="478" y="287" text-anchor="middle" fill="#4ea1ff" font-size="8.5" font-weight="700">Staging Re-verify</text>
    <path d="M 414 283 L 400 283 L 400 126 L 440 126" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-rns)"/>

    <rect x="544" y="96" width="110" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="599" y="116" text-anchor="middle" fill="#4ea1ff" font-size="9" font-weight="700">Structured Wiring</text>
    <text x="599" y="129" text-anchor="middle" fill="#4ea1ff" font-size="9" font-weight="700">&amp; Power First</text>
    <text x="599" y="144" text-anchor="middle" fill="#94a3b8" font-size="7.5">PDU · Cat6A · Fiber</text>
    <line x1="654" y1="126" x2="668" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-rns)"/>

    <rect x="670" y="96" width="108" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="724" y="116" text-anchor="middle" fill="#4ea1ff" font-size="9" font-weight="700">Measure</text>
    <text x="724" y="129" text-anchor="middle" fill="#4ea1ff" font-size="9" font-weight="700">Consumption</text>
    <text x="724" y="144" text-anchor="middle" fill="#94a3b8" font-size="7.5">Audit Port/Fiber/RU</text>
    <line x1="778" y1="126" x2="792" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-rns)"/>

    <rect x="794" y="96" width="106" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="847" y="116" text-anchor="middle" fill="#4ea1ff" font-size="9" font-weight="700">Final Rack &amp;</text>
    <text x="847" y="129" text-anchor="middle" fill="#4ea1ff" font-size="9" font-weight="700">Stack Orders</text>
    <text x="847" y="144" text-anchor="middle" fill="#94a3b8" font-size="7.5">To Network Team</text>
    <line x1="900" y1="126" x2="914" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-rns)"/>

    <rect x="916" y="96" width="96" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="964" y="116" text-anchor="middle" fill="#4ea1ff" font-size="9" font-weight="700">Rack Installer</text>
    <text x="964" y="129" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Device Placement</text>
    <text x="964" y="144" text-anchor="middle" fill="#94a3b8" font-size="7.5">Mount &amp; Rails</text>
    <line x1="1012" y1="126" x2="1026" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-rns)"/>

    <rect x="1028" y="96" width="82" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="1069" y="118" text-anchor="middle" fill="#4ea1ff" font-size="9.5" font-weight="700">Power On</text>
    <text x="1069" y="132" text-anchor="middle" fill="#e2e8f0" font-size="8.5">PDU &amp; POST</text>
    <text x="1069" y="145" text-anchor="middle" fill="#94a3b8" font-size="8">Burn-in</text>
    <line x1="1110" y1="126" x2="1124" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-rns)"/>

    <rect x="1126" y="96" width="96" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="1174" y="118" text-anchor="middle" fill="#4ea1ff" font-size="9.5" font-weight="700">L1/L2</text>
    <text x="1174" y="131" text-anchor="middle" fill="#4ea1ff" font-size="9.5" font-weight="700">Functional Testing &amp; Validation</text>
    <text x="1174" y="145" text-anchor="middle" fill="#94a3b8" font-size="7.5">Optics &amp; CDP/LLDP</text>
    <line x1="1222" y1="126" x2="1244" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-rns)"/>

    <rect x="1246" y="96" width="108" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="1300" y="116" text-anchor="middle" fill="#4ea1ff" font-size="9" font-weight="700">Monitoring &amp;</text>
    <text x="1300" y="129" text-anchor="middle" fill="#4ea1ff" font-size="9" font-weight="700">NPM Onboarding</text>
    <text x="1300" y="144" text-anchor="middle" fill="#94a3b8" font-size="7.5">NPM · CMDB · Syslog</text>
    <line x1="1354" y1="126" x2="1374" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-rns)"/>

    <polygon points="1412,90 1448,126 1412,162 1376,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="1412" y="122" text-anchor="middle" fill="#ffd43b" font-size="8.5" font-weight="700">Data Center</text>
    <text x="1412" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8">Sign-off</text>
    <line x1="1448" y1="126" x2="1482" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-rns)"/>
    <text x="1465" y="118" text-anchor="middle" fill="#38d9a9" font-size="7.5">Approve</text>
    <path d="M 1412 90 L 1412 60 L 1300 60 L 1300 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-rns)"/>
    <text x="1356" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="1412" y1="162" x2="1412" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-rns)"/>
    <rect x="1376" y="228" width="72" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="1412" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <rect x="1484" y="96" width="90" height="60" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
    <text x="1529" y="118" text-anchor="middle" fill="#38d9a9" font-size="9.5" font-weight="700">Handover</text>
    <text x="1529" y="132" text-anchor="middle" fill="#e2e8f0" font-size="8.5">As-Built</text>
    <text x="1529" y="146" text-anchor="middle" fill="#94a3b8" font-size="8">W12 QA</text>
  </svg>

### Project Timeline Chart — Gates, Choices, Requirement & Design Approvals

Source: [timeline-chart.md](timeline-chart.md)

<svg viewBox="0 0 1160 330" width="100%" style="width:100%;height:auto;display:block;">
    <defs>
      <marker id="arr-b-tc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/></marker>
      <marker id="arr-g-tc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/></marker>
      <marker id="arr-y-tc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/></marker>
      <marker id="arr-r-tc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/></marker>
    </defs>
    <rect x="12" y="10" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="30" y="20" fill="#94a3b8" font-size="10.5">Stage / Build</text>
    <polygon points="122,10 130,16 122,22 114,16" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="138" y="20" fill="#94a3b8" font-size="10.5">Decision Gate</text>
    <line x1="230" y1="16" x2="252" y2="16" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-tc)"/>
    <text x="258" y="20" fill="#38d9a9" font-size="10.5">Approve</text>
    <line x1="322" y1="16" x2="344" y2="16" stroke="#ffd43b" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-y-tc)"/>
    <text x="350" y="20" fill="#ffd43b" font-size="10.5">Rework</text>
    <line x1="408" y1="16" x2="430" y2="16" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arr-r-tc)"/>
    <text x="436" y="20" fill="#ff6b6b" font-size="10.5">Reject</text>

    <rect x="10" y="96" width="104" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="62" y="118" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">Govern &amp;</text>
    <text x="62" y="132" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">Design</text>
    <text x="62" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">W1–W6 Scope</text>
    <line x1="114" y1="126" x2="134" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-tc)"/>

    <polygon points="172,90 208,126 172,162 136,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="172" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 0</text>
    <text x="172" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Biz Case</text>
    <line x1="208" y1="126" x2="236" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-tc)"/>
    <text x="222" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 172 90 L 172 60 L 62 60 L 62 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-tc)"/>
    <text x="117" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="172" y1="162" x2="172" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-tc)"/>
    <rect x="132" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="172" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="274,90 310,126 274,162 238,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="274" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G1</text>
    <text x="274" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">AIA (W5)</text>
    <line x1="310" y1="126" x2="338" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-tc)"/>
    <text x="324" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 274 90 L 274 60 L 194 60 L 194 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-tc)"/>
    <text x="234" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="274" y1="162" x2="274" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-tc)"/>
    <rect x="234" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="274" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="376,90 412,126 376,162 340,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="376" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G2</text>
    <text x="376" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Sec &amp; Design</text>
    <line x1="412" y1="126" x2="440" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-tc)"/>
    <text x="426" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 376 90 L 376 60 L 296 60 L 296 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-tc)"/>
    <text x="336" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="376" y1="162" x2="376" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-tc)"/>
    <rect x="336" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="376" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <rect x="442" y="96" width="124" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="504" y="116" text-anchor="middle" fill="#4ea1ff" font-size="10" font-weight="700">Pilot &amp; Prod</text>
    <text x="504" y="130" text-anchor="middle" fill="#e2e8f0" font-size="9">W11–W16 UAT</text>
    <text x="504" y="144" text-anchor="middle" fill="#94a3b8" font-size="8.5">Owner Signoff</text>
    <line x1="566" y1="126" x2="588" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-tc)"/>

    <polygon points="626,90 662,126 626,162 590,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="626" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 2</text>
    <text x="626" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">RFC/CAB (W8)</text>
    <line x1="662" y1="126" x2="690" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-tc)"/>
    <text x="676" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 626 90 L 626 60 L 504 60 L 504 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-tc)"/>
    <text x="565" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="626" y1="162" x2="626" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-tc)"/>
    <rect x="586" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="626" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="728,90 764,126 728,162 692,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="728" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Readiness</text>
    <text x="728" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Cutover Go</text>
    <line x1="764" y1="126" x2="800" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-tc)"/>
    <text x="782" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 728 90 L 728 60 L 530 60 L 530 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-tc)"/>
    <text x="676" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="728" y1="162" x2="728" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-tc)"/>
    <rect x="688" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="728" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <rect x="802" y="96" width="114" height="60" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
    <text x="859" y="118" text-anchor="middle" fill="#38d9a9" font-size="10.5" font-weight="700">Transition</text>
    <text x="859" y="132" text-anchor="middle" fill="#e2e8f0" font-size="9">W18–W20 Close</text>
    <text x="859" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">Ops &amp; Lessons</text>
  </svg>

## 2. Implementation & Audit Timelines

### Audit Comparison Timeline — Manual Audit Timeline (Days/Weeks)

Source: [audit-comparison-timeline.md](audit-comparison-timeline.md)

<svg viewBox="0 0 960 220" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Timeline 1: Manual Audit Timeline (Days/Weeks)" width="100%" style="width:100%;height:auto;display:block;">
    <defs>
      <linearGradient id="bgGradManual" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#131a2e"/>
        <stop offset="100%" stop-color="#0b1020"/>
      </linearGradient>
      <marker id="arrowRed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/>
      </marker>
    </defs>

    <rect x="0" y="0" width="960" height="220" rx="10" fill="url(#bgGradManual)" stroke="#1e2a4a" stroke-width="1"/>

    <!-- Timeline Axis -->
    <line x1="40" y1="32" x2="920" y2="32" stroke="#253358" stroke-width="2"/>
    <text x="40" y="22" fill="#9fb0d0" font-size="11" font-weight="600">DAY 1</text>
    <text x="275" y="22" fill="#9fb0d0" font-size="11" font-weight="600">DAYS 2–5</text>
    <text x="515" y="22" fill="#9fb0d0" font-size="11" font-weight="600">DAYS 6–10</text>
    <text x="760" y="22" fill="#ffd43b" font-size="11" font-weight="700">WEEKS 2+ (SIGNOFF)</text>

    <!-- Step 1 -->
    <rect x="20" y="48" width="210" height="146" rx="8" fill="#131a2e" stroke="#ff6b6b" stroke-opacity="0.55"/>
    <text x="34" y="72" fill="#4ea1ff" font-size="11" font-weight="700">1. PLATFORM VERSION</text>
    <text x="34" y="92" fill="#ff6b6b" font-size="13" font-weight="700">Manual CLI / Spreadsheet</text>
    <text x="34" y="114" fill="#d0d7e2" font-size="11">• SSH per device (show ver)</text>
    <text x="34" y="132" fill="#d0d7e2" font-size="11">• Copy/paste into Excel</text>
    <text x="34" y="150" fill="#d0d7e2" font-size="11">• Risk of missed hosts</text>
    <text x="34" y="178" fill="#ff6b6b" font-size="11" font-weight="700">Duration: 2–5 Days</text>

    <line x1="230" y1="121" x2="254" y2="121" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arrowRed)"/>

    <!-- Step 2 -->
    <rect x="256" y="48" width="210" height="146" rx="8" fill="#131a2e" stroke="#ff6b6b" stroke-opacity="0.55"/>
    <text x="270" y="72" fill="#4ea1ff" font-size="11" font-weight="700">2. PLATFORM SUPPORT</text>
    <text x="270" y="92" fill="#ff6b6b" font-size="13" font-weight="700">Manual Vendor Portals</text>
    <text x="270" y="114" fill="#d0d7e2" font-size="11">• Lookup PIDs on Cisco/F5</text>
    <text x="270" y="132" fill="#d0d7e2" font-size="11">• Manual EoL/EoS flagging</text>
    <text x="270" y="150" fill="#d0d7e2" font-size="11">• Static point-in-time sheet</text>
    <text x="270" y="178" fill="#ff6b6b" font-size="11" font-weight="700">Duration: 1–3 Days</text>

    <line x1="466" y1="121" x2="490" y2="121" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arrowRed)"/>

    <!-- Step 3 -->
    <rect x="492" y="48" width="210" height="146" rx="8" fill="#131a2e" stroke="#ff6b6b" stroke-opacity="0.55"/>
    <text x="506" y="72" fill="#4ea1ff" font-size="11" font-weight="700">3. PLATFORM DOCS</text>
    <text x="506" y="92" fill="#ff6b6b" font-size="13" font-weight="700">Manual Visio / CMDB</text>
    <text x="506" y="114" fill="#d0d7e2" font-size="11">• Hand-edit Visio &amp; racks</text>
    <text x="506" y="132" fill="#d0d7e2" font-size="11">• Manual CMDB CI updates</text>
    <text x="506" y="150" fill="#d0d7e2" font-size="11">• High drift &amp; broken links</text>
    <text x="506" y="178" fill="#ff6b6b" font-size="11" font-weight="700">Duration: 2–4 Days</text>

    <line x1="702" y1="121" x2="726" y2="121" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arrowRed)"/>

    <!-- Step 4 -->
    <rect x="728" y="48" width="212" height="146" rx="8" fill="#131a2e" stroke="#ffd43b" stroke-opacity="0.7"/>
    <text x="742" y="72" fill="#ffd43b" font-size="11" font-weight="700">4. TESTING &amp; SIGNOFF</text>
    <text x="742" y="92" fill="#ffd43b" font-size="13" font-weight="700">Manual Reconciliation</text>
    <text x="742" y="114" fill="#d0d7e2" font-size="11">• Ad-hoc ping/traceroute</text>
    <text x="742" y="132" fill="#d0d7e2" font-size="11">• Email threads for signoff</text>
    <text x="742" y="150" fill="#d0d7e2" font-size="11">• Project Owner Testing</text>
    <text x="742" y="178" fill="#ff6b6b" font-size="11" font-weight="700">Total: ~1–2+ Weeks</text>
  </svg>

### Audit Comparison Timeline — Automated Audit Timeline (Minutes/Hours)

Source: [audit-comparison-timeline.md](audit-comparison-timeline.md)

<svg viewBox="0 0 960 220" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Timeline 2: Automated Audit Timeline (Minutes/Hours)" width="100%" style="width:100%;height:auto;display:block;">
    <defs>
      <linearGradient id="bgGradAuto" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#131a2e"/>
        <stop offset="100%" stop-color="#0b1020"/>
      </linearGradient>
      <marker id="arrowGreen" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/>
      </marker>
    </defs>

    <rect x="0" y="0" width="960" height="220" rx="10" fill="url(#bgGradAuto)" stroke="#1e2a4a" stroke-width="1"/>

    <!-- Timeline Axis -->
    <line x1="40" y1="32" x2="920" y2="32" stroke="#253358" stroke-width="2"/>
    <text x="40" y="22" fill="#38d9a9" font-size="11" font-weight="600">T+0–5 MIN</text>
    <text x="275" y="22" fill="#38d9a9" font-size="11" font-weight="600">T+5–7 MIN</text>
    <text x="515" y="22" fill="#38d9a9" font-size="11" font-weight="600">T+7–17 MIN</text>
    <text x="760" y="22" fill="#ffd43b" font-size="11" font-weight="700">&lt; 1 HOUR (SIGNOFF)</text>

    <!-- Step 1 -->
    <rect x="20" y="48" width="210" height="146" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-opacity="0.55"/>
    <text x="34" y="72" fill="#4ea1ff" font-size="11" font-weight="700">1. PLATFORM VERSION</text>
    <text x="34" y="92" fill="#38d9a9" font-size="13" font-weight="700">SolarWinds / API Pull</text>
    <text x="34" y="114" fill="#d0d7e2" font-size="11">• Scheduled SWQL / REST pull</text>
    <text x="34" y="132" fill="#d0d7e2" font-size="11">• Normalized JSON/CSV</text>
    <text x="34" y="150" fill="#d0d7e2" font-size="11">• Instant baseline drift check</text>
    <text x="34" y="178" fill="#38d9a9" font-size="11" font-weight="700">Duration: &lt; 5 Minutes</text>

    <line x1="230" y1="121" x2="254" y2="121" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrowGreen)"/>

    <!-- Step 2 -->
    <rect x="256" y="48" width="210" height="146" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-opacity="0.55"/>
    <text x="270" y="72" fill="#4ea1ff" font-size="11" font-weight="700">2. PLATFORM SUPPORT</text>
    <text x="270" y="92" fill="#38d9a9" font-size="13" font-weight="700">Auto EoL/EoS Reconcile</text>
    <text x="270" y="114" fill="#d0d7e2" font-size="11">• Vendor API / EoL feed match</text>
    <text x="270" y="132" fill="#d0d7e2" font-size="11">• Flags EoS &amp; PSIRT/CVEs</text>
    <text x="270" y="150" fill="#d0d7e2" font-size="11">• Continuous risk scoring</text>
    <text x="270" y="178" fill="#38d9a9" font-size="11" font-weight="700">Duration: &lt; 2 Minutes</text>

    <line x1="466" y1="121" x2="490" y2="121" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrowGreen)"/>

    <!-- Step 3 -->
    <rect x="492" y="48" width="210" height="146" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-opacity="0.55"/>
    <text x="506" y="72" fill="#4ea1ff" font-size="11" font-weight="700">3. PLATFORM DOCS</text>
    <text x="506" y="92" fill="#38d9a9" font-size="13" font-weight="700">Automated Docs Pipeline</text>
    <text x="506" y="114" fill="#d0d7e2" font-size="11">• cisco-visio (.vsdx/racks)</text>
    <text x="506" y="132" fill="#d0d7e2" font-size="11">• network-audit-and-inventory</text>
    <text x="506" y="150" fill="#d0d7e2" font-size="11">• check_nav.py link/nav check</text>
    <text x="506" y="178" fill="#38d9a9" font-size="11" font-weight="700">Duration: &lt; 10 Minutes</text>

    <line x1="702" y1="121" x2="726" y2="121" stroke="#38d9a9" stroke-width="2" marker-end="url(#arrowGreen)"/>

    <!-- Step 4 -->
    <rect x="728" y="48" width="212" height="146" rx="8" fill="#131a2e" stroke="#ffd43b" stroke-opacity="0.7"/>
    <text x="742" y="72" fill="#ffd43b" font-size="11" font-weight="700">4. TESTING &amp; SIGNOFF</text>
    <text x="742" y="92" fill="#ffd43b" font-size="13" font-weight="700">Auto Diff &amp; Signoff</text>
    <text x="742" y="114" fill="#d0d7e2" font-size="11">• Pre/post-change diff</text>
    <text x="742" y="132" fill="#d0d7e2" font-size="11">• Structured evidence pack</text>
    <text x="742" y="150" fill="#d0d7e2" font-size="11">• Project Owner Testing</text>
    <text x="742" y="178" fill="#38d9a9" font-size="11" font-weight="700">Total: &lt; 1 Hour</text>
  </svg>

### Citrix VDI Rollout — 4-Week Implementation Timeline

Source: [citrix-vdi.md](citrix-vdi.md)

<svg viewBox="0 0 920 310" role="img" aria-label="4-Week Citrix VDI Implementation Timeline" width="100%" style="width:100%;height:auto;display:block;">
    <rect x="0" y="0" width="920" height="310" rx="8" fill="#131a2e" />
    <!-- Column headers -->
    <text x="235" y="28" fill="#94a3b8" font-size="12" font-weight="700" text-anchor="middle">WEEK 1</text>
    <text x="405" y="28" fill="#94a3b8" font-size="12" font-weight="700" text-anchor="middle">WEEK 2</text>
    <text x="575" y="28" fill="#94a3b8" font-size="12" font-weight="700" text-anchor="middle">WEEK 3</text>
    <text x="745" y="28" fill="#94a3b8" font-size="12" font-weight="700" text-anchor="middle">WEEK 4</text>
    <!-- Vertical grid lines -->
    <line x1="150" y1="40" x2="150" y2="275" stroke="#24314f" stroke-width="1" />
    <line x1="320" y1="40" x2="320" y2="275" stroke="#24314f" stroke-width="1" />
    <line x1="490" y1="40" x2="490" y2="275" stroke="#24314f" stroke-width="1" />
    <line x1="660" y1="40" x2="660" y2="275" stroke="#24314f" stroke-width="1" />
    <line x1="830" y1="40" x2="830" y2="275" stroke="#24314f" stroke-width="1" />
    <!-- Track 1 -->
    <text x="16" y="72" fill="#e2e8f0" font-size="12" font-weight="600">Requirements</text>
    <text x="16" y="88" fill="#94a3b8" font-size="11">&amp; Gate 0</text>
    <rect x="158" y="54" width="154" height="34" rx="6" fill="#4ea1ff" fill-opacity="0.22" stroke="#4ea1ff" stroke-width="1.5" />
    <text x="235" y="75" fill="#e2e8f0" font-size="11" font-weight="600" text-anchor="middle">Scope, App List &amp; Gate 0</text>
    <!-- Track 2 -->
    <text x="16" y="132" fill="#e2e8f0" font-size="12" font-weight="600">Design</text>
    <text x="16" y="148" fill="#94a3b8" font-size="11">Gate 1 / Gate 2</text>
    <rect x="240" y="114" width="242" height="34" rx="6" fill="#4ea1ff" fill-opacity="0.22" stroke="#4ea1ff" stroke-width="1.5" />
    <text x="361" y="135" fill="#e2e8f0" font-size="11" font-weight="600" text-anchor="middle">HLD/LLD, Gate 1 &amp; Gate 2 Prep</text>
    <!-- Track 3 -->
    <text x="16" y="192" fill="#e2e8f0" font-size="12" font-weight="600">Citrix &amp; Net</text>
    <text x="16" y="208" fill="#94a3b8" font-size="11">F5 / FW / Testing</text>
    <rect x="328" y="174" width="236" height="34" rx="6" fill="#38d9a9" fill-opacity="0.22" stroke="#38d9a9" stroke-width="1.5" />
    <text x="446" y="195" fill="#e2e8f0" font-size="11" font-weight="600" text-anchor="middle">StoreFront / VDA + F5 &amp; FW Functional Testing &amp; Validation</text>
    <rect x="570" y="174" width="84" height="34" rx="6" fill="#38d9a9" fill-opacity="0.32" stroke="#38d9a9" stroke-width="1.5" />
    <text x="612" y="195" fill="#e2e8f0" font-size="11" font-weight="600" text-anchor="middle">Testing</text>
    <!-- Track 4 -->
    <text x="16" y="252" fill="#e2e8f0" font-size="12" font-weight="600">Signoff, CAB</text>
    <text x="16" y="268" fill="#94a3b8" font-size="11">&amp; Pilot Cutover</text>
    <rect x="600" y="234" width="118" height="34" rx="6" fill="#ffd43b" fill-opacity="0.22" stroke="#ffd43b" stroke-width="1.5" />
    <text x="659" y="248" fill="#f8fafc" font-size="10" font-weight="600" text-anchor="middle">Project Owner</text>
    <text x="659" y="261" fill="#f8fafc" font-size="10" font-weight="600" text-anchor="middle">Testing Signoff</text>
    <rect x="724" y="234" width="98" height="34" rx="6" fill="#ffd43b" fill-opacity="0.32" stroke="#ffd43b" stroke-width="1.5" />
    <text x="773" y="248" fill="#f8fafc" font-size="10" font-weight="600" text-anchor="middle">Gate 2 CAB &amp;</text>
    <text x="773" y="261" fill="#f8fafc" font-size="10" font-weight="600" text-anchor="middle">Pilot Cutover</text>
    <!-- Footer note -->
    <text x="16" y="296" fill="#ffd43b" font-size="11">Note: Missing F5, Firewall, or Security signoffs at Week 1 kickoff will slip downstream build &amp; cutover dates.</text>
  </svg>

### Data Center Modernization — 12-Week Implementation Timeline / Gantt

Source: [data-center-modernization.md](data-center-modernization.md)

<svg viewBox="0 0 960 270" xmlns="http://www.w3.org/2000/svg" width="100%" style="width:100%;height:auto;display:block;">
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

### Bill of Materials & Procurement — 20-Week Procurement & Delivery Timeline

Source: [procurement-bom.md](procurement-bom.md)

<svg viewBox="0 0 960 220" width="100%" style="width:100%;height:auto;display:block;">
    <text x="16" y="24" fill="#4ea1ff" font-size="14" font-weight="700">20-Week Procurement &amp; Delivery Timeline</text>
    <text x="16" y="42" fill="#94a3b8" font-size="11">BOM Approval · Vendor POs · 8–12 Week Lead Time · Staging &amp; Acceptance</text>
    <line x1="210" y1="62" x2="940" y2="62" stroke="#1e293b" stroke-width="1"/>
    <text x="210" y="56" fill="#94a3b8" font-size="10">W1</text>
    <text x="392" y="56" fill="#94a3b8" font-size="10">W5</text>
    <text x="575" y="56" fill="#94a3b8" font-size="10">W10</text>
    <text x="757" y="56" fill="#94a3b8" font-size="10">W15</text>
    <text x="920" y="56" fill="#94a3b8" font-size="10">W20</text>

    <text x="16" y="88" fill="#e2e8f0" font-size="11.5">1. BOM &amp; LLD Signoff</text>
    <rect x="210" y="72" width="146" height="22" rx="5" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="283" y="87" text-anchor="middle" fill="#4ea1ff" font-size="10" font-weight="700">W1–W4 (G1/G2)</text>

    <text x="16" y="122" fill="#e2e8f0" font-size="11.5">2. POs &amp; Lead Time</text>
    <rect x="356" y="106" width="292" height="22" rx="5" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="502" y="121" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">W4–W12 (8–12w Vendor Lead)</text>

    <text x="16" y="156" fill="#e2e8f0" font-size="11.5">3. Staging &amp; CAB</text>
    <rect x="611" y="140" width="182" height="22" rx="5" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="702" y="155" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">W11–W16 (Burn-in)</text>

    <text x="16" y="190" fill="#e2e8f0" font-size="11.5">4. Cutover &amp; Close</text>
    <rect x="793" y="174" width="147" height="22" rx="5" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="866" y="189" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">W16–W20 (Acceptance)</text>
  </svg>

### Project Timeline — Documentation & Governance Lifecycle Timeline

Source: [project-timeline.md](project-timeline.md)

<svg viewBox="0 0 960 220" width="100%" style="width:100%;height:auto;display:block;">
    <text x="16" y="24" fill="#4ea1ff" font-size="14" font-weight="700">Documentation &amp; Governance Lifecycle Timeline</text>
    <text x="16" y="42" fill="#94a3b8" font-size="11">AIA (W1–W3) · LLD &amp; Procurement (W3–W7) · Build &amp; CAB · Operational Handover</text>
    <line x1="210" y1="62" x2="940" y2="62" stroke="#1e293b" stroke-width="1"/>
    <text x="210" y="56" fill="#94a3b8" font-size="10">W1</text>
    <text x="392" y="56" fill="#94a3b8" font-size="10">W4</text>
    <text x="575" y="56" fill="#94a3b8" font-size="10">W8</text>
    <text x="757" y="56" fill="#94a3b8" font-size="10">W12</text>
    <text x="920" y="56" fill="#94a3b8" font-size="10">W16+</text>

    <text x="16" y="88" fill="#e2e8f0" font-size="11.5">1. Intake &amp; AIA</text>
    <rect x="210" y="72" width="146" height="22" rx="5" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="283" y="87" text-anchor="middle" fill="#4ea1ff" font-size="10" font-weight="700">W1–W3 (Design G1)</text>

    <text x="16" y="122" fill="#e2e8f0" font-size="11.5">2. LLD &amp; BOM</text>
    <rect x="330" y="106" width="210" height="22" rx="5" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="435" y="121" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">W3–W7 (Design G2)</text>

    <text x="16" y="156" fill="#e2e8f0" font-size="11.5">3. Build, Test &amp; CAB</text>
    <rect x="540" y="140" width="240" height="22" rx="5" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="660" y="155" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">W7–W13 (Owner Signoff)</text>

    <text x="16" y="190" fill="#e2e8f0" font-size="11.5">4. Ops Handover</text>
    <rect x="780" y="174" width="160" height="22" rx="5" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="860" y="189" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">W14–W16+ (Acceptance)</text>
  </svg>

### Rack and Stack Implementation — 12-Week Rack & Stack Implementation Timeline

Source: [rack-and-stack.md](rack-and-stack.md)

<svg viewBox="0 0 960 324" width="100%" style="width:100%;height:auto;display:block;">
    <text x="16" y="24" fill="#4ea1ff" font-size="14" font-weight="700">12-Week Rack &amp; Stack Implementation Timeline</text>
    <text x="16" y="42" fill="#94a3b8" font-size="11">Site Assessment · Structured Wiring &amp; Power · Measure Consumption · Final Rack &amp; Stack · NPM Onboarding · Functional Testing &amp; Validation &amp; Handover</text>
    <line x1="210" y1="62" x2="940" y2="62" stroke="#1e293b" stroke-width="1"/>
    <text x="210" y="56" fill="#94a3b8" font-size="10">W1</text>
    <text x="392" y="56" fill="#94a3b8" font-size="10">W3</text>
    <text x="575" y="56" fill="#94a3b8" font-size="10">W6</text>
    <text x="757" y="56" fill="#94a3b8" font-size="10">W9</text>
    <text x="920" y="56" fill="#94a3b8" font-size="10">W12</text>

    <text x="16" y="88" fill="#e2e8f0" font-size="11.5">1. Plan &amp; Design</text>
    <rect x="210" y="72" width="182" height="22" rx="5" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="301" y="87" text-anchor="middle" fill="#4ea1ff" font-size="10" font-weight="700">W1–W3 (AIA &amp; LLD)</text>

    <text x="16" y="122" fill="#e2e8f0" font-size="11.5">2. BOM &amp; Staging</text>
    <rect x="332" y="106" width="182" height="22" rx="5" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.5"/>
    <text x="423" y="121" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">W3–W5 (BOM Gap · Spares / Expedite)</text>

    <text x="16" y="156" fill="#e2e8f0" font-size="11.5">3. Wire &amp; Power</text>
    <rect x="392" y="140" width="183" height="22" rx="5" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="483" y="155" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">W4–W6 (Structured Wiring &amp; PDU First)</text>

    <text x="16" y="190" fill="#e2e8f0" font-size="11.5">4. Measure &amp; Order</text>
    <rect x="514" y="174" width="152" height="22" rx="5" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="590" y="189" text-anchor="middle" fill="#4ea1ff" font-size="9.5" font-weight="700">W6–W7 (Audit · Final Orders)</text>

    <text x="16" y="224" fill="#e2e8f0" font-size="11.5">5. Rack &amp; Power On</text>
    <rect x="636" y="208" width="152" height="22" rx="5" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="712" y="223" text-anchor="middle" fill="#38d9a9" font-size="9.5" font-weight="700">W7–W9 (Place · Power On)</text>

    <text x="16" y="258" fill="#e2e8f0" font-size="11.5">6. Monitoring &amp; NPM</text>
    <rect x="757" y="242" width="122" height="22" rx="5" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="818" y="257" text-anchor="middle" fill="#4ea1ff" font-size="9" font-weight="700">W10–W11 (SolarWinds · CMDB)</text>

    <text x="16" y="292" fill="#e2e8f0" font-size="11.5">7. Test &amp; Handover</text>
    <rect x="818" y="276" width="122" height="22" rx="5" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="879" y="291" text-anchor="middle" fill="#38d9a9" font-size="9" font-weight="700">W11–W12 (L1/L2 · DC Sign-off)</text>
  </svg>

### RFP/RFQ to Handoff — Parallel Delivery Timeline (12-Week Model)

Source: [rfp-to-handoff.md](rfp-to-handoff.md)

<svg viewBox="0 0 1180 460" xmlns="http://www.w3.org/2000/svg" width="100%" style="width:100%;height:auto;display:block;">
    <rect x="0" y="0" width="1180" height="460" rx="10" fill="#0b1020"/>

    <text x="24" y="34" fill="#e6edf7" font-size="18" font-weight="700">RFP/RFQ to Handoff — Parallel Delivery Timeline (12-Week Model)</text>
    <text x="24" y="54" fill="#8b9bb8" font-size="12">Overlapping workstreams accelerate delivery while preserving mandatory governance gates</text>

    <!-- Grid Header -->
    <g transform="translate(260,72)">
      <rect x="0" y="0" width="890" height="28" rx="4" fill="#131a2e"/>
      <!-- 12 weeks: each ~74px -->
      <text x="37" y="18" text-anchor="middle" fill="#b8c4db" font-size="11" font-weight="700">W1</text>
      <text x="111" y="18" text-anchor="middle" fill="#b8c4db" font-size="11" font-weight="700">W2</text>
      <text x="185" y="18" text-anchor="middle" fill="#b8c4db" font-size="11" font-weight="700">W3</text>
      <text x="259" y="18" text-anchor="middle" fill="#b8c4db" font-size="11" font-weight="700">W4</text>
      <text x="333" y="18" text-anchor="middle" fill="#b8c4db" font-size="11" font-weight="700">W5</text>
      <text x="407" y="18" text-anchor="middle" fill="#b8c4db" font-size="11" font-weight="700">W6</text>
      <text x="481" y="18" text-anchor="middle" fill="#b8c4db" font-size="11" font-weight="700">W7</text>
      <text x="555" y="18" text-anchor="middle" fill="#b8c4db" font-size="11" font-weight="700">W8</text>
      <text x="629" y="18" text-anchor="middle" fill="#b8c4db" font-size="11" font-weight="700">W9</text>
      <text x="703" y="18" text-anchor="middle" fill="#b8c4db" font-size="11" font-weight="700">W10</text>
      <text x="777" y="18" text-anchor="middle" fill="#b8c4db" font-size="11" font-weight="700">W11</text>
      <text x="851" y="18" text-anchor="middle" fill="#b8c4db" font-size="11" font-weight="700">W12</text>
    </g>

    <!-- Vertical Grid Lines -->
    <g stroke="#1e2944" stroke-width="1">
      <line x1="334" y1="100" x2="334" y2="430"/>
      <line x1="408" y1="100" x2="408" y2="430"/>
      <line x1="482" y1="100" x2="482" y2="430"/>
      <line x1="556" y1="100" x2="556" y2="430"/>
      <line x1="630" y1="100" x2="630" y2="430"/>
      <line x1="704" y1="100" x2="704" y2="430"/>
      <line x1="778" y1="100" x2="778" y2="430"/>
      <line x1="852" y1="100" x2="852" y2="430"/>
      <line x1="926" y1="100" x2="926" y2="430"/>
      <line x1="1000" y1="100" x2="1000" y2="430"/>
      <line x1="1074" y1="100" x2="1074" y2="430"/>
    </g>

    <!-- Track 1: RFP / RFQ -->
    <text x="24" y="128" fill="#e6edf7" font-size="12" font-weight="700">1. RFP / RFQ</text>
    <rect x="260" y="110" width="148" height="24" rx="5" fill="#4ea1ff" opacity="0.88"/>
    <text x="334" y="126" text-anchor="middle" fill="#0b1020" font-size="11" font-weight="700">W1 – W2</text>

    <!-- Track 2: Requirements -->
    <text x="24" y="168" fill="#e6edf7" font-size="12" font-weight="700">2. Requirements &amp; Gate 0</text>
    <rect x="334" y="150" width="148" height="24" rx="5" fill="#4ea1ff" opacity="0.88"/>
    <text x="408" y="166" text-anchor="middle" fill="#0b1020" font-size="11" font-weight="700">W2 – W3</text>
    <polygon points="482,150 492,162 482,174 472,162" fill="#ffd43b"/>

    <!-- Track 3: AIA (Design Gate 1) -->
    <text x="24" y="208" fill="#e6edf7" font-size="12" font-weight="700">3. AIA (Design Gate 1)</text>
    <rect x="445" y="190" width="148" height="24" rx="5" fill="#38d9a9" opacity="0.85"/>
    <text x="519" y="206" text-anchor="middle" fill="#0b1020" font-size="11" font-weight="700">W3.5 – W5</text>
    <polygon points="593,190 603,202 593,214 583,202" fill="#ffd43b"/>

    <!-- Track 4: LLD (Design Gate 2) -->
    <text x="24" y="248" fill="#e6edf7" font-size="12" font-weight="700">4. LLD (Design Gate 2)</text>
    <rect x="556" y="230" width="185" height="24" rx="5" fill="#38d9a9" opacity="0.85"/>
    <text x="648" y="246" text-anchor="middle" fill="#0b1020" font-size="11" font-weight="700">W5 – W7</text>

    <!-- Track 5: Detailed Docs -->
    <text x="24" y="288" fill="#e6edf7" font-size="12" font-weight="700">5. Detailed Docs</text>
    <rect x="667" y="270" width="148" height="24" rx="5" fill="#4ea1ff" opacity="0.88"/>
    <text x="741" y="286" text-anchor="middle" fill="#0b1020" font-size="11" font-weight="700">W6.5 – W8.5 (As-Built / SOPs)</text>

    <!-- Track 6: Build (Highly Variable) -->
    <text x="24" y="328" fill="#e6edf7" font-size="12" font-weight="700">6. Build (Highly Variable)</text>
    <rect x="704" y="310" width="222" height="24" rx="5" fill="#4ea1ff" opacity="0.65" stroke="#4ea1ff" stroke-width="1.5" stroke-dasharray="4,3"/>
    <text x="815" y="326" text-anchor="middle" fill="#e6edf7" font-size="11" font-weight="700">W7 – W9.5 (Lead Times / Staging / Scope)</text>

    <!-- Track 7: Testing & PO Signoff -->
    <text x="24" y="368" fill="#e6edf7" font-size="12" font-weight="700">7. Testing &amp; PO Signoff</text>
    <rect x="852" y="350" width="185" height="24" rx="5" fill="#ffd43b" opacity="0.9"/>
    <text x="944" y="366" text-anchor="middle" fill="#0b1020" font-size="11" font-weight="700">W9 – W11 (CAB)</text>

    <!-- Track 8: Handoff & Operations -->
    <text x="24" y="408" fill="#e6edf7" font-size="12" font-weight="700">8. Handoff &amp; Operations</text>
    <rect x="1000" y="390" width="150" height="24" rx="5" fill="#38d9a9" opacity="0.92"/>
    <text x="1075" y="406" text-anchor="middle" fill="#0b1020" font-size="11" font-weight="700">W11 – W12</text>
  </svg>

### Project Timeline Chart — 20-Week Milestone Timeline

Source: [timeline-chart.md](timeline-chart.md)

<svg viewBox="0 0 960 220" width="100%" style="width:100%;height:auto;display:block;">
    <text x="16" y="24" fill="#4ea1ff" font-size="14" font-weight="700">Data Center Modernization — 20-Week Milestone Timeline</text>
    <text x="16" y="42" fill="#94a3b8" font-size="11">Govern &amp; Design (W1–W6) · Authorize Change (W7–W8) · Implement &amp; Validate (W9–W16) · Transition (W17–W20)</text>
    <line x1="210" y1="62" x2="940" y2="62" stroke="#1e293b" stroke-width="1"/>
    <text x="210" y="56" fill="#94a3b8" font-size="10">W1</text>
    <text x="392" y="56" fill="#94a3b8" font-size="10">W5</text>
    <text x="575" y="56" fill="#94a3b8" font-size="10">W10</text>
    <text x="757" y="56" fill="#94a3b8" font-size="10">W15</text>
    <text x="920" y="56" fill="#94a3b8" font-size="10">W20</text>

    <text x="16" y="88" fill="#e2e8f0" font-size="11.5">1. Govern &amp; Design</text>
    <rect x="210" y="72" width="219" height="22" rx="5" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="319" y="87" text-anchor="middle" fill="#4ea1ff" font-size="10" font-weight="700">W1–W6 (AIA &amp; LLD)</text>

    <text x="16" y="122" fill="#e2e8f0" font-size="11.5">2. Authorize Change</text>
    <rect x="429" y="106" width="73" height="22" rx="5" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="465" y="121" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">W7–W8</text>

    <text x="16" y="156" fill="#e2e8f0" font-size="11.5">3. Implement &amp; Test</text>
    <rect x="502" y="140" width="292" height="22" rx="5" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="648" y="155" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">W9–W16 (Pilot, Prod &amp; UAT)</text>

    <text x="16" y="190" fill="#e2e8f0" font-size="11.5">4. Transition &amp; Close</text>
    <rect x="794" y="174" width="146" height="22" rx="5" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="867" y="189" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">W17–W20 (Handover)</text>
  </svg>

## 3. Capacity, Resource & Cutover Charts

### Capacity Report — Capacity Escalation Flowchart

Source: [capacity-report.md](capacity-report.md)

<svg viewBox="0 0 960 230" width="100%" style="width:100%;height:auto;display:block;">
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
    <text x="716" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Testing &amp; PO Signoff</text>
    <text x="716" y="188" text-anchor="middle" fill="#94a3b8" font-size="9">Project Owner Testing Signoff</text>

    <rect x="800" y="152" width="150" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="875" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Acceptance / Handover</text>
    <text x="875" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Report &amp; Ops Sign-Off</text>
  </svg>

### Capacity Report — Gates, Choices, Requirement & Design Approvals

Source: [capacity-report.md](capacity-report.md)

<svg viewBox="0 0 1120 340" width="100%" style="width:100%;height:auto;display:block;">
    <defs>
      <marker id="arr-b-cap" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/></marker>
      <marker id="arr-g-cap" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/></marker>
      <marker id="arr-y-cap" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/></marker>
      <marker id="arr-r-cap" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/></marker>
    </defs>

    <!-- Legend -->
    <rect x="12" y="10" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="30" y="20" fill="#94a3b8" font-size="10.5">Stage / Build</text>
    <polygon points="122,10 130,16 122,22 114,16" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="138" y="20" fill="#94a3b8" font-size="10.5">Decision Gate</text>
    <line x1="230" y1="16" x2="252" y2="16" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-cap)"/>
    <text x="258" y="20" fill="#38d9a9" font-size="10.5">Approve</text>
    <line x1="322" y1="16" x2="344" y2="16" stroke="#ffd43b" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-y-cap)"/>
    <text x="350" y="20" fill="#ffd43b" font-size="10.5">Conditional / Rework</text>
    <line x1="472" y1="16" x2="494" y2="16" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arr-r-cap)"/>
    <text x="500" y="20" fill="#ff6b6b" font-size="10.5">Reject / Rollback</text>

    <!-- 1. Requirement Building -->
    <rect x="12" y="95" width="112" height="62" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="68" y="118" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Requirement</text>
    <text x="68" y="133" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Building</text>
    <text x="68" y="148" text-anchor="middle" fill="#94a3b8" font-size="9">Headroom SLAs</text>
    <line x1="124" y1="126" x2="146" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-cap)"/>

    <!-- Gate 0 -->
    <polygon points="188,88 228,126 188,164 148,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="188" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Gate 0</text>
    <text x="188" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">Bus. Case</text>
    <line x1="228" y1="126" x2="262" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-cap)"/>
    <text x="245" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 188 88 L 188 58 L 68 58 L 68 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-cap)"/>
    <text x="128" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Verify Peak Metrics</text>
    <line x1="188" y1="164" x2="188" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-cap)"/>
    <rect x="140" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="188" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Defer Scaling</text>

    <!-- Design Gate 1 (AIA) -->
    <polygon points="304,88 344,126 304,164 264,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="304" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Design G1</text>
    <text x="304" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">AIA Appr.</text>
    <line x1="344" y1="126" x2="378" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-cap)"/>
    <text x="361" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 304 88 L 304 58 L 210 58 L 210 96" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-cap)"/>
    <text x="262" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Adjust Node Pool</text>
    <line x1="304" y1="164" x2="304" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-cap)"/>
    <rect x="256" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="304" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Redesign Tiering</text>

    <!-- Design Gate 2 (LLD) -->
    <polygon points="420,88 460,126 420,164 380,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="420" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Design G2</text>
    <text x="420" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">LLD Appr.</text>
    <line x1="460" y1="126" x2="494" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-cap)"/>
    <text x="477" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 420 88 L 420 58 L 326 58 L 326 96" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-cap)"/>
    <text x="378" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Tune Limits/Arch</text>
    <line x1="420" y1="164" x2="420" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-cap)"/>
    <rect x="372" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="420" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Halt Change</text>

    <!-- Build & Testing -->
    <rect x="496" y="95" width="110" height="62" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="551" y="118" text-anchor="middle" fill="#4ea1ff" font-size="11" font-weight="700">Build &amp; Testing</text>
    <text x="551" y="133" text-anchor="middle" fill="#e2e8f0" font-size="9.5">Scale 2Gi -&gt; 4Gi</text>
    <text x="551" y="147" text-anchor="middle" fill="#94a3b8" font-size="9">Archive &gt;180d</text>
    <line x1="606" y1="126" x2="634" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-cap)"/>

    <!-- Gate 2 (CAB) -->
    <polygon points="676,88 716,126 676,164 636,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="676" y="122" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">Gate 2</text>
    <text x="676" y="135" text-anchor="middle" fill="#e2e8f0" font-size="9">CAB Appr.</text>
    <line x1="716" y1="126" x2="750" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-cap)"/>
    <text x="733" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 676 88 L 676 58 L 551 58 L 551 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-cap)"/>
    <text x="614" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Update Drain Plan</text>
    <line x1="676" y1="164" x2="676" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-cap)"/>
    <rect x="628" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="676" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Cancel Window</text>

    <!-- Project Owner Testing Signoff -->
    <polygon points="792,88 832,126 792,164 752,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="792" y="118" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Project Owner</text>
    <text x="792" y="131" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Testing Signoff</text>
    <line x1="832" y1="126" x2="876" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-cap)"/>
    <text x="854" y="118" text-anchor="middle" fill="#38d9a9" font-size="8.5">Approve</text>
    <path d="M 792 88 L 792 58 L 580 58 L 580 93" fill="none" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-y-cap)"/>
    <text x="735" y="52" text-anchor="middle" fill="#ffd43b" font-size="8.5">Re-Test 40% Tier 1</text>
    <line x1="792" y1="164" x2="792" y2="232" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-cap)"/>
    <rect x="744" y="234" width="96" height="34" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="792" y="255" text-anchor="middle" fill="#ff6b6b" font-size="9.5" font-weight="700">Revert Pod Spec</text>

    <!-- Acceptance -->
    <rect x="878" y="95" width="122" height="62" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
    <text x="939" y="118" text-anchor="middle" fill="#38d9a9" font-size="11" font-weight="700">Acceptance</text>
    <text x="939" y="133" text-anchor="middle" fill="#e2e8f0" font-size="9.5">Headroom Verified</text>
    <text x="939" y="147" text-anchor="middle" fill="#94a3b8" font-size="9">Report &amp; Ops Sign-Off</text>
  </svg>

### Data Center Modernization — Cutover & Rollback Decision Flowchart

Source: [data-center-modernization.md](data-center-modernization.md)

<svg viewBox="0 0 960 230" xmlns="http://www.w3.org/2000/svg" width="100%" style="width:100%;height:auto;display:block;">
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

### Data Center Modernization — Resource & Budget S-Curve / FTE Allocation

Source: [data-center-modernization.md](data-center-modernization.md)

<svg viewBox="0 0 960 270" xmlns="http://www.w3.org/2000/svg" width="100%" style="width:100%;height:auto;display:block;">
  <rect width="960" height="270" rx="10" fill="#0b1020"/>
  <text x="24" y="30" fill="#e2e8f0" font-size="15" font-weight="700">Resource &amp; Budget S-Curve / FTE Allocation</text>
  <text x="24" y="48" fill="#94a3b8" font-size="11">Cumulative Spend ($600K Total) &amp; Peak FTEs across the 4 ITIL 4 Phases</text>

  <!-- Axes -->
  <line x1="80" y1="210" x2="880" y2="210" stroke="#334155" stroke-width="1.5"/>
  <line x1="80" y1="70" x2="80" y2="210" stroke="#334155" stroke-width="1.5"/>
  <line x1="880" y1="70" x2="880" y2="210" stroke="#334155" stroke-width="1.5"/>

  <!-- Y-axis Left: Spend -->
  <g fill="#94a3b8" font-size="10" text-anchor="end">
    <text x="72" y="213">$0</text>
    <text x="72" y="178">$150K</text>
    <text x="72" y="143">$300K</text>
    <text x="72" y="108">$450K</text>
    <text x="72" y="75">$600K</text>
  </g>

  <!-- Y-axis Right: FTE -->
  <g fill="#94a3b8" font-size="10" text-anchor="start">
    <text x="888" y="213">0 FTE</text>
    <text x="888" y="143">3.5 FTE</text>
    <text x="888" y="75">6.5 FTE</text>
  </g>

  <!-- FTE Bars per Phase -->
  <rect x="130" y="145" width="120" height="65" rx="4" fill="#4ea1ff" fill-opacity="0.35" stroke="#4ea1ff" stroke-width="1"/>
  <text x="190" y="182" text-anchor="middle" fill="#e2e8f0" font-size="11" font-weight="600">3.0 FTE</text>

  <rect x="330" y="155" width="120" height="55" rx="4" fill="#4ea1ff" fill-opacity="0.35" stroke="#4ea1ff" stroke-width="1"/>
  <text x="390" y="186" text-anchor="middle" fill="#e2e8f0" font-size="11" font-weight="600">2.5 FTE</text>

  <rect x="530" y="80" width="120" height="130" rx="4" fill="#4ea1ff" fill-opacity="0.45" stroke="#4ea1ff" stroke-width="1.2"/>
  <text x="590" y="148" text-anchor="middle" fill="#e2e8f0" font-size="11" font-weight="700">6.5 FTE (Peak)</text>

  <rect x="730" y="135" width="120" height="75" rx="4" fill="#4ea1ff" fill-opacity="0.35" stroke="#4ea1ff" stroke-width="1"/>
  <text x="790" y="176" text-anchor="middle" fill="#e2e8f0" font-size="11" font-weight="600">3.5 FTE</text>

  <!-- S-Curve Cumulative Spend -->
  <path d="M 80,210 C 200,202 300,185 390,175 C 480,160 540,105 590,95 C 670,80 750,74 850,72" fill="none" stroke="#38d9a9" stroke-width="3"/>
  <circle cx="190" cy="196" r="5" fill="#ffd43b"/>
  <text x="190" y="187" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">$60K</text>
  <circle cx="390" cy="175" r="5" fill="#ffd43b"/>
  <text x="390" y="166" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">$150K</text>
  <circle cx="590" cy="95" r="5" fill="#ffd43b"/>
  <text x="590" y="86" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">$490K</text>
  <circle cx="790" cy="73" r="5" fill="#38d9a9"/>
  <text x="790" y="64" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">$600K</text>

  <!-- Phase Labels -->
  <g fill="#cbd5e1" font-size="11" font-weight="600" text-anchor="middle">
    <text x="190" y="230">Phase 1: Govern &amp; Design</text>
    <text x="390" y="230">Phase 2: Authorize Change</text>
    <text x="590" y="230">Phase 3: Implement &amp; Validate</text>
    <text x="790" y="230">Phase 4: Transition &amp; Improve</text>
  </g>

  <!-- Legend -->
  <rect x="640" y="24" width="12" height="12" rx="2" fill="#4ea1ff" fill-opacity="0.45" stroke="#4ea1ff"/>
  <text x="658" y="34" fill="#cbd5e1" font-size="11">FTE Allocation</text>
  <line x1="755" y1="30" x2="775" y2="30" stroke="#38d9a9" stroke-width="3"/>
  <text x="782" y="34" fill="#cbd5e1" font-size="11">Cumulative Spend</text>
</svg>
