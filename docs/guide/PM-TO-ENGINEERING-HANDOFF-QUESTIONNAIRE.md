# PM-to-Engineering Handoff Questionnaire (Answered Example)

> **Purpose:** This document provides a **typical, real-world answered questionnaire** handed off from Program Management (PM) to Network/Infrastructure Engineering across the four ITIL/project phases. It intentionally focuses on the **unwritten operational realities** that rarely make it into formal specifications, BoMs, or High-Level Designs (HLDs)—but routinely stall deployments if left unasked.

---

## Phase 1: Initiation & Business Case

| # | Question | Typical PM / Facilities / Procurement Answer | Engineering Action / Risk Note |
| :--- | :--- | :--- | :--- |
| **1.1** | **Actual PDU / Breaker Capacity vs. Spec:** The BoM lists 2× 4.8 kW devices. What is the *actual* available amperage on the target A/B PDUs, and are the circuits already landed? | "Rack B12 has 2× 30A 208V whips (A/B), currently at 62% utilization on A and 58% on B. We have ~2.2 kW headroom per side before hitting the 80% NEC derating limit—**do not** exceed 4.4 kW total." | **Risk:** Cannot land 4.8 kW without tripping breaker derating or losing N+1 redundancy. Request a second 30A whip pair or split across Racks B12/B13. |
| **1.2** | **Physical RU Space & Depth:** Are the target U-positions actually empty, or occupied by "temporary" decommissioned gear? | "U18–U23 are listed as free in DCIM, but Facilities confirmed an old decommissioned SAN shelf is still bolted in U20–U22. Also, the rear door has only 2.5 inches of clearance for cable management." | **Action:** Schedule Facilities de-rack of U20–U22 *before* staging; specify right-angle C13/C19 power cords and shallow-depth brackets. |
| **1.3** | **Transceiver & Fiber Lead Times:** Are optics (QSFP28/SFP28) and patch cables included in the main hardware PO, or procured separately? | "Chassis arrives in 3 weeks, but Cisco-branded 100G-LR4 optics are on a 9-week backorder. Procurement approved third-party coded optics (FS.com) for non-core links, but core/WAN requires OEM." | **Action:** Order OEM optics immediately or re-allocate spares from DC2; verify `service unsupported-transceiver` / TAC support policy. |
| **1.4** | **Fiber Polarity & Connector Type:** Is the existing structured cabling between MDF and Rack B12 single-mode (OS2) or multimode (OM3/OM4), and what is the polarity (Type A/B)? | "OM4 MPO-12 trunks are Type B, but the new leaf switches use LC duplex. We have no MPO-to-LC breakout cassettes in stock." | **Action:** Add 2× Type-B MPO-to-LC cassettes and OM4 LC-LC patch cords to the BoM now. |
| **1.5** | **Freeze Windows & Blackout Dates:** Are there any upcoming financial, retail, or regulatory change freezes that overlap with the target delivery date? | "Yes—Q4 retail freeze starts November 15 at 00:01 EST through January 4. Only P1/Break-Fix changes are permitted." | **Action:** Pull cutover forward to November 8 or defer to January 11; lock CAB submission 3 weeks prior. |

---

## Phase 2: Architecture & Design (AIA & LLD)

| # | Question | Typical PM / App / Security Answer | Engineering Action / Risk Note |
| :--- | :--- | :--- | :--- |
| **2.1** | **Out-of-Band (OOB) & Console Access:** How will Engineering reach the new gear if the in-band data plane goes down during bring-up? | "Opengear console server `oob-dc1-b12` has 4 free RJ45 serial ports (Ports 17–20), and there is a dedicated OOB management VLAN (VLAN 99, `10.99.12.0/24`) with a local DHCP/TFTP jumpbox." | **Action:** Reserve Ports 17–20 in NetBox/IPAM and pre-stage rollover cables; verify TACACS+ fallback to local break-glass credentials. |
| **2.2** | **SNAT / Firewall Statefulness:** Will traffic traverse asymmetric paths or stateful firewalls/LBs that require SNAT or connection-table alignment? | "Yes—the F5 BIG-IP sits in one-arm mode on VLAN 210. Backend servers use the core switch as their default gateway, so SNAT AutoMap is required on the VIPs unless we move the gateway to the F5." | **Action:** Enable SNAT AutoMap (or dedicated SNAT pool if >64k concurrent connections per VIP) and document `X-Forwarded-For` header insertion for app logging. |
| **2.3** | **DNS TTLs & Certificate Ownership:** Who owns the public/internal DNS records and TLS certificates, and what is the current TTL? | "Internal DNS is Infoblox (NetOps); external DNS is Cloudflare (SecOps). Current A-record TTL is 3600s (1 hour). Wildcard TLS cert `*.corp.example.com` expires in 45 days and is owned by PKI Team." | **Action:** Lower DNS TTL to 60s at least 48 hours before cutover; request renewed cert from PKI Team now so we don't cut over onto an expiring cert. |
| **2.4** | **IPAM / VLAN / VRF Conflicts:** Are the proposed subnets and VLAN IDs genuinely free across *all* interconnected switches and VRFs? | "VLAN 412 (`10.42.12.0/24`) was free in Core-A, but we found it's still active on two legacy access switches in Building 3 for a decommissioned badge system." | **Action:** Re-assign to VLAN 418 (`10.42.18.0/24`) or purge legacy VLAN 412 before trunking. |
| **2.5** | **MTU & Jumbo Frames:** Do any replication, storage, or overlay (VXLAN/IPsec) flows require MTU > 1500? | "Storage replication (vSAN) requires 9000 MTU end-to-end; IPsec VPN tunnel to AWS requires 1400 MSS clamping." | **Action:** Configure `mtu 9216` on all fabric/storage interfaces and `ip tcp adjust-mss 1360` on VPN tunnel interfaces. |

