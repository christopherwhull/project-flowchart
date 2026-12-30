# AWS Migration Example

This example walks through an end-to-end enterprise workload migration from an on-premises data center to AWS across the 4 ITIL phases.

## End-to-End Flowchart

```mermaid
flowchart TD
    A[Phase 1: Initiation & Intake] --> A1[PM Handoff Questionnaire]
    A1 --> A2[Score Complexity & Risk]
    A2 --> B[Phase 2: AIA & LLD]
    B --> B1[AWS Direct Connect / Transit Gateway Design]
    B1 --> B2[VPC CIDR, Subnets & Route Tables]
    B2 --> B3[Security Groups, NACLs & On-Prem Firewall Rules]
    B3 --> C[Phase 3: Build & CAB]
    C --> C1[Provision VPC, TGW & BGP Peering]
    C1 --> C2[Stage Firewall & F5 GTM/LTM Pools]
    C2 --> C3[CAB Approval & Backout Plan]
    C3 --> D[Phase 4: Cutover & Validation]
    D --> D1[Shift DNS / GTM Weight to AWS]
    D1 --> D2[Verify BGP Routes, Flows & App Health]
    D2 --> D3[Update CMDB/IPAM & Ops Handover]
```

## Migration Timeline

```mermaid
gantt
    title AWS Migration Phase Timeline
    dateFormat  YYYY-MM-DD
    section Phase 1: Initiation
    PM Handoff & Risk Scoring       :p1, 2026-01-05, 3d
    section Phase 2: AIA & LLD
    DX / TGW & VPC CIDR Design      :p2a, after p1, 5d
    Security Groups & FW Rules      :p2b, after p2a, 4d
    section Phase 3: Build & CAB
    Provision VPC, TGW & BGP        :p3a, after p2b, 5d
    Stage F5 GTM/LTM & CAB          :p3b, after p3a, 3d
    section Phase 4: Cutover
    DNS/GTM Shift & Validation      :p4, after p3b, 2d
```

## Phase Breakdown

### 1. Initiation & Intake
- **Inputs:** Completed [PM-TO-ENGINEERING-HANDOFF-QUESTIONNAIRE.md](../guide/PM-TO-ENGINEERING-HANDOFF-QUESTIONNAIRE.md) with on-prem source subnets, target AWS region/account, and latency/throughput SLAs.
- **Gate:** Confirm no IP overlap with existing corporate/AWS CIDRs and assign risk tier (typically Moderate–High for hybrid WAN changes).

### 2. Design & Planning (AIA / LLD)
- **Connectivity:** Define AWS Direct Connect (DX) / Site-to-Site VPN redundancy, Transit Gateway (TGW) attachments, and BGP ASN/MED preferences.
- **Addressing & Security:** Allocate non-overlapping VPC/subnet CIDRs, map Security Groups and NACLs, and document required on-prem perimeter firewall rules.
- **Gate:** Peer-reviewed LLD and Visio topology approved by Cloud, Network, and Security leads.

### 3. Build & Change (CAB)
- **Build:** Provision VPCs, TGW route tables, and BGP peering in non-prod first; validate end-to-end reachability and asymmetric routing prevention.
- **Change:** Submit CRQ with step-by-step cutover runbook, pre-checks (`show ip bgp summary`, TGW route propagation), and explicit backout steps (restore on-prem DNS/GTM weights and withdraw/deprioritize AWS prefixes).
- **Gate:** CAB approval and scheduled maintenance window.

### 4. Cutover & Validation
- **Cutover:** Execute DNS/F5 GTM traffic shift from on-prem to AWS ALB/NLB targets.
- **Validation:** Confirm active sessions, TLS handshake integrity, CloudWatch/Flow Logs, and application smoke tests.
- **Closure:** Decommission legacy on-prem VIPs/rules after soak period, update IPAM/CMDB, and complete operational handover.
