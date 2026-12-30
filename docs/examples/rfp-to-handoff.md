# RFP/RFQ to Handoff Governance Flow

End-to-end ITIL 4-aligned project governance lifecycle from **RFP/RFQ** through **Requirements**, **Gate 0**, **AIA (Design Gate 1)**, **LLD (Design Gate 2)**, **Detailed Documentation & Build**, **Testing & Project Owner Testing Signoff**, **Gate 2 (CAB)**, **Readiness Gate**, and **Handoff & Operations**.

---

## 1. Gated Governance Flowchart

<div style="background:#0b1020;border:1px solid #26314d;border-radius:12px;padding:16px;margin:16px 0;">
  <svg viewBox="0 0 1180 640" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:Roboto,Segoe UI,Arial,sans-serif;display:block;">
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
</div>

---

## 2. Parallel Delivery Timeline / Gantt

<div style="background:#0b1020;border:1px solid #26314d;border-radius:12px;padding:16px;margin:16px 0;">
  <svg viewBox="0 0 1180 460" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:Roboto,Segoe UI,Arial,sans-serif;display:block;">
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
</div>
