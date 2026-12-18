# Design Approval Gates: AIA (High-Level) & LLD (Detailed Design)

## Critical Two-Phase Process

**This is a MANDATORY two-gate approval process that must be completed BEFORE any implementation work begins.**

```
Requirements → AIA Design Request → GATE 1 APPROVAL → LLD Design Request → GATE 2 APPROVAL → Implementation
                (High-Level)        (Stakeholders)   (Detailed)          (All Teams)
```

---

## Purpose

The Design Approval Gates ensure that:
1. **Gate 1 (AIA):** All stakeholders agree on the HIGH-LEVEL technical approach and architecture
2. **Gate 2 (LLD):** All teams agree on the DETAILED components, configurations, and implementation plan
3. Resource requirements and timeline are realistic (with contingency)
4. Risk has been identified and mitigated at each level
5. Success criteria are measurable and testable
6. Each gate prevents moving forward until proper design depth is achieved

---

## GATE 1: High-Level Design (AIA - Application Integration Architecture)

### Phase 1A: Request for High-Level Design (RFD-AIA)

**Executive Summary**
- Project name and code
- Business driver / problem statement
- Desired outcomes and success criteria
- Timeline and budget constraints (high-level estimate)
- Key stakeholders and decision-makers

**High-Level Requirements**
- Scope of work (what's included, what's excluded)
- Architecture type (infrastructure, application, cloud migration, etc.)
- **High-level performance targets** (reference [Performance Targets](./project-performance-targets.md))
- Security and compliance requirements (high-level)
- Integration requirements with existing systems (which systems, data flow needs)
- Geographic distribution / data residency requirements

**Integration Landscape**
- Which applications/systems need to communicate?
- What are the primary data flows?
- How many environments needed? (dev, stg, prod, geographic regions)
- Multi-platform needs? (on-prem, cloud, hybrid)

**Assumptions & Constraints**
- Known vendor/technology constraints
- Regulatory or compliance constraints (high-level)
- Timeline constraints (hard deadlines)
- Budget constraints (order of magnitude)
- Access restrictions (high security zones, air-gapped networks)

**Requested AIA Deliverables**
- High-level architecture diagram (layered view, not component-level)
- Integration strategy and data flows (block diagram)
- Redundancy and failover strategy (high-level)
- Security model (zones, boundaries, access patterns)
- Rough estimates (not detailed BOM): server count, network capacity, timeline phases
- Major risk items and mitigation approach
- Recommendation for LLD scope (what needs detailed design?)

**Approval Sign-off Section**
- Project Lead (signature + date)
- Business Sponsor (signature + date)
- Technical Architecture Lead (signature + date)

---

### Phase 1B: High-Level Design Response (AIA Design)

**High-Level Architecture Design**
- Architecture diagram (layered: presentation, application, data, network layers)
- Integration architecture (block diagram showing data flows)
- System interconnections (which systems talk to which)
- Geographic distribution strategy (single site, multi-site, regions)
- Failover and redundancy strategy (high-level: active-backup, active-active, N+1)
- Security architecture (zones, boundaries, access patterns)
- Reference to [Performance Targets](./project-performance-targets.md) for SLA approach

**Rough Capacity Estimates**
- Estimated number of servers/appliances (order of magnitude)
- Estimated network capacity (Mbps/Gbps range)
- Estimated storage (TB range)
- Peak user count / concurrent sessions (from requirements)
- Not detailed BOM - just order-of-magnitude estimates

**Integration Validation**
- Which applications are covered by this architecture?
- Data flow patterns identified
- Integration points between systems
- Multi-platform requirements (on-prem/cloud/hybrid) addressed
- Geographic or compliance concerns addressed

**Risk Assessment (High-Level)**
- Major architectural risks (vendor lock-in, single points of failure, scalability, security)
- Mitigation approach for each risk
- Major unknowns or areas needing detailed design

