# Mobile App Release Example

This example illustrates an end-to-end mobile application release (new API version and edge routing) across the 4 ITIL phases, with explicit API, TLS, CDN, and F5 BIG-IP checks.

## End-to-End Flowchart

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;overflow-x:auto;">
  <svg viewBox="0 0 960 230" width="100%" style="max-width:960px;display:block;margin:auto;font-family:Roboto,system-ui,sans-serif;">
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
    <text x="677" y="42" text-anchor="middle" fill="#38d9a9" font-size="12" font-weight="700">4. Build &amp; Change</text>
    <text x="677" y="62" text-anchor="middle" fill="#e2e8f0" font-size="10.5">Stage VIPs &amp; Monitors</text>
    <text x="677" y="79" text-anchor="middle" fill="#94a3b8" font-size="10.5">Synthetic TLS &amp; CAB</text>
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
    <text x="716" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Readiness Gate</text>
    <text x="716" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Stage TLS &amp; Monitors</text>

    <rect x="800" y="152" width="150" height="46" rx="6" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="875" y="172" text-anchor="middle" fill="#ffd43b" font-size="10.5" font-weight="700">Acceptance / Handover</text>
    <text x="875" y="188" text-anchor="middle" fill="#94a3b8" font-size="9.5">Dashboards to Ops</text>
  </svg>
</div>

## Release Timeline

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;font-family:Roboto,system-ui,sans-serif;color:#e2e8f0;">
  <div style="font-size:13px;font-weight:700;color:#4ea1ff;margin-bottom:12px;">Mobile App Release Timeline (15 Days)</div>
  <div style="display:grid;grid-template-columns:210px 1fr;gap:10px 14px;align-items:center;font-size:12px;">
    <div>1. Requirement Building (RPS/NFRs)</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:0%;width:13%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">2d</div></div>
    <div>2. AIA &amp; LLD (CDN &amp; F5 Design)</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:13%;width:27%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">4d</div></div>
    <div>3. Stage &amp; CAB</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:40%;width:40%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">6d</div></div>
    <div>4. Canary Rollout &amp; Handover</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:80%;width:20%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">3d</div></div>
  </div>
  <div style="margin-top:12px;padding-top:10px;border-top:1px solid #1e293b;font-size:11px;color:#ffd43b;">
    <strong>Governance Gates:</strong> Gate 0: Business Case &rarr; Design Gate 1: AIA &rarr; Design Gate 2: LLD &rarr; Gate 2: CAB &rarr; Readiness Gate &rarr; Acceptance / Handover
  </div>
</div>

## Phase Breakdown

### 1. Initiation & Intake
- **Inputs:** New mobile API endpoints (`/v2/...`), expected peak RPS, mobile client OS/TLS minimums, and app-store release schedule.
- **Gate:** Confirm whether existing F5 VIPs and CDN distributions can be reused or if new hostnames/certificates are required.

### 2. Design & Planning (AIA / LLD)
- **CDN Layer:** Define cache-control headers, origin failover, and WAF rate-limiting rules for mobile API paths.
- **F5 BIG-IP Layer:** Design LTM Virtual Server, SNAT/AutoMap capacity, TCP profiles (`tcp-wan-optimized` client-side, `tcp-lan-optimized` server-side), and HTTP/2 or gRPC handling.
- **TLS & API:** Verify leaf + intermediate certificate chain, SNI matching, and TLS 1.2/1.3 cipher suites compatible with target iOS/Android versions.

### 3. Build & Change (CAB)
- **Build:** Deploy staged F5 pool members, custom HTTP health monitors (verifying actual API health response, not just TCP open), and WAF policies in non-prod.
- **Pre-Checks:** Run `openssl s_client` / `curl` against staged VIPs to confirm certificate chain, ALPN, and expected API status codes.
- **Gate:** CAB approval with canary/blue-green rollback criteria (instant pool/ratio revert).

### 4. Cutover & Validation
- **Cutover:** Enable canary traffic (e.g., 5% -> 25% -> 100%) via CDN origin weighting or F5 traffic-splitting iRule.
- **Validation:** Monitor F5 pool member health, SNAT port utilization, CDN cache hit ratio, TLS handshake error rates, and mobile API p95 latency / 5xx rates.
- **Closure:** Lock in production configuration, archive pre/post-change snapshots, and hand over monitoring dashboards to Operations.
