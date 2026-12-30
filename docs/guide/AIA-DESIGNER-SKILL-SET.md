# AIA Designer Skill Set (Gate 1 Readiness)

This guide defines the core competencies, required deliverables, and Gate 1 readiness criteria for the **Architecture Impact Assessment (AIA) Designer** in Phase 1.

---

## Role & Responsibilities
The AIA Designer bridges business requirements and network engineering. They evaluate how a proposed initiative impacts the existing enterprise network, security posture, capacity, and operational model—before detailed engineering or procurement begins.

---

## Core Competencies

### 1. Requirements & Scope Analysis
- Translate business/application requirements (bandwidth, latency, availability SLA, compliance) into network architecture requirements.
- Identify impacted sites, data centers, cloud regions, and WAN/SD-WAN/internet edges.
- Define clear **In-Scope** and **Out-of-Scope** boundaries.

### 2. High-Level Topology & Redundancy Design
- Select appropriate topology archetypes (e.g., Spine-Leaf, Core-Distribution-Access, Hub-and-Spoke SD-WAN, DMZ/ADC tiers).
- Eliminate single points of failure (dual-homed uplinks, FHRP/vPC/StackWise Virtual, HA firewall/F5 pairs, diverse carrier paths).
- Produce clean **High-Level Design (HLD)** diagrams separating logical L3 flows from physical/site boundaries.

### 3. Security & Compliance Alignment
- Map traffic flows across security zones (Internal, DMZ, Partner, Internet, Management/OOB).
- Identify firewall, segmentation (VRF/VLAN/ACL), encryption (IPsec/MACsec/TLS), and zero-trust requirements.
- Flag regulatory or audit impacts (PCI-DSS, HIPAA, SOX) early.

### 4. Capacity, Cost & Risk Assessment
- Estimate port counts, rack units (RU), power/cooling, and WAN/ISP bandwidth growth.
- Develop a Rough Order of Magnitude (ROM) budget for hardware, licensing, and circuits.
- Document architectural risks, assumptions, and dependencies (e.g., long-lead fiber).

---

## Gate 1 Readiness Checklist
Before requesting Gate 1 approval, the AIA Designer must verify:
- [ ] Business & technical requirements are documented and signed off by the sponsor.
- [ ] High-level topology diagram (HLD) is complete and peer-reviewed.
- [ ] Security zone boundaries and compliance impacts are identified.
- [ ] ROM cost, rack/power/circuit estimates, and long-lead items are captured.
- [ ] Key risks, assumptions, and migration strategy (phased vs. big-bang) are documented.