**Timeline Estimate**
- Overall project phases (AIA → LLD → Procurement → Implementation → Testing)
- Rough estimates (weeks/months, not detailed schedule)
- Reference to [Procurement & Deployment Delays](../../../Procurement-Deployment-Delays.md) for timeline factors

**Recommendation for LLD Scope**
- Which components need detailed design?
- Which components can use standard templates or existing designs?
- Suggested sequencing for LLD work

**Approval Sign-off Section (GATE 1)**
- Architecture Lead (signature + date)
- Project Lead (signature + date)
- Business Sponsor (signature + date)
- Technical Steering Committee chair (signature + date)

---

## GATE 1 DECISION: APPROVE HIGH-LEVEL DESIGN

**Gate 1 Approval Criteria:**
✓ Architecture aligns with business requirements  
✓ Integration landscape is clearly understood  
✓ Redundancy/failover strategy is appropriate for SLA targets  
✓ Security model addresses compliance requirements  
✓ Rough capacity estimates are realistic  
✓ All major risk items have mitigation strategies  
✓ Timeline/budget estimate is reasonable for chosen architecture  
✓ All stakeholders understand and agree with approach  

**Gate 1 Decision:**
- ✅ **APPROVED** → Proceed to Detailed Design (LLD Phase)
- ❌ **REJECTED** → Revise AIA and resubmit
- ⚠️ **APPROVED WITH CONDITIONS** → Proceed with specific architectural assumptions documented

---

## GATE 2: Detailed Design (LLD - Low Level Design)

### Phase 2A: Request for Detailed Design (RFD-LLD)

**Detailed Requirements (Based on Approved AIA)**
- Specific performance targets by tier (reference [Performance Targets](./project-performance-targets.md))
- Specific security requirements and compliance mandates
- Detailed integration requirements (IP ranges, protocols, data volumes)
- Geographic and data residency requirements
- Specific SLA requirements (uptime, response time, recovery time)

**Component Specifications Needed**
- Specific hardware models, OS versions, software versions
- Network topology (IP addressing, routing, switching)
- Configuration parameters for each component
- Redundancy implementation details (failover procedures, health checks)
- Security implementation (firewalls, access control, encryption)
- Monitoring and alerting strategy

