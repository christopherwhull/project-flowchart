# Configuration Management (CMDB) Integration

**Purpose:** Maintain an accurate Configuration Management Database (CMDB) throughout the entire project lifecycle—from initial discovery and design through implementation, handover, and post-implementation review.

---

## 1. Overview

A project is not complete until the CMDB reflects the as-built production environment. Inaccurate or stale Configuration Items (CIs) undermine incident triage, change impact analysis, capacity planning, and compliance audits.

**Core Principles:**
- **Single Source of Truth:** Every physical, virtual, and logical asset introduced or modified by a project must be registered in the CMDB.
- **Phase-Gated Updates:** CMDB updates are tied to governance gates—no gate is considered passed without its corresponding CMDB deliverable.
- **Baseline & Auditability:** All CI state transitions (`Planned` → `In Build` → `In Test` → `In Production` → `Retired`) must be linked to an approved Request for Change (RFC) or project ticket.

---

## 2. CMDB Updates by Project Phase

| Phase | Gate | CMDB Action | CI Lifecycle State | Owner |
| :--- | :--- | :--- | :--- | :--- |
| **1. Initiation & Discovery** | Gate 0 (Business Case) | Identify existing CIs in scope; flag legacy CIs slated for retirement; create placeholder project scope record. | `Existing` / `Planned` | Project Manager / Lead Architect |
| **2. Architecture & Design (AIA)** | Design Gate 1 (AIA Approval) | Register proposed high-level CIs (sites, clusters, core services, VLANs/VRFs) and preliminary service-to-CI mappings. | `Planned` | Solution Architect |
| **3. Low-Level Design (LLD)** | Design Gate 2 (LLD Approval) | Populate detailed CI attributes (hostnames, IPs, serials/models TBD, rack/U-slot, port mappings, dependencies). | `Planned` | Network / Systems Engineer |
| **4. Build & Test** | Readiness Gate | Update CIs with actual hardware serial numbers, MAC addresses, firmware/OS versions, and test environment links. | `In Build` → `In Test` | Implementation Engineer |
| **5. Change & Implementation** | Gate 2 (CAB) & Cutover | Link CIs to approved RFC; transition cutover CIs to production; mark decommissioned CIs as `Pending Retirement` / `Retired`. | `In Production` / `Retired` | Change Owner / Engineer |
| **6. Operational Handover & PIR** | Acceptance & PIR | Verify 100% reconciliation between live discovery/monitoring and CMDB; transfer CI ownership to Operations. | `In Production` (Verified) | Operations Lead / CMDB Admin |

---

## 3. Configuration Item (CI) Identification

### 3.1 What Qualifies as a CI?
Any component that must be managed to deliver an IT service and whose failure or change impacts service availability:
- **Hardware:** Routers, switches, firewalls, load balancers (e.g., F5 BIG-IP), wireless controllers/APs, servers, storage arrays, UPS/PDUs.
- **Virtual & Cloud:** VMs, containers/clusters, virtual firewalls, cloud VPCs/VNets, load-balancer VIPs/pools.
- **Network & Logical:** Subnets/CIDRs, VLANs, VRFs, BGP ASNs, DNS zones/records, TLS certificates, VPN tunnels.
- **Software & Services:** Operating systems, firmware baselines, applications, databases, monitoring agents.
- **Facilities / Physical:** Data centers, MDF/IDF closets, racks, patch panels, circuit IDs (ISP/WAN).

### 3.2 Mandatory CI Attributes
Every CI record must include:
- **CI Name / Hostname:** Follows enterprise naming convention (e.g., `nyc-core-sw01`).
- **CI Class / Type:** Hardware, Virtual, Network, Application, Circuit, etc.
- **Unique Identifier:** Serial number, asset tag, UUID, or circuit ID.
- **Environment:** `Production`, `Staging`, `Test/QA`, `Lab`, or `DR`.
- **Lifecycle Status:** `Planned`, `In Build`, `In Test`, `In Production`, `Maintenance`, `Retired`.
- **Location:** Site/building, room/closet, rack, and U-position (if physical).
- **Management IP / FQDN:** Primary management endpoint.
- **Owner & Support Group:** Business owner, technical owner, and L2/L3 support queue.
- **Criticality / Tier:** `Tier 1 (Mission Critical)`, `Tier 2 (Business Important)`, `Tier 3 (Standard)`.

---

## 4. Relationships and Dependencies

A CI without relationships is an isolated inventory row. Documenting dependencies enables accurate blast-radius analysis.

### 4.1 Standard Relationship Types
| Relationship | Meaning | Example |
| :--- | :--- | :--- |
| `Runs On` / `Hosted On` | Logical/software component depends on underlying compute/platform | `App-Server-VM01` `Runs On` `ESXi-Host-04` |
| `Connected To` | Physical or L2/L3 network adjacency | `Access-SW01:Gi1/0/48` `Connected To` `Core-SW01:Te1/1/1` |
| `Depends On` | Service or component requires another to function | `Citrix-VDI-Service` `Depends On` `F5-LTM-VIP01` |
| `Provides` / `Supports` | Infrastructure CI delivers a business or IT service | `WAN-Circuit-ATT-123` `Supports` `Branch-04-Connectivity` |
| `Redundant With` / `Failover Pair` | HA/cluster peer relationship | `FW-Primary` `Failover Pair` `FW-Secondary` |
| `Replaced By` | Tracks lifecycle succession during upgrades | `Old-Core-SW01` `Replaced By` `New-Core-SW01` |

### 4.2 Dependency Mapping Checklist
- [ ] Upstream power and physical rack/closet documented
- [ ] Upstream/downstream network interfaces and circuit IDs linked
- [ ] HA/failover peers and VIP/pool memberships mapped
- [ ] Dependent business applications and services linked
- [ ] Monitoring/alerting targets (SolarWinds, SIEM, syslog) associated

---

## 5. Change Impact Analysis

Before submitting an RFC to the Change Advisory Board (CAB), use the CMDB dependency graph to perform impact analysis:

1. **Identify Target CIs:** List all CIs being added, modified, or retired.
2. **Trace Downstream Dependencies:** Walk 2–3 hops down the dependency tree to identify affected applications, sites, and user groups.
3. **Check Redundancy & SPOFs:** Verify whether failover pairs or alternate paths absorb the change without downtime, or if a maintenance window is required.
4. **Assess Concurrent Changes:** Query the CMDB/change calendar for other RFCs touching the same CIs or shared dependencies during the proposed window.
5. **Assign Impact & Risk Level:**
   - **Low:** Redundant path available; zero user-facing impact expected.
   - **Medium:** Brief failover or degraded redundancy; limited user group affected.
   - **High:** Single point of failure, core infrastructure, or multi-site impact; requires full CAB approval and tested rollback.

---

## 6. Audit Trail & Reconciliation Requirements

- **RFC Linkage:** Every production CI creation, modification, or retirement must reference an approved RFC number and change window timestamp.
- **Pre/Post Snapshots:** Capture baseline CI configuration/state before cutover and verify post-change state immediately after validation.
- **Automated Discovery Reconciliation:** Run automated discovery (e.g., SolarWinds Orion, Nmap, cloud APIs) within 5 business days of cutover to confirm no shadow CIs, IP conflicts, or missing attributes exist.
- **Retention:** Maintain historical CI records and change logs for a minimum of **7 years** (or per organizational compliance/SOX/PCI-DSS requirements) even after a CI is marked `Retired`.
