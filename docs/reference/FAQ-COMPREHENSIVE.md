# Comprehensive FAQ

Frequently asked questions covering ITIL 4 alignment, phase gates, Change Advisory Board (CAB) governance, procurement, and network engineering standards.

---

## Governance & Phase Gates

### Q: Why are there 4 phases and 4 formal gates?
Each phase separates **discovery & architecture (Phase 1)**, **detailed engineering & procurement (Phase 2)**, **staging & readiness (Phase 3)**, and **production cutover & handover (Phase 4)**. Gates prevent downstream rework by ensuring designs, budgets, hardware, and backout plans are validated before committing resources or touching production.

### Q: Can a small or urgent project fast-track through the gates?
Yes. Standard/minor changes may combine Gate 1 and Gate 2 reviews or use pre-approved Standard Change templates, provided the risk assessment, IPAM/VLAN allocation, and backout plan are still documented. Emergency changes follow the ITIL 4 Emergency Change process with post-implementation CAB review.

### Q: What is the difference between Gate 1 (AIA) and Gate 2 (LLD)?
- **Gate 1 (AIA):** Validates *what* we are building and *why* — business requirements, high-level topology, security zones, capacity, and rough order of magnitude (ROM) cost.
- **Gate 2 (LLD):** Validates *exactly how* it will be built — exact IP subnets, VLANs, ASNs, routing policies, F5 VIP/pool/monitor configs, rack/RU elevations, cabling, and BOM.

---

## ITIL 4 & Change Enablement (CAB)

### Q: How does this lifecycle align with ITIL 4?
It maps directly to ITIL 4 practices: **Architecture Management & Service Design** (Phases 1–2), **Release & Deployment Management** (Phase 3), **Change Enablement** (Gate 3 / CAB & Phase 4), and **Continual Improvement** (Phase 4 PIR & Operational Handover). See [ITIL4-SERVICE-LIFECYCLE.md](../reference/ITIL4-SERVICE-LIFECYCLE.md) for details.

### Q: What does CAB require before approving a Phase 4 cutover?
1. Approved Gate 2 LLD and Gate 3 Readiness sign-off.
2. Step-by-step **Implementation Plan** with timestamps and owners.
3. **Pre-change & Post-change Verification** commands and expected outputs.
4. Tested **Backout / Rollback Plan** with a defined **Point of No Return (PONR)**.
5. Confirmed **Maintenance Window** and stakeholder communication plan.

### Q: When is a Change Request classified as Normal vs. Standard vs. Emergency?
- **Standard:** Pre-authorized, low-risk, repeatable (e.g., adding a pre-allocated access VLAN to an existing trunk).
- **Normal:** Requires CAB review and approval (e.g., core switch replacement, firewall migration, BGP policy change).
- **Emergency:** Required immediately to restore a disrupted service or mitigate a critical security vulnerability; requires expedited/ECAB approval.

---

## Procurement & Logistics

### Q: When should hardware and circuits be ordered?
- **Long-lead circuits (fiber/WAN):** Initiate carrier quotes in Phase 1 and place orders immediately after Gate 1/2 approval, as carrier lead times often exceed 60–90 days.
- **Hardware (switches, firewalls, F5, optics):** Order immediately upon Gate 2 (LLD & BOM) approval so equipment arrives in time for Phase 3 bench staging.

### Q: What if hardware arrives DOA or is delayed?
Follow the playbooks in [CONTINGENCY-SCENARIO-PLAYBOOKS.md](../guide/CONTINGENCY-SCENARIO-PLAYBOOKS.md): open a Priority RMA immediately, check cold spares, and evaluate whether a phased cutover or schedule slip is required.

---

## Network Engineering & Operations

### Q: When are IPAM, DNS, and monitoring (SolarWinds/SNMP/Syslog) updated?
- **IPAM & DNS:** Reserved in Phase 2 (LLD) and marked active in Phase 4.
- **Monitoring & CMDB:** Pre-staged in Phase 3 (added to SolarWinds/NetBox/CMDB in maintenance/unmanaged mode) and enabled for alerting during Phase 4 cutover.

### Q: What is required for Phase 4 Operational Handover?
Updated as-built Visio diagrams (L1/L2/L3), final running configs archived, monitoring/alerting verified green, CMDB/IPAM reconciled, and a knowledge transfer (KT) session completed with NOC/Operations.
