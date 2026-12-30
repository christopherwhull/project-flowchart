# Guest Portal & ISP Failover Configuration Guide

**Purpose:** Integration guide for deploying guest wireless/wired portal services alongside resilient dual-ISP failover architectures.

---

## 1. Guest Portal Requirements Questionnaire

Complete this questionnaire with business, security, and legal stakeholders during the **Design (AIA/LLD)** phase before selecting or configuring a captive portal solution.

| Category | Key Questions |
| :--- | :--- |
| **Authentication & Access** | Click-through AUP only, SMS/email self-registration, sponsor-approved, or voucher-based? |
| **Session & Bandwidth** | What is the session timeout (e.g., 4h, 8h, 24h)? Are per-client bandwidth caps (e.g., 10–25 Mbps) required? |
| **Branding & Legal** | Custom logo/CSS needed? Has Legal approved the Acceptable Use Policy (AUP) and privacy notice? |
| **Isolation & Security** | Is guest traffic strictly isolated to an isolated VLAN/VRF with no RFC1918 internal access? |
| **Content Filtering** | Is DNS-level filtering (e.g., Umbrella, NextDNS) required for guest egress? |
| **Logging & Compliance** | What session/NAT logs must be retained, and for how long? |

---

## 2. ISP Selection Criteria

When provisioning primary and secondary (failover) circuits for a branch or campus, evaluate ISPs against the following criteria:

- **Physical & Carrier Diversity:**
  - Secondary ISP must use a **different carrier** and ideally a **different physical entry path** (conduit/demarc) to avoid single-point-of-failure fiber cuts.
- **Circuit Type & SLA:**
  - Primary: Dedicated Fiber (DIA) with ≥ 99.9% uptime SLA and symmetric bandwidth.
  - Secondary: Broadband Fiber, Coax/Cable, or 5G/LTE Cellular (for rapid deployment or locations lacking diverse wired carriers).
- **Static IP & BGP/SD-WAN Support:**
  - Confirm static IPv4/IPv6 allocation if hosting VPNs or public-facing services; verify whether ISP allows custom DNS/NTP or blocks specific ports.
- **Lead Time & Installation:**
  - Factor in 30–90+ day lead times for fiber construction vs. 5–10 days for coax/5G.

---

## 3. Failover Testing Scenarios

Validate ISP failover and guest portal continuity during **Readiness / Acceptance Testing** before site go-live:

1. **Hard Link Failure (Primary Unplug):**
   - Disconnect primary WAN interface on firewall/SD-WAN appliance.
   - **Expected Result:** Traffic fails over to secondary ISP within SLA target (< 5–15 seconds for SD-WAN/BFD; < 30–60 seconds for standard IP SLA). Active guest sessions re-establish cleanly.
2. **Soft / Brownout Failure (Packet Loss / High Latency):**
   - Simulate 5–10% packet loss or > 200 ms latency on primary WAN (or block upstream ICMP/HTTP probe).
   - **Expected Result:** Health-check SLA triggers failover to secondary ISP without requiring a physical link-down event.
3. **Failback / Preemption Test:**
   - Restore primary WAN circuit.
   - **Expected Result:** Traffic gracefully returns to primary ISP after hold-down timer expires, without dropping active guest portal sessions.
4. **Guest Portal Reachability During Failover:**
   - Connect a test client to the Guest SSID while operating on the secondary ISP.
   - **Expected Result:** Captive portal redirect, AUP acceptance, and internet egress succeed normally over the backup circuit.

---

## 4. ROI Analysis Framework

Use this framework to justify dual-ISP and managed guest portal investments to leadership:

$$\text{Annual Downtime Cost} = (\text{Hourly Revenue Loss} + \text{Idle Staff Cost}) \times \text{Expected Outage Hours/Year}$$

- **Cost Inputs:**
  - Secondary ISP monthly recurring cost (MRC) + installation/NRC.
  - Guest portal licensing / management overhead.
- **Benefit / Risk Reduction:**
  - Avoided POS/transaction outages, cloud-app disruption, and customer/guest dissatisfaction.
  - **Payback Period:** $\frac{\text{Annualized Failover Cost}}{\text{Avoided Outage Cost per Year}}$. If a single 4-hour outage costs more than 12 months of backup ISP service, dual-ISP failover has immediate positive ROI.

---

## 5. Vendor Comparison Matrix

| Criterion | Carrier A (Dedicated Fiber) | Carrier B (Business Broadband/Coax) | Carrier C (5G/LTE Wireless) |
| :--- | :--- | :--- | :--- |
| **Typical Bandwidth** | 100 Mbps – 10 Gbps (Symmetric) | 100 Mbps – 1 Gbps (Asymmetric) | 50 – 300 Mbps (Variable) |
| **Uptime SLA** | 99.9% – 99.99% | Best Effort / 99.5% | Best Effort / 99.5% |
| **Install Lead Time** | 30–90+ days | 7–14 days | 1–5 days |
| **Path Diversity** | High (if separate conduit) | Medium (often shared poles/trench) | High (independent RF path) |
| **Best Use Case** | Primary WAN for medium/large sites | Cost-effective secondary WAN | Rapid turn-up / tertiary backup |
