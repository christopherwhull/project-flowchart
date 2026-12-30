# Manual Audit vs. Automated Audit Timeline

Side-by-side operational timeline comparing traditional **manual** network & platform audits against an **automated** audit pipeline across four core phases: **Platform Version**, **Platform Support (EoL/EoS)**, **Platform Documentation**, and **Testing & Project Owner Testing Signoff**.

<div class="audit-timeline-wrap" style="background:#0b1020;border:1px solid #1e2a4a;border-radius:12px;padding:20px;margin:16px 0;font-family:Roboto,system-ui,-apple-system,sans-serif;color:#e6edf3;">
  <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-bottom:14px;">
    <div>
      <div style="font-size:18px;font-weight:700;color:#4ea1ff;letter-spacing:0.2px;">Manual Audit vs. Automated Audit Timeline</div>
      <div style="font-size:12px;color:#9fb0d0;margin-top:2px;">4-Phase Comparison: Platform Version · Support (EoL/EoS) · Documentation · Testing &amp; Signoff</div>
    </div>
    <div style="display:flex;gap:14px;font-size:12px;align-items:center;">
      <span style="display:inline-flex;align-items:center;gap:6px;"><span style="width:10px;height:10px;border-radius:2px;background:#ff6b6b;display:inline-block;"></span>Manual Audit (Days–Weeks)</span>
      <span style="display:inline-flex;align-items:center;gap:6px;"><span style="width:10px;height:10px;border-radius:2px;background:#38d9a9;display:inline-block;"></span>Automated Pipeline (Minutes–Hours)</span>
      <span style="display:inline-flex;align-items:center;gap:6px;"><span style="width:10px;height:10px;border-radius:2px;background:#ffd43b;display:inline-block;"></span>Gate / Signoff</span>
    </div>
  </div>

  <svg viewBox="0 0 960 520" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Manual Audit vs Automated Audit Timeline">
    <defs>
      <linearGradient id="bgGrad" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#131a2e"/>
        <stop offset="100%" stop-color="#0b1020"/>
      </linearGradient>
    </defs>

    <!-- Background -->
    <rect x="0" y="0" width="960" height="520" rx="10" fill="url(#bgGrad)" stroke="#1e2a4a" stroke-width="1"/>

    <!-- Column Headers -->
    <rect x="16" y="14" width="210" height="34" rx="6" fill="#0b1020" stroke="#253358"/>
    <text x="121" y="36" text-anchor="middle" fill="#4ea1ff" font-size="13" font-weight="700">AUDIT PHASE</text>

    <rect x="238" y="14" width="346" height="34" rx="6" fill="#23141b" stroke="#ff6b6b" stroke-opacity="0.5"/>
    <text x="411" y="36" text-anchor="middle" fill="#ff6b6b" font-size="13" font-weight="700">MANUAL AUDIT WORKFLOW</text>

    <rect x="596" y="14" width="348" height="34" rx="6" fill="#102521" stroke="#38d9a9" stroke-opacity="0.5"/>
    <text x="770" y="36" text-anchor="middle" fill="#38d9a9" font-size="13" font-weight="700">AUTOMATED PIPELINE WORKFLOW</text>

    <!-- Phase 1: Platform Version -->
    <rect x="16" y="62" width="210" height="96" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-opacity="0.45"/>
    <text x="30" y="88" fill="#4ea1ff" font-size="13" font-weight="700">1. Platform Version</text>
    <text x="30" y="108" fill="#9fb0d0" font-size="11">OS / IOS-XE / NX-OS /</text>
    <text x="30" y="124" fill="#9fb0d0" font-size="11">BIG-IP TMOS &amp; firmware</text>
    <text x="30" y="144" fill="#ffd43b" font-size="11" font-weight="600">Baseline Inventory</text>

    <rect x="238" y="62" width="346" height="96" rx="8" fill="#181526" stroke="#ff6b6b" stroke-opacity="0.45"/>
    <text x="252" y="86" fill="#ff6b6b" font-size="12" font-weight="700">Manual CLI &amp; Spreadsheet Collection</text>
    <text x="252" y="105" fill="#d0d7e2" font-size="11">• SSH into each device; run show version / tmsh</text>
    <text x="252" y="122" fill="#d0d7e2" font-size="11">• Copy/paste into Excel; high risk of stale or</text>
    <text x="252" y="138" fill="#d0d7e2" font-size="11">  missed hosts (2–5 days across large fleets)</text>

    <rect x="596" y="62" width="348" height="96" rx="8" fill="#102027" stroke="#38d9a9" stroke-opacity="0.45"/>
    <text x="610" y="86" fill="#38d9a9" font-size="12" font-weight="700">Automated SolarWinds / API / Inventory Pull</text>
    <text x="610" y="105" fill="#d0d7e2" font-size="11">• Scheduled SWQL / REST API / Netmiko pull</text>
    <text x="610" y="122" fill="#d0d7e2" font-size="11">• Normalized JSON/CSV snapshot with timestamps</text>
    <text x="610" y="138" fill="#d0d7e2" font-size="11">• Instant drift detection vs. golden baseline (&lt; 5 min)</text>

    <!-- Phase 2: Platform Support (EoL/EoS) -->
    <rect x="16" y="172" width="210" height="96" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-opacity="0.45"/>
    <text x="30" y="198" fill="#4ea1ff" font-size="13" font-weight="700">2. Platform Support</text>
    <text x="30" y="216" fill="#9fb0d0" font-size="11">End-of-Life (EoL) &amp;</text>
    <text x="30" y="232" fill="#9fb0d0" font-size="11">End-of-Support (EoS)</text>
    <text x="30" y="252" fill="#ffd43b" font-size="11" font-weight="600">Lifecycle Risk Check</text>

    <rect x="238" y="172" width="346" height="96" rx="8" fill="#181526" stroke="#ff6b6b" stroke-opacity="0.45"/>
    <text x="252" y="196" fill="#ff6b6b" font-size="12" font-weight="700">Manual Vendor Portal Lookups</text>
    <text x="252" y="215" fill="#d0d7e2" font-size="11">• Cross-check PIDs/serials on Cisco &amp; F5 portals</text>
    <text x="252" y="232" fill="#d0d7e2" font-size="11">• Manually flag EoL/EoS dates &amp; PSIRT advisories</text>
    <text x="252" y="248" fill="#d0d7e2" font-size="11">• Point-in-time snapshot; quickly outdated (1–3 days)</text>

    <rect x="596" y="172" width="348" height="96" rx="8" fill="#102027" stroke="#38d9a9" stroke-opacity="0.45"/>
    <text x="610" y="196" fill="#38d9a9" font-size="12" font-weight="700">Automated EoL/EoS Reconciliation</text>
    <text x="610" y="215" fill="#d0d7e2" font-size="11">• Automated vendor API / EoL feed matching</text>
    <text x="610" y="232" fill="#d0d7e2" font-size="11">• Flags hardware/software nearing EoS &amp; CVEs</text>
    <text x="610" y="248" fill="#d0d7e2" font-size="11">• Continuous compliance scoring &amp; alerts (&lt; 2 min)</text>

    <!-- Phase 3: Platform Documentation -->
    <rect x="16" y="282" width="210" height="96" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-opacity="0.45"/>
    <text x="30" y="308" fill="#4ea1ff" font-size="13" font-weight="700">3. Platform Docs</text>
    <text x="30" y="326" fill="#9fb0d0" font-size="11">Topologies, Racks, CMDB</text>
    <text x="30" y="342" fill="#9fb0d0" font-size="11">&amp; Navigation Integrity</text>
    <text x="30" y="362" fill="#ffd43b" font-size="11" font-weight="600">Source-of-Truth Sync</text>

    <rect x="238" y="282" width="346" height="96" rx="8" fill="#181526" stroke="#ff6b6b" stroke-opacity="0.45"/>
    <text x="252" y="306" fill="#ff6b6b" font-size="12" font-weight="700">Manual Visio &amp; CMDB Updates</text>
    <text x="252" y="325" fill="#d0d7e2" font-size="11">• Hand-edit Visio diagrams &amp; rack elevations</text>
    <text x="252" y="342" fill="#d0d7e2" font-size="11">• Manual CMDB CI updates; broken links/drift</text>
    <text x="252" y="358" fill="#d0d7e2" font-size="11">• High labor overhead; lags behind changes (2–4 days)</text>

    <rect x="596" y="282" width="348" height="96" rx="8" fill="#102027" stroke="#38d9a9" stroke-opacity="0.45"/>
    <text x="610" y="306" fill="#38d9a9" font-size="12" font-weight="700">cisco-visio / network-audit-and-inventory / check_nav.py</text>
    <text x="610" y="325" fill="#d0d7e2" font-size="11">• Auto-generate .vsdx topologies &amp; rack elevations</text>
    <text x="610" y="342" fill="#d0d7e2" font-size="11">• Reconcile CMDB vs. live inventory automatically</text>
    <text x="610" y="358" fill="#d0d7e2" font-size="11">• Validate docs &amp; nav with check_nav.py (&lt; 10 min)</text>

    <!-- Phase 4: Testing & Project Owner Testing Signoff -->
    <rect x="16" y="392" width="210" height="106" rx="8" fill="#131a2e" stroke="#ffd43b" stroke-opacity="0.65"/>
    <text x="30" y="418" fill="#ffd43b" font-size="13" font-weight="700">4. Testing &amp; Signoff</text>
    <text x="30" y="436" fill="#9fb0d0" font-size="11">Validation, Evidence &amp;</text>
    <text x="30" y="452" fill="#9fb0d0" font-size="11">Project Owner Testing</text>
    <text x="30" y="468" fill="#9fb0d0" font-size="11">Signoff Gate</text>
    <text x="30" y="486" fill="#ffd43b" font-size="11" font-weight="600">CAB / Release Gate</text>

    <rect x="238" y="392" width="346" height="106" rx="8" fill="#181526" stroke="#ff6b6b" stroke-opacity="0.45"/>
    <text x="252" y="416" fill="#ff6b6b" font-size="12" font-weight="700">Manual Test &amp; Email Signoff</text>
    <text x="252" y="435" fill="#d0d7e2" font-size="11">• Ad-hoc ping/traceroute &amp; manual screenshots</text>
    <text x="252" y="452" fill="#d0d7e2" font-size="11">• Email threads chasing Project Owner signoff</text>
    <text x="252" y="468" fill="#d0d7e2" font-size="11">• Total Manual Cycle: ~1–2+ Weeks</text>

    <rect x="596" y="392" width="348" height="106" rx="8" fill="#102027" stroke="#38d9a9" stroke-opacity="0.45"/>
    <text x="610" y="416" fill="#38d9a9" font-size="12" font-weight="700">Automated Validation &amp; Owner Signoff</text>
    <text x="610" y="435" fill="#d0d7e2" font-size="11">• Automated pre/post-change diff &amp; health checks</text>
    <text x="610" y="452" fill="#d0d7e2" font-size="11">• Structured evidence pack for Project Owner signoff</text>
    <text x="610" y="468" fill="#38d9a9" font-size="11" font-weight="700">• Total Automated Cycle: &lt; 1 Hour (Repeatable)</text>
  </svg>
</div>

## Phase Breakdown

| Phase | Manual Audit | Automated Audit Pipeline |
| :--- | :--- | :--- |
| **1. Platform Version** | Manual SSH/CLI `show version` &amp; spreadsheet entry | Automated SolarWinds SWQL / API / inventory pull |
| **2. Platform Support (EoL/EoS)** | Manual vendor portal lookups per PID/serial | Automated EoL/EoS reconciliation &amp; advisory matching |
| **3. Platform Documentation** | Manual Visio &amp; CMDB updates | `cisco-visio` + `network-audit-and-inventory` + `check_nav.py` |
| **4. Testing &amp; Project Owner Testing Signoff** | Ad-hoc checks &amp; email-based signoff | Automated pre/post-change diff + structured owner signoff gate |
