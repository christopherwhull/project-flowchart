# Operational Handover Checklist

**Purpose:** Structured transition checklist to move a completed project from the project delivery team into steady-state IT operations and support.

---

## Handover Overview

| Field | Value |
| :--- | :--- |
| **Project Name** | |
| **Change / RFC Number** | |
| **Project Manager** | |
| **Operations / Service Owner** | |
| **Target Handover Date** | |
| **Warranty / Hypercare Period** | e.g., 30 days post-go-live |

---

## 1. Documentation Handover

Verify all operational documentation is complete, accurate, version-controlled, and accessible to the support team.

- [ ] **Runbooks & SOPs:** Day-2 operational runbooks (startup, shutdown, failover, routine maintenance) are published and reviewed.
- [ ] **As-Built Configuration:** Final Low-Level Design (LLD) and as-built network/system diagrams reflect production state.
- [ ] **Configuration Backups:** Baseline device/system configurations are backed up and stored in the approved repository.
- [ ] **CMDB Updated:** All new or modified Configuration Items (CIs), relationships, and attributes are recorded in the CMDB.
- [ ] **Vendor & Support Contacts:** Vendor support contract numbers, account IDs, and portal links are documented.
- [ ] **Known Issues & Workarounds:** Open non-blocking defects, technical debt, and temporary workarounds are logged with target resolution dates.
- [ ] **Credentials & Access:** Service accounts, break-glass credentials, and certificates are stored in the enterprise secrets vault (no plain-text passwords).

---

## 2. Monitoring & Alerting Setup

Confirm observability is active in production before operations assumes ownership.

- [ ] **Health & Availability Checks:** ICMP/HTTP/service checks are enabled in the monitoring platform (e.g., SolarWinds, Datadog, Prometheus).
- [ ] **Performance Thresholds:** CPU, memory, disk, interface utilization, and latency thresholds are configured with warning/critical levels.
- [ ] **Log Aggregation:** Syslog, application logs, and security/audit logs are forwarding to the central SIEM/log platform.
- [ ] **Alert Routing:** Alerts route to the correct operations distribution list, on-call rotation, or paging tool.
- [ ] **Dashboards:** Operational health dashboards are created and shared with the NOC/support team.
- [ ] **Synthetic / End-to-End Tests:** Automated synthetic checks are active for critical user journeys (where applicable).
- [ ] **Alert Noise Validation:** Test alerts fired and verified; false-positive flapping suppressed.

---

## 3. Support Team Training

Ensure Tier 1, Tier 2, and Tier 3 support personnel are prepared to operate and troubleshoot the service.

- [ ] **Architecture Walkthrough:** Overview session delivered covering topology, dependencies, and failure domains.
- [ ] **Runbook Walkthrough:** Support team walked through common alerts, triage steps, and recovery procedures.
- [ ] **Tooling & Access Verified:** All support engineers have verified read/write/admin access to monitoring, ticketing, and target systems.
- [ ] **Lab / Shadowing Completed:** Support team shadowed at least one deployment, failover drill, or change window.
- [ ] **Recorded Sessions:** Training sessions recorded and linked in the knowledge base for future onboarding.

---

## 4. Knowledge Transfer Verification

Validate that the receiving operations team can independently support the environment.

- [ ] **Tabletop / Game-Day Exercise:** Operations team successfully executed a simulated incident or failover scenario using only the provided runbooks.
- [ ] **Runbook Dry Run:** At least one Tier 1/Tier 2 engineer executed a standard operational task (e.g., log lookup, health check, service restart) without project team assistance.
- [ ] **Q&A / Gap Closure:** All questions raised during training and shadowing have been answered and documented.
- [ ] **Hypercare Exit Criteria Agreed:** Clear metrics (e.g., zero P1/P2 incidents for 14 consecutive days, < X open defects) are defined for ending hypercare.

---

## 5. Support Ticketing Setup

Confirm the service desk and ITSM tooling can properly categorize, route, and track incidents and requests.

- [ ] **Service Catalog / Category:** New service, category, and subcategory entries exist in the ITSM ticketing system.
- [ ] **Assignment Groups:** Tier 1, Tier 2, and Tier 3 resolver groups are configured and staffed.
- [ ] **SLA / OLA Targets:** Response and resolution SLAs are mapped to priority levels (P1–P4).
- [ ] **Incident & Request Templates:** Standard intake forms and auto-routing rules are active.
- [ ] **End-to-End Ticket Test:** A test ticket was created, routed to the resolver group, and closed to verify workflow.

---

## 6. Escalation Procedures

Define clear ownership and escalation paths for incidents during and after hypercare.

- [ ] **Tiered Escalation Matrix:** Documented escalation path from Tier 1 -> Tier 2 -> Tier 3 -> Vendor Support.
- [ ] **On-Call Schedule:** Primary and secondary on-call rotations are staffed and published.
- [ ] **Major Incident (P1/P2) Path:** Bridge/war-room procedure, incident commander role, and executive notification triggers are defined.
- [ ] **Vendor Escalation:** Severity-1 vendor escalation contacts, contract IDs, and SLA response times are readily accessible.
- [ ] **Hypercare Support:** Project team point-of-contact and response expectations during the hypercare window are documented.

### Escalation Matrix Template

| Severity | Description | Initial Response | Escalation Path |
| :--- | :--- | :--- | :--- |
| **P1 (Critical)** | Complete service outage or severe security impact | 15 mins | Service Desk -> On-Call L2/L3 -> Incident Commander -> Vendor Sev-1 |
| **P2 (High)** | Major degradation; workaround available | 30 mins | Service Desk -> On-Call L2 -> L3 Engineering |
| **P3 (Medium)** | Minor impact to single user/non-critical component | 4 hours | Service Desk -> L2 Queue |
| **P4 (Low)** | Informational, cosmetic, or standard request | 1 business day | Service Desk -> Standard Fulfillment |

---

## 7. Formal Handover Sign-Off

By signing below, the Project Team confirms all deliverables are complete and the Operations Team accepts responsibility for steady-state support (subject to agreed hypercare terms).

| Role | Name | Signature / Approval | Date |
| :--- | :--- | :--- | :--- |
| **Project Manager** | | | |
| **Technical Lead / Architect** | | | |
| **Operations / NOC Manager** | | | |
| **Service Desk Lead** | | | |
| **Service Owner** | | | |
