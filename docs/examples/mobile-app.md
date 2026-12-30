# Mobile App Release Example

This example illustrates an end-to-end mobile application release (new API version and edge routing) across the 4 ITIL phases, with explicit API, TLS, CDN, and F5 BIG-IP checks.

## End-to-End Flowchart

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;overflow-x:auto;">
  <svg viewBox="0 0 860 150" width="100%" style="max-width:860px;display:block;margin:auto;font-family:Roboto,system-ui,sans-serif;">
    <defs>
      <marker id="arrow-mob" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/>
      </marker>
    </defs>
    <rect x="10" y="25" width="185" height="96" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="102" y="50" text-anchor="middle" fill="#4ea1ff" font-size="13" font-weight="700">1. Initiation &amp; Intake</text>
    <text x="102" y="72" text-anchor="middle" fill="#e2e8f0" font-size="11">API Scope &amp; Peak RPS</text>
    <text x="102" y="90" text-anchor="middle" fill="#94a3b8" font-size="11">TLS 1.2/1.3 Minimums</text>
    <line x1="195" y1="73" x2="225" y2="73" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-mob)"/>

    <rect x="227" y="25" width="185" height="96" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="319" y="50" text-anchor="middle" fill="#4ea1ff" font-size="13" font-weight="700">2. AIA &amp; LLD</text>
    <text x="319" y="72" text-anchor="middle" fill="#e2e8f0" font-size="11">CDN Cache &amp; WAF Rules</text>
    <text x="319" y="90" text-anchor="middle" fill="#94a3b8" font-size="11">F5 VIP, Pool &amp; iRule</text>
    <line x1="412" y1="73" x2="442" y2="73" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-mob)"/>

    <rect x="444" y="25" width="185" height="96" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="536" y="50" text-anchor="middle" fill="#38d9a9" font-size="13" font-weight="700">3. Build &amp; CAB</text>
    <text x="536" y="72" text-anchor="middle" fill="#e2e8f0" font-size="11">Stage VIPs &amp; Monitors</text>
    <text x="536" y="90" text-anchor="middle" fill="#94a3b8" font-size="11">Synthetic TLS &amp; CAB</text>
    <line x1="629" y1="73" x2="659" y2="73" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arrow-mob)"/>

    <rect x="661" y="25" width="185" height="96" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="753" y="50" text-anchor="middle" fill="#38d9a9" font-size="13" font-weight="700">4. Canary &amp; Ops</text>
    <text x="753" y="72" text-anchor="middle" fill="#e2e8f0" font-size="11">Canary 5% -&gt; 100%</text>
    <text x="753" y="90" text-anchor="middle" fill="#94a3b8" font-size="11">Verify p95, 5xx &amp; TLS</text>
  </svg>
</div>

## Release Timeline

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;font-family:Roboto,system-ui,sans-serif;color:#e2e8f0;">
  <div style="font-size:13px;font-weight:700;color:#4ea1ff;margin-bottom:12px;">Mobile App Release Timeline (15 Days)</div>
  <div style="display:grid;grid-template-columns:190px 1fr;gap:10px 14px;align-items:center;font-size:12px;">
    <div>Phase 1: Scope &amp; TLS</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:0%;width:13%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">2d</div></div>
    <div>Phase 2: CDN &amp; F5 Design</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:13%;width:27%;height:100%;background:#4ea1ff;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">4d</div></div>
    <div>Phase 3: Stage &amp; CAB</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:40%;width:40%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">6d</div></div>
    <div>Phase 4: Canary Rollout</div>
    <div style="background:#131a2e;border-radius:6px;height:20px;position:relative;"><div style="position:absolute;left:80%;width:20%;height:100%;background:#38d9a9;border-radius:6px;display:flex;align-items:center;justify-content:center;color:#0b1020;font-weight:700;font-size:11px;">3d</div></div>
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
