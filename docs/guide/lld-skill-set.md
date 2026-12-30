# Low-Level Design (LLD) Skill Set

The Low-Level Design (LLD) phase translates approved High-Level Design (HLD) architecture into exact, build-ready engineering specifications, device-level configurations, and physical/logical diagrams.

## Core Competencies

- **Layer 1 / Physical Design:**
  - Rack elevations (front/rear RU placement), power budgets (watts, BTU/hr, A/B feed redundancy), and airflow/cooling alignment.
  - Transceiver selection (SFP/SFP+/QSFP28/QSFP-DD), fiber type (SMF/MMF), polarity, and patch-panel/structured cabling schedules.
- **Layer 2 / Switching & Campus/DC Fabric:**
  - VLAN IDs, names, SVIs, trunking/native VLANs, STP/RSTP/MST root bridge placement, and port-security/802.1X profiles.
  - Multi-chassis link aggregation (vPC, StackWise Virtual, MLAG) with peer-link, peer-keepalive, and orphan-port rules.
- **Layer 3 / Routing & Addressing:**
  - IPv4/IPv6 subnetting, VLSM, summarization boundaries, and IPAM/PTR reservation.
  - IGP (OSPF areas, stub/NSSA, timers) and BGP (ASNs, iBGP/eBGP, route reflectors, communities, local-pref, MED, BFD) design.
  - FHRP (HSRP/VRRP/GLBP) active/standby alignment with STP root and interface hardening (`no ip redirects`, `no ip proxy-arp`).
- **Security, Load Balancing & QoS:**
  - Firewall zone/policy matrices, NAT/PAT rules, and NSPM application dictionary alignment.
  - Load balancer (F5 BIG-IP LTM) virtual servers, pools, health monitors, SNAT/AutoMap sizing, and TCP/TLS profiles.
  - QoS classification/marking (DSCP/CoS), queuing/LLQ, and MTU/MSS clamping.
- **Diagramming & Documentation:**
  - Separate L1, L2, and L3 (or clearly bounded Combined L2/3) Visio diagrams with consistent naming, port labels, and legends.

## Key Deliverables

1. **LLD Document** (word/markdown spec covering scope, assumptions, IP/VLAN/VRF tables, routing/security policies, and failure-domain analysis).
2. **Bill of Materials (BOM)** with exact SKUs, optics, cables, power cords, and licensing.
3. **Visio Topology & Rack Elevation Diagrams** (`.vsdx` + exported PDF/PNG).
4. **Port & Cable Matrix** (source/destination device, interface, media, VLAN/IP, cable ID).
5. **Configuration Templates / Golden Configs** ready for staging and deployment.

## LLD Review & Sign-Off Checklist

- [ ] All HLD requirements and non-functional SLAs (availability, throughput, latency) are satisfied.
- [ ] Zero IP, VLAN, ASN, or VRF collisions with existing production networks.
- [ ] Single points of failure (SPOFs) eliminated or explicitly documented and accepted.
- [ ] Management/OOB, NTP, Syslog, SNMP/telemetry, TACACS+/RADIUS, and AAA are specified.
- [ ] Peer review completed by Engineering, Security, and Operations before hardware procurement or change execution.