---

## Phase 3: Build, Staging & Change Authorization

| # | Question | Typical PM / QA / Change Mgmt Answer | Engineering Action / Risk Note |
| :--- | :--- | :--- | :--- |
| **3.1** | **Staging & Burn-In:** Where will devices be unboxed, racked, patched, and burned in before production cutover? | "Devices will be staged in the DC1 Build Cage for 72 hours. Power-on self-test, code upgrade to golden image (NX-OS 10.3(4a)), and 24-hour optic DOM soak are required." | **Action:** Verify golden image MD5/SHA256, stage configs via ZTP/Ansible, and log DOM TX/RX optical levels before moving to production rack. |
| **3.2** | **CAB Lead Time & Change Classification:** Is this a Standard, Normal, or Emergency change, and when is the CAB cutoff? | "Normal Change. CAB meets Tuesdays at 10:00 AM; peer review and backout plan must be attached in ServiceNow by Friday 17:00." | **Action:** Submit CRQ by Thursday EOD with pre-check, implementation, validation, and backout steps. |
| **3.3** | **Rollback Time-to-Live (TTL):** What is the hard "point of no return" during the maintenance window? | "Maintenance window is 00:00–04:00 EST. If validation fails by 02:30 EST, we **must** trigger rollback so services are restored before 03:30 EST." | **Action:** Pre-stage rollback configs (`configure replace` / `rollback 0` / old patch cables tagged and coiled, not cut) so backout takes <20 minutes. |
| **3.4** | **Physical Labeling & Asset Tagging:** Who applies asset tags and Brady cable labels before handoff? | "Facilities applies asset tags at receiving; Engineering applies wrap-around Brady labels (`SRC-DEV:PORT -> DST-DEV:PORT`) on both ends of every patch." | **Action:** Include label templates in the LLD package; update CMDB/rack elevation diagram immediately after physical install. |

---

## Phase 4: Cutover, Validation & Operations Handover

| # | Question | Typical PM / NOC / Ops Answer | Engineering Action / Risk Note |
| :--- | :--- | :--- | :--- |
| **4.1** | **Day-2 On-Call & Alerting Ownership:** Who receives PagerDuty/SolarWinds alerts at 03:00 AM after cutover? | "NOC Tier 1 gets initial SNMP/syslog alerts; Network Engineering Tier 3 is on-call for the 14-day hypercare period, then hands off to NetOps Run." | **Action:** Verify SolarWinds/SNMPv3 polling, syslog forwarding, and NetFlow/IPFIX export are green *before* closing the CRQ. |
| **4.2** | **Post-Cutover Soak & Decommission:** When can legacy hardware be powered off and decommissioned? | "Legacy gear must remain powered on (ports shut, not wiped) for a 7-day soak period. Decommission CRQ is scheduled for Day +14." | **Action:** Document `shutdown` on legacy interfaces with description `DECOM-CRQ12345-SOAK`; schedule physical de-rack only after Day +7 sign-off. |
| **4.3** | **As-Built Documentation & CMDB:** What artifacts are required to close the project? | "Updated Visio L1/L2/L3 & Rack Elevation diagrams, final running-configs backed up to Oxidized/RANCID, IPAM/NetBox updated, and a 30-minute KT session with NetOps." | **Action:** Commit as-built Visio `.vsdx` + PNGs to the repo, verify RANCID/Oxidized backup success, and run the KT session. |