**Requested LLD Deliverables**
- Detailed component design (network diagram with IPs, hostnames, models)
- Bill of Materials (BOM) with specific models and costs
- Detailed resource and timeline plan
- Testing procedures and acceptance criteria (reference [Load Testing Scenarios](./project-performance-targets.md#load-testing-scenarios))
- Disaster recovery and failover testing procedures (reference [DR Testing](./project-performance-targets.md#disaster-recovery-testing))
- Rollback strategy and procedures
- Configuration templates or playbooks

**Approval Sign-off Section**
- Project Lead (signature + date)
- Infrastructure Manager (signature + date)

---

### Phase 2B: Detailed Design Response (LLD Design)

**Detailed Component Design**
- Network diagram with specific IPs, hostnames, models
- Detailed component design (network diagram with IP ranges, hostnames, specific models)
- Failover and redundancy strategy (detailed procedures)
- Security architecture (access control lists, encryption, monitoring)
- Configuration details for each component type
- Reference to [Infrastructure Tier Configuration](../../../TIER_CONFIGURATION_GUIDE.md) for specific configs

**Bill of Materials (BOM)**
- Hardware: specific model, quantity, cost per unit, total cost
- Software: licenses, support contracts, annual maintenance costs
- Network: circuits, ISP contracts, failover provider contracts
- Professional services: design hours, implementation hours, testing hours
- **Total Project Cost (with 10-15% contingency)**

**Detailed Resource Plan**
- Personnel required by role, skills level, and hours
- Contractor / vendor resources and schedules
- Internal team responsibilities and time commitment
- Detailed timeline for each phase:
  - Procurement & delivery
  - Lab setup & validation
  - Staged deployment (dev → stg → prod)
  - Cutover & validation
  - Optimization & handoff
- Reference: [Procurement & Deployment Delays](../../../Procurement-Deployment-Delays.md) for timeline management

**Comprehensive Risk Assessment**
- Identified risks (technical, schedule, budget, resource, compliance)
- Probability and impact rating for each
- Mitigation strategies
- Escalation path and decision-makers if risks materialize
- Contingency budget for risk mitigation

**Success Criteria & Metrics**
- Performance metrics (response time targets, uptime targets, throughput)
- Functional acceptance tests (what must work)
- Security validation requirements
- Load testing requirements with specific scenarios (reference [Load Testing Scenarios](./project-performance-targets.md#load-testing-scenarios))
- DR testing requirements with procedures (reference [DR Testing](./project-performance-targets.md#disaster-recovery-testing))

**Testing Strategy**
- Lab testing procedures and success criteria
- Staged deployment testing (dev, stg, prod)
- Performance testing scenarios (from [Load Testing](./project-performance-targets.md))
- Disaster recovery test procedures (from [DR Testing](./project-performance-targets.md))
- User acceptance testing (UAT) criteria and sign-off process
- Load testing procedures (reference [Load Testing Scenarios](./project-performance-targets.md#load-testing-scenarios))

**Implementation Plan**
- Phase 1: Procurement & staging
- Phase 2: Lab setup & component validation
- Phase 3: Staged deployment (dev → stg → prod)
- Phase 4: Cutover & production validation
- Phase 5: Optimization & performance tuning
- Phase 6: Handoff to operations
- Timeline with realistic contingency buffer

**Rollback Strategy**
- Pre-implementation baseline (backups, snapshots, golden images)
- Rollback decision criteria (what triggers rollback?)
- Rollback procedures by phase (how to roll back each step)
- Recovery time objective (RTO) for rollback
- Estimated rollback duration by scenario
- Testing rollback procedure in lab

**Approval Sign-off Section (GATE 2)**
- Design Lead (signature + date)
- Project Lead (signature + date)
- Infrastructure Manager (signature + date)
- Security / Compliance Officer (signature + date)
- Business Sponsor (signature + date)
- Procurement Manager (signature + date)

---

## GATE 2 DECISION: APPROVE DETAILED DESIGN

**Gate 2 Approval Criteria:**
✓ Detailed design aligns with approved AIA  
✓ All components specified with models and configurations  
✓ BOM is complete with realistic costs  
✓ Resource plan is detailed and achievable  
✓ Timeline includes adequate testing (minimum 20% of implementation time)  
✓ Budget includes contingency (minimum 10-15%)  
✓ All identified risks have mitigation strategies  
✓ Testing procedures cover all critical scenarios (load testing, DR testing)  
✓ Rollback procedures are documented and testable  
✓ All stakeholders and approvers have signed off  

**Gate 2 Decision:**
- ✅ **APPROVED** → Proceed to Procurement & Implementation
- ❌ **REJECTED** → Revise LLD and resubmit
- ⚠️ **APPROVED WITH CONDITIONS** → Proceed with specific conditions / risk mitigation plans documented

---

## Two-Gate Sequencing

```
REQUIREMENTS PHASE
↓
Request for High-Level Design (AIA)
↓
GATE 1: HIGH-LEVEL DESIGN APPROVAL
├─ ✅ APPROVED → Proceed to Detailed Design
├─ ❌ REJECTED → Revise AIA
└─ ⚠️ CONDITIONAL → Proceed with documented conditions
↓
Request for Detailed Design (LLD)
↓
GATE 2: DETAILED DESIGN APPROVAL
├─ ✅ APPROVED → Proceed to Procurement & Implementation
├─ ❌ REJECTED → Revise LLD
└─ ⚠️ CONDITIONAL → Proceed with documented conditions
↓
PROCUREMENT & IMPLEMENTATION PHASE
```

---

## Critical Violations (Auto-Reject)

### GATE 1 (AIA - High-Level Design) Auto-Reject Criteria

**Gate 1 will be AUTOMATICALLY REJECTED if:**

1. **Missing High-Level Architecture Information:**
   - No architecture diagram provided (must show layers: presentation, application, data, network)
   - No integration strategy documented (which systems, data flows)
   - No redundancy/failover strategy outlined (even at high level)
   - No security model described (zones, boundaries)

2. **Unclear Scope:**
   - Business requirements not clearly stated
   - Stakeholders not identified or not engaged
   - Integration landscape not defined (which systems must talk?)
   - Assumptions and constraints not documented

3. **Missing Approvals:**
   - Project Lead has not signed
   - Business Sponsor has not signed
   - Technical Architecture Lead has not signed

4. **Unmitigated Critical Risks:**
   - Known critical risks with no mitigation approach
   - No discussion of compliance/security concerns
   - Vendor lock-in or single vendor dependency not addressed

---

### GATE 2 (LLD - Detailed Design) Auto-Reject Criteria

**Gate 2 will be AUTOMATICALLY REJECTED if:**

1. **Missing Critical Detailed Information:**
   - No detailed component design or network diagram
   - No cost estimate or BOM (must include specific models)
   - No resource/personnel plan
   - No detailed testing procedures
   - No rollback procedures documented
   - No timeline with realistic contingency

2. **Unrealistic Estimates:**
   - Timeline doesn't include adequate testing (minimum 20% of implementation time)
   - Resource count insufficient for scope (reference staffing models)
   - Budget missing contingency (minimum 10-15%)
   - No procurement time included (see [Procurement Guide](../../../Procurement-Deployment-Delays.md))
   - Delivery timeline violates procurement lead times for critical components

3. **Incomplete Testing Plan:**
   - No reference to or adaptation of [Load Testing Scenarios](./project-performance-targets.md#load-testing-scenarios)
   - No reference to or adaptation of [DR Testing Procedures](./project-performance-targets.md#disaster-recovery-testing)
   - No UAT acceptance criteria
   - No rollback testing plan
   - No lab validation procedures

4. **Missing Required Approvals:**
   - Project Lead has not signed
   - Infrastructure Manager has not signed
   - Security/Compliance has not approved (if applicable)
   - Business Sponsor has not signed

5. **High-Risk Items Not Mitigated:**
   - Critical risks with no detailed mitigation
   - Single points of failure without documented redundancy
   - No disaster recovery capability or inadequate RTO/RPO (see [DR Framework](./project-performance-targets.md#high-availability-redundancy--multi-region-architecture))
   - Security gaps without documented compensation controls

---

## Timeline Examples (Two-Gate Process)

### Small Project (Low Complexity)

**Gate 1 (AIA - High-Level Design):**
- Request for High-Level Design: 3-5 days
- AIA Design Response: 3-5 days
- Gate 1 Approval: 2-3 days
- **Gate 1 Total: ~1-2 weeks**

**Gate 2 (LLD - Detailed Design):**
- Request for Detailed Design: 2-3 days
- LLD Design Response: 1 week
- Gate 2 Approval: 2-3 days
- **Gate 2 Total: ~1-2 weeks**

**Total Design Time: ~2-4 weeks before implementation**

---

### Medium Project (Moderate Complexity)

**Gate 1 (AIA - High-Level Design):**
- Request for High-Level Design: 1 week
- AIA Design Response: 1-2 weeks
- Gate 1 Approval: 3-5 days
- **Gate 1 Total: ~2-3 weeks**

**Gate 2 (LLD - Detailed Design):**
- Request for Detailed Design: 3-5 days
- LLD Design Response: 2-3 weeks
- Gate 2 Approval: 1 week
- **Gate 2 Total: ~3-4 weeks**

**Total Design Time: ~5-7 weeks before implementation**

---

### Enterprise Project (High Complexity)

**Gate 1 (AIA - High-Level Design):**
- Request for High-Level Design: 1-2 weeks
- AIA Design Response: 2-3 weeks
- Gate 1 Approval: 1 week
- **Gate 1 Total: ~4-6 weeks**

**Gate 2 (LLD - Detailed Design):**
- Request for Detailed Design: 1 week
- LLD Design Response: 3-4 weeks
- Gate 2 Approval: 1-2 weeks
- **Gate 2 Total: ~5-7 weeks**

**Total Design Time: ~9-13 weeks before implementation**

---

**Note:** These timelines assume reasonable availability of resources. Projects requiring vendor consultants (see [AIA Skill Set](../networking/aia-skill-set.md) and [LLD Skill Set](../networking/lld-skill-set.md)) may add 2-4 weeks for each gate due to external scheduling constraints.

---

## Detailed Example: Data Center Modernization Project

**Scenario:** Replace legacy data center with modern infrastructure (virtualization, cloud hybrid, modern security) across 3 regions.

### GATE 1: HIGH-LEVEL DESIGN (AIA) APPROVAL

**Request for High-Level Design (RFD-AIA) Submission:**

**Executive Summary:**
- Project: "DC2026 - Multi-Region Infrastructure Modernization"
- Business Driver: Legacy data center end-of-life (8-year-old equipment), lack of redundancy, compliance gaps
- Success Criteria: 3x capacity, 99.95% uptime across 3 regions, support 40+ applications
- Timeline: 18 months
- Budget: ~$5M (order of magnitude)
- Key Stakeholders: CIO (decision-maker), VP Operations, Security Officer, Application Leads

**High-Level Requirements:**
- Scope: Complete replacement of on-premises DC with hybrid architecture (on-prem + cloud)
- Architecture: Multi-region active-active with failover capability
- Performance Targets: Support 3x current user load, <100ms inter-region latency, 99.95% SLA
- Security: Meet NIST compliance, encryption in transit/at rest, modern access controls
- Integration: 40+ existing applications from legacy DC, staged migration approach
- Geographic: 3 regions (US-East, US-West, EU) with data residency requirements

**Assumptions & Constraints:**
- Budget hard limit: $5M (10% contingency included)
- Timeline hard deadline: 18 months from approval
- Compliance: NIST 800-53, SOC 2 Type II required
- Data residency: EU data must stay in EU region

**Requested AIA Deliverables:**
- High-level architecture diagram (3-tier layered model)
- Multi-region strategy diagram (active-active with cross-region failover)
- Rough estimates: 100-150 VMs, 50+ physical servers, ~500TB storage
- Major risks: Migration risk, compliance gaps, vendor selection
- Recommendation: Need detailed LLD for network design, security controls, and staging plan

**AIA Design Response (Architecture Team):**

**High-Level Architecture Design:**
```
┌─────────────────────────────────────────────────────┐
│ Application Layer (40+ Applications)                │
├─────────────────────────────────────────────────────┤
│ Load Balancing / API Gateway (Multi-Region)        │
├─────────────────────────────────────────────────────┤
│ Compute Layer (VM Cluster, Kubernetes)             │
├─────────────────────────────────────────────────────┤
│ Data Layer (Databases, Cache, Storage)             │
├─────────────────────────────────────────────────────┤
│ Network Layer (Multi-Region, Active-Active)        │
└─────────────────────────────────────────────────────┘
```

**Multi-Region Strategy:**
- **US-East (Primary):** 20+ physical servers, 60 VMs, database primary
- **US-West (Failover):** 15+ physical servers, 40 VMs, database secondary (read-only)
- **EU (Failover):** 15+ physical servers, 40 VMs, database secondary (read-only)
- **Inter-Region Links:** Dedicated circuits (10Gbps), 50ms latency target
- **Failover Model:** Active-active read, automatic failover on primary region failure

**Rough Capacity Estimates:**
- Total Servers: 50-70 physical servers
- Total VMs: 100-150 virtual machines
- Storage: 400-600TB (databases + application storage)
- Peak Users: 50,000 concurrent sessions
- Bandwidth: 25-40 Gbps aggregate capacity

**Integration Validation:**
- Covers all 40+ legacy applications (staged migration)
- Multi-platform support: On-premises primary, cloud backup
- Compliance requirements addressed (NIST, SOC 2, data residency)
- Disaster recovery: Cross-region failover, 15-minute RTO, 5-minute RPO

**Risk Assessment (High-Level):**
1. **Migration Risk (High):** Moving 40+ apps simultaneously could cause outages → Mitigation: Staged approach, one app at a time, 2-week buffer per app
2. **Vendor Lock-in (Medium):** Hypervisor/cloud provider selection → Mitigation: Use standards-based architecture, avoid proprietary APIs
3. **Compliance Gap (Medium):** NIST certification timeline → Mitigation: Engage compliance team early, include audit time in schedule
4. **Network Latency (Medium):** Inter-region latency >100ms → Mitigation: Dedicated circuits, test failover procedures in lab

**Timeline Estimate (High-Level):**
- Phase 1: Design & Procurement (8 weeks from approval)
- Phase 2: Lab Setup & Validation (4 weeks)
- Phase 3: Staged Migration (12 weeks, 2 weeks per app)
- Phase 4: Production Hardening & Testing (4 weeks)
- Phase 5: Optimization & Handoff (2 weeks)

**Gate 1 Decision: ✅ APPROVED**
- Architecture aligns with business requirements ✓
- Multi-region strategy appropriate for 99.95% SLA ✓
- Major risks identified with mitigation approach ✓
- Timeline/budget realistic for chosen architecture ✓
- **Proceed to Gate 2: Detailed Design (LLD)**

---

### GATE 2: DETAILED DESIGN (LLD) APPROVAL

**Request for Detailed Design (RFD-LLD) Submission:**

**Detailed Requirements (Based on Approved AIA):**
- Performance targets: 50K concurrent users, <50ms p99 latency within region, <100ms p99 inter-region
- SLA: 99.95% uptime across 3 regions, 15-minute RTO, 5-minute RPO
- Security: NIST 800-53 compliance, encryption TLS 1.3 for all transit, AES-256 for storage
- Integration: 40+ applications, staged migration, 2-week cutover per application
- Data Residency: EU data physically located in EU region, encrypted cross-region links

**Detailed Design Response (Architecture + Infrastructure Teams):**

**Detailed Component Design:**

**Network Architecture:**
- Region 1 (US-East):
  - Core Switches: 2x Arista DCS-7050 (40x 100GbE)
  - Firewalls: 2x Palo Alto Networks PA-7000 (active-active)
  - Load Balancers: 2x F5 BIG-IP 15000S (HA pair)
  - IP Range: 10.10.0.0/16 (1,000 servers addressable)
  - 10Gbps inter-region circuits (US-East ↔ US-West, US-East ↔ EU)
- Region 2 (US-West) & Region 3 (EU): Similar, different IP ranges

**Compute Architecture:**
- 60 Physical Servers (US-East): Dell PowerEdge R850 (2x Intel Xeon Platinum, 24-core, 768GB RAM each)
- Hypervisor: VMware vSphere 8.0 with HA/DRS
- VMs per server: 2-3 VMs (160-180 VMs total US-East)
- Kubernetes for new microservices (20 nodes, 300 pods)

**Storage Architecture:**
- Primary Array: Dell PowerVault ME5084 (200TB usable)
- Backup Array: Same (geo-redundant to US-West)
- Protocol: NVMe/FC (20Gbps throughput)
- Replication: Synchronous to US-West, asynchronous to EU (30-second lag)

**Database Architecture:**
- Primary (US-East): Oracle Database 21c with Oracle RAC (3-node cluster)
- Standby (US-West): Data Guard standby, 2-second lag
- Standby (EU): Data Guard standby, 30-second lag, read-only access for local apps
- Connection Pooling: OracleConnectionPool, 500 connections per region

**Bill of Materials (BOM):**

| Category | Item | Qty | Unit Cost | Total |
|----------|------|-----|-----------|-------|
| **Servers** | Dell R850 | 60 | $45,000 | $2,700,000 |
| **Storage** | PowerVault ME5084 | 6 | $150,000 | $900,000 |
| **Network** | Arista DCS-7050 | 6 | $80,000 | $480,000 |
| **Network** | Palo Alto PA-7000 | 6 | $200,000 | $1,200,000 |
| **Load Balancer** | F5 BIG-IP 15000S | 6 | $80,000 | $480,000 |
| **Circuits** | 10Gbps dedicated (3 years) | 6 | $200,000 | $1,200,000 |
| **Services** | Design, implementation, testing | — | — | $1,200,000 |
| **Contingency** (12%) | — | — | — | $950,000 |
| **TOTAL PROJECT COST** | | | | **$9,710,000** |

**Detailed Resource Plan:**
- **Total Team:** 22 people
  - Architects: 3 (1 Network, 1 Systems, 1 Security)
  - Implementation Engineers: 8 (4 Network, 4 Systems)
  - DBAs: 2
  - Testing: 4 (Performance, DR, UAT, Security)
  - Project Manager: 1
  - Operations Handoff: 2
- **Timeline:** 22 weeks total (after Gate 2 approval)
  - Procurement: 8 weeks
  - Lab Setup: 4 weeks
  - Staged Deployment: 6 weeks (1-2 weeks per tier)
  - Testing & Validation: 4 weeks

**Success Criteria & Metrics:**
- Performance: p99 latency <50ms (intra-region), p99 <100ms (inter-region)
- Uptime: 99.95% (3.6 hours/year acceptable downtime)
- Load test: 3x peak load sustained for 4 hours without degradation
- DR: Cross-region failover in <15 minutes, automatic detection in <1 minute

**Testing Strategy:**
- Lab validation: All components tested in isolated lab (2 weeks)
- Load testing: 150K concurrent users (3x peak), sustained 4 hours
- DR testing: Monthly cross-region failover drills, quarterly full-region failover
- Staged deployment: Dev → Stg → Prod, 2-week bake period between tiers

**Implementation Plan:**
1. Weeks 1-8: Procurement & component delivery
2. Weeks 5-9: Lab setup & component validation (parallel with procurement)
3. Weeks 9-15: Staged deployment (Dev → Stg → Prod)
4. Weeks 13-18: Load testing & performance optimization (overlaps deployment)
5. Weeks 16-21: DR testing & cutover validation
6. Week 22: Operational handoff & project close-out

**Gate 2 Decision: ✅ APPROVED**
- Detailed design fully aligns with approved AIA ✓
- All components specified with models and costs ✓
- BOM complete: $9.71M (includes 12% contingency) ✓
- Resource plan achievable: 22 people, 22 weeks ✓
- Timeline includes 20%+ testing (5 weeks of 22) ✓
- Testing covers load testing, DR testing, UAT ✓
- All stakeholders signed off ✓
- **Proceed to Phase 2: Authorize Change**

---

## PHASE 2: AUTHORIZE CHANGE

After GATE 2 (LLD Design Approval) is complete, the project must receive formal Change Authorization before procurement begins.

**Change Authorization Activities (2-3 weeks):**

1. **Change Request Submission:**
   - Formal change request to Change Advisory Board (CAB)
   - Attach approved AIA and LLD documentation
   - Business justification and risk assessment
   - Budget and resource approval

2. **CAB Review & Approval:**
   - Change Advisory Board reviews and approves change request
   - Coordinates with operations, security, compliance teams
   - Identifies any implementation constraints or windows
   - Approves change management plan

3. **Resource Allocation Confirmed:**
   - 22 people confirmed available for 22-week project
   - Budget approved: $9.71M (all stakeholders sign-off)
   - Procurement authorized to issue purchase orders
   - Project kickoff scheduled

**Gate 2 (Change Authorization Complete): ✅ APPROVED**
- Change request fully documented ✓
- CAB approval received ✓
- Budget and resources formally allocated ✓
- Procurement authorized to proceed ✓
- **Proceed to Phase 3: Implement & Validate**

---

## PHASE 3: IMPLEMENT & VALIDATE

After GATE 2 (Change Authorization), implementation begins:

1. **Procurement** (8 weeks): Order all hardware/circuits, 50-60% delivered by week 6
2. **Lab Setup** (parallel, 4 weeks): Build test environment, validate all components interact correctly
3. **Staged Deployment** (6 weeks): Roll out to Dev, then Stg, then Prod
4. **Testing & Validation** (4 weeks): Load testing, DR testing, UAT sign-off
5. **Handoff** (1 week): Transition to operations, documentation, training

**Gate 3 (Implementation Complete): ✅ APPROVED**
- All components deployed and validated ✓
- Load testing passed at 3x capacity ✓
- DR testing procedures verified ✓
- Production ready for Transition phase ✓

---

## Project Flow Summary

```
Phase 1: GOVERN & DESIGN
├─ Gate 1: AIA Design Approved
├─ Gate 2: LLD Design Approved
└─ → Phase 2: Authorize Change

Phase 2: AUTHORIZE CHANGE
├─ Change Request & CAB Approval
├─ Resource & Budget Confirmation
└─ Gate 2 (Change Authorization): APPROVED
   → Phase 3: Implement & Validate

Phase 3: IMPLEMENT & VALIDATE
├─ Procurement & Lab Setup
├─ Staged Deployment
├─ Testing & Validation
└─ Gate 3 (Implementation Complete): APPROVED
   → Phase 4: Transition & Improve

Phase 4: TRANSITION & IMPROVE
├─ Operations Handoff
├─ Performance Optimization
└─ Gate 4 (Project Close-Out): APPROVED
```

**Key Success Factor:** Both design gates (AIA + LLD) are REQUIRED before Change Authorization. Procurement ONLY begins after Change Authorization is approved. Skipping any gate doubles implementation risk.

---



❌ **Skipping the Design Phase**
- "We'll figure it out as we go"
- Results in: rework, delays, cost overruns

✅ **DO:** Complete design → approve → then implement

❌ **Insufficient Design Detail**
- "We have a general idea"
- Results in: surprises during implementation, incompatible hardware, failed testing

✅ **DO:** Include specific models, IP ranges, configurations, testing procedures

❌ **Unrealistic Timeline in Design Response**
- Designer overestimates team capability
- Results in: missed deadlines, rushed testing, production issues

✅ **DO:** Add 20-30% contingency, include procurement time (see [Procurement Guide](../../../Procurement-Deployment-Delays.md))

❌ **Missing Risk Mitigation**
- "We'll deal with failures if they happen"
- Results in: unplanned outages, data loss, failed disaster recovery

✅ **DO:** Identify risks upfront, document mitigations, include rollback testing

---

## Related Documentation

- [Project Performance Targets](./project-performance-targets.md) — Performance metrics and SLA definitions to reference in design
- [Infrastructure Tier Configuration](../../../TIER_CONFIGURATION_GUIDE.md) — Specific configurations for dev/stg/prod
- [Load Testing Scenarios](./project-performance-targets.md#load-testing-scenarios) — Must be in design testing plan
- [DR Testing Procedures](./project-performance-targets.md#disaster-recovery-testing) — Must be in design testing plan
- [Procurement & Deployment Delays](../../../Procurement-Deployment-Delays.md) — Must be referenced in timeline
- [Cross-Team Coordination](../../../docs/CROSS-TEAM-COORDINATION-GUIDE.md) — Multi-team coordination during design review

---

## Templates

### Request for Design Template
[Download RFD Template](./templates/request-for-design-template.docx)

### Design Response Template
[Download DR Template](./templates/design-response-template.docx)

### Design Review Checklist
[Download Checklist](./templates/design-review-checklist.xlsx)

---

**Last Updated:** 2026-12-18  
**Maintained By:** Project Management & Architecture Team  
**Review Cycle:** Annual or when project framework changes
