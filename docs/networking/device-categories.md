# Device Categories

Enterprise networks are built from distinct functional device categories. Selecting the right platform for each layer prevents over-provisioning, avoids feature gaps, and simplifies Day-2 operations.

---

## 1. Switching (Access, Distribution, Core & Data Center)

| Sub-Category | Role & Placement | Key Requirements | Typical Platforms |
| :--- | :--- | :--- | :--- |
| **Campus Access** | Connects endpoints, APs, IP phones, IoT | PoE+/UPOE (30W–90W), 1G/2.5G/5G mGig, 802.1X/MAB, storm control | Cisco Catalyst 9200/9300, Juniper EX, Arista 720XP |
| **Campus Distribution / Core** | Aggregates access closets, L3 routing boundary | 10G/25G/40G/100G uplinks, StackWise Virtual / vPC / MC-LAG, redundant PSUs | Cisco Catalyst 9500/9600, Arista 7280R/7500, Juniper EX4650/QFX |
| **Data Center Leaf / Spine** | High-density server TOR & non-blocking fabric | 25G/100G/400G, EVPN/VXLAN, deep buffers (storage/RoCE) vs. cut-through | Arista 7050X/7060X/7280R, Cisco Nexus 9300/9500, Juniper QFX |

---

## 2. Routing (WAN Edge, Core & SD-WAN)

| Sub-Category | Role & Placement | Key Requirements | Typical Platforms |
| :--- | :--- | :--- | :--- |
| **Enterprise WAN / Internet Edge** | BGP peering, full/partial Internet tables, MPLS | High-scale FIB/RIB, BFD, route-maps/policies, crypto/IPsec throughput | Cisco Catalyst 8300/8500, ASR 1000, Juniper MX, Arista 7280R |
| **SD-WAN Edge** | Multi-transport branch connectivity (MPLS + Broadband + LTE/5G) | Application-aware routing, zero-touch provisioning (ZTP), IPsec | Cisco Catalyst SD-WAN (vEdge/cEdge), Fortinet FortiGate, Palo Alto Prisma |
| **Service Provider / Core** | High-capacity MPLS/SR-MPLS backbone | 100G/400G+, Segment Routing, L3VPN/EVPN, redundant route processors | Cisco ASR 9000 / 8000, Juniper MX / PTX |

---

## 3. Load Balancing & Application Delivery (ADC)

- **Role:** Distributes client traffic across backend server pools, terminates TLS/SSL, performs health monitoring, and provides L7 traffic steering.
- **Key Requirements:**
  - Hardware or virtual SSL/TLS offload (ECC/RSA)
  - Granular health monitors (HTTP/HTTPS/TCP/custom send-receive strings)
  - Persistence (cookie, source-IP) and SNAT/AutoMap management
  - High Availability (active/standby or active/active) with sub-second failover
- **Typical Platforms:** F5 BIG-IP (iSeries/rSeries/VE), HAProxy Enterprise, NGINX Plus, Citrix NetScaler.

---

## 4. Firewalls & Network Security (NGFW)

- **Role:** Enforces L3–L7 security policy, NAT, site-to-site/remote-access VPN, and threat inspection at perimeter, DMZ, and internal segmentation boundaries.
- **Key Requirements:**
  - Stateful inspection + App-ID / IPS / URL filtering / Malware sandboxing
  - Threat-inspected throughput (always size by *Threat Prevention* throughput, not raw firewall throughput)
  - Centralized management (Panorama, FortiManager, FMC)
  - Redundant HA pairs (Active/Passive or Active/Active) with stateful session sync
- **Typical Platforms:** Palo Alto PA-Series, Fortinet FortiGate, Cisco Firepower (FTD), Check Point Quantum.

---

## 5. Wireless (Access Points & Controllers)

- **Role:** Provides Wi-Fi 6 / 6E / 7 client access across offices, warehouses, and campuses.
- **Key Requirements:**
  - 2.4 GHz, 5 GHz, and 6 GHz (Wi-Fi 6E/7) radio support
  - Cloud-managed vs. on-prem controller architecture
  - PoE+ / UPOE power budget planning on access switches
  - RF design (site survey, channel width, transmit power, roaming 802.11k/v/r)
- **Typical Platforms:** Cisco Catalyst 9100 / Meraki MR, Juniper Mist APs, Aruba AP-600/700 series.

---

## 6. Out-of-Band (OOB) Management

- **Role:** Provides independent, resilient console and management-plane access when the production network is down or misconfigured.
- **Key Requirements:**
  - Serial console servers (RS-232 / RJ45) for switches, routers, firewalls, and PDUs
  - Cellular (LTE/5G) failover uplink completely isolated from production WAN
  - Dedicated management VRF/VLAN with strict ACLs and MFA/jump-host access
- **Typical Platforms:** Opengear (OM/IM/CM series), Perle IOLAN, Lantronix SLC.
