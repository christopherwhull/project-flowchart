# Mobile App Release Example

This example illustrates an end-to-end mobile application release (new API version and edge routing) across the 4 ITIL phases, with explicit API, TLS, CDN, and F5 BIG-IP checks.

## End-to-End Flowchart

```mermaid
flowchart TD
    A[Phase 1: Initiation & Intake] --> A1[Release Scope & API Endpoints]
    A1 --> A2[Traffic Forecast & TLS Requirements]
    A2 --> B[Phase 2: AIA & LLD]
    B --> B1[CDN Cache & Origin Shield Rules]
    B1 --> B2[F5 BIG-IP Virtual Server, Pool & iRule Design]
    B2 --> B3[TLS 1.3 / Cert & Cipher Suite Validation]
    B3 --> C[Phase 3: Build & CAB]
    C --> C1[Stage F5 VIPs, Health Monitors & WAF Policies]
    C1 --> C2[Synthetic API & TLS Handshake Tests]
    C2 --> C3[CAB Approval & Canary Rollout Plan]
    C3 --> D[Phase 4: Cutover & Validation]
    D --> D1[Canary Traffic Shift via CDN / F5]
    D1 --> D2[Verify API Latency, HTTP 2xx/5xx & TLS]
    D2 --> D3[Full Rollout & Ops Handover]
```

## Release Timeline

```mermaid
gantt
    title Mobile App Release Timeline
    dateFormat  YYYY-MM-DD
    section Phase 1: Initiation
    Scope & TLS Requirements        :p1, 2026-02-02, 2d
    section Phase 2: AIA & LLD
    CDN & F5 BIG-IP Design          :p2, after p1, 4d
    section Phase 3: Build & CAB
    Stage VIPs, Monitors & WAF      :p3a, after p2, 4d
    Synthetic TLS/API & CAB         :p3b, after p3a, 2d
    section Phase 4: Cutover
    Canary 5% -> 25% -> 100%        :p4, after p3b, 3d
```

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
