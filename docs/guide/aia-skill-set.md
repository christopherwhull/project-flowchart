# Architecture & Infrastructure Assessment (AIA) Skill Set

The Architecture & Infrastructure Assessment (AIA) skill set bridges application requirements and network/infrastructure design. It ensures that applications, security policies, and underlying compute/network platforms are aligned before deployment or migration.

## Core Competencies

- **Application Dependency & Traffic Flow Mapping:**
  - Identifying east-west and north-south application flows, protocols, ports, and service dependencies.
  - Profiling bandwidth, burstiness, latency sensitivity, and session concurrency (including connection-table and ephemeral-port limits).
- **Security & Policy Alignment:**
  - Translating application requirements into enterprise Application Dictionaries (source/destination, ports, VIPs, health-check exemptions).
  - Validating firewall rules, NAT boundaries, micro-segmentation, and mTLS/TLS certificate trust chains.
- **Resilience, HA & Failover Validation:**
  - Assessing active/active vs. active/standby behavior, session persistence, graceful drain, and state synchronization.
  - Verifying DNS TTLs, GSLB/LTM health monitors, and database/storage sensitivity to network blips.
- **Platform & Cloud/On-Prem Integration:**
  - Evaluating hybrid connectivity (VPN, Direct Connect/ExpressRoute/Interconnect, SD-WAN) and MTU/MSS constraints.
  - Reviewing compute/NIC tuning requirements (ring buffers, RSS, `somaxconn`, `TIME_WAIT` reuse, NFSv3 reserved ports).
- **Observability & Operational Readiness:**
  - Defining baseline SLIs/SLOs, synthetic probes, NetFlow/IPFIX/Syslog coverage, and packet-capture/TAP points.

## Key Deliverables

1. **Application Infrastructure Assessment Report** (traffic matrix, capacity/latency profile, risk register).
2. **Application Dictionary / Firewall Policy Request** (validated against NSPM standards).
3. **Failover & DR Test Plan** (expected RTO/RPO, cutover/rollback steps, validation criteria).
4. **Monitoring & Alerting Specification** (dashboards, thresholds, escalation paths).

## AIA Review Checklist

- [ ] All application tiers (web, app, DB, cache, batch, management) and external dependencies are documented.
- [ ] Peak and steady-state bandwidth, PPS, and concurrent connection counts are quantified.
- [ ] Health-check behavior and failure-mode actions (e.g., Action On Service Down) are agreed upon with app owners.
- [ ] TLS versions, cipher suites, and certificate/key-rotation ownership are defined.
- [ ] Cutover, rollback, and post-migration smoke tests are signed off by Application and Infrastructure teams.
