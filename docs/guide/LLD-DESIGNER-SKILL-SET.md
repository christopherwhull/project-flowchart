# LLD Designer Skill Set (Gate 2 Readiness)

This guide defines the core competencies, technical specifications, and Gate 2 readiness criteria for the **Low-Level Design (LLD) Designer** in Phase 2.

---

## Role & Responsibilities
The LLD Designer translates the Gate 1-approved Architecture Impact Assessment (AIA) into an exact, build-ready engineering specification. Every IP address, VLAN, routing policy, F5 VIP, rack unit, and cable must be deterministic so Phase 3 staging can execute without guesswork.

---

## Core Competencies

### 1. IPAM, VLAN & Layer 2 Design
- Allocate and reserve IPv4/IPv6 subnets in IPAM; define gateway IPs, DHCP scopes, and HSRP/VRRP/GLBP virtual IPs.
- Assign VLAN IDs, names, STP root/priorities, vPC/MLAG domain IDs, and trunk allowed-VLAN lists.
- Specify LACP port-channels, MTU (e.g., 1500 vs. 9000/9216 jumbo), and storm-control/BPDU guard policies.

### 2. Layer 3 Routing & Traffic Engineering
- Define OSPF areas, router IDs, authentication, and passive interfaces.
- Define BGP ASNs, eBGP/iBGP peers, route-reflector hierarchies, and traffic-engineering attributes (Local-Pref, AS-Path prepend, MED, communities).
- Specify VRF-Lite/MPLS/VXLAN segmentation and route-leaking policies.

### 3. F5 BIG-IP / ADC & Firewall Specifications
- **F5 LTM:** Document Virtual Servers (VIPs), pools, members, health monitors (send/receive strings), SNAT/AutoMap, persistence, and TCP/SSL profiles.
- **Firewalls:** Document zone-to-zone security policies, NAT rules, routing, and HA failover interfaces.

### 4. Physical Layer, Rack Elevations & BOM
- Produce exact **L1/L2/L3 Visio diagrams** and **front/rear rack elevations** (RU placement, power A+B feeds, airflow).
- Create port-to-port cabling matrices (transceiver types: SFP+/QSFP28/SR/LR, fiber polarity, patch panel IDs).
- Finalize the exact **Bill of Materials (BOM)** with SKUs, quantities, optics, cables, and support/licensing tiers.

---

## Gate 2 Readiness Checklist
Before requesting Gate 2 approval, the LLD Designer must verify:
- [ ] All IP subnets, VLANs, and DNS records are reserved in IPAM.
- [ ] Routing (OSPF/BGP), switching (vPC/STP), firewall, and F5 specs are complete and peer-reviewed.
- [ ] L1/L2/L3 diagrams, rack elevations, and cabling matrices are finalized.
- [ ] Exact BOM (hardware, optics, licensing, smartnet) is validated and ready for procurement.
- [ ] Draft **Method of Procedure (MOP)** and **Backout Plan** outline are included for Phase 3 refinement.
