# Cross-Team Coordination Guide (ITIL / Network Projects)

Practical enterprise guide for coordinating Network Engineering, Systems/Compute, Security, Facilities, and Change Management across project phases.

---

## 1. RACI Matrix (Standard Network Deployment)

| Activity | Network Eng | PM | Security | Systems / App | Facilities | CAB / Change |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **High-Level & Low-Level Design (HLD/LLD)** | **A/R** | C | C | I | I | I |
| **Firewall / ACL / Policy Review** | C | I | **A/R** | C | I | I |
| **Rack, Power & Cabling Readiness** | C | C | I | I | **A/R** | I |
| **Staging & Pre-Configuration** | **A/R** | I | C | I | I | I |
| **Change Request (RFC) Submission** | **R** | **A** | C | C | I | **C** |
| **CAB Approval** | I | C | C | I | I | **A/R** |
| **Cutover Execution** | **A/R** | C | C | C | I | I |
| **Post-Cutover App Validation** | C | C | I | **A/R** | I | I |

*Legend: **R** = Responsible, **A** = Accountable, **C** = Consulted, **I** = Informed*

---

## 2. Cross-Team Handoffs

### Facilities -> Network Engineering
- **Deliverable:** Signed Rack & Power Readiness checklist (rack space, dual A/B PDU circuits, HVAC, overhead/underfloor fiber pathways).
- **Lead Time:** Confirmed **at least 5 business days** prior to physical install.

### Network Engineering -> Security
- **Deliverable:** Port/protocol matrix, zone/VRF boundaries, NAT/VIP requirements, and management-plane access list.
- **Lead Time:** Submitted **at least 10 business days** before cutover to allow firewall rule review and SecOps approval.

### Network Engineering -> Systems / Application Owners
- **Deliverable:** Cutover schedule, expected outage/failover window, IP/DNS/NTP changes, and validation test plan.
- **Lead Time:** Communicated **at least 5 business days** before the change window.

---

## 3. CAB & Change Windows

1. **RFC Submission:** Submit the Request for Change (RFC) per ITIL lead-time policy (typically **5–10 business days** before the CAB meeting for Normal changes).
2. **Required RFC Artifacts:**
   - Implementation plan (step-by-step with timestamps)
   - Verification / health-check commands (`show bgp summary`, `show vrrp`, `ping`, app URLs)
   - **Rollback / Backout plan** with explicit trigger criteria (e.g., *"If validation fails by T+45 min, execute rollback"*)
   - Risk & impact assessment (affected sites, users, SLAs)
3. **Freeze Windows:** Check enterprise change-freeze calendars (fiscal close, holiday retail freezes, major releases) before locking target dates.

---

## 4. Cutover Day & Escalation Protocol

- **Bridge / War Room:** Open a dedicated voice/chat bridge 15 minutes before the window.
- **Checkpoints:**
  - `T-0`: Pre-change baseline snapshot (`show` outputs, routing tables, interface counters).
  - `T+50%`: Mid-window go/no-go check.
  - `T+75%`: **Rollback decision point** — if core connectivity or critical apps are not restored, initiate backout.
  - `T+100%`: Post-change validation sign-off by Network + Systems/App owners.
- **Escalation Path:** L1/L2 On-Call -> Lead Network Engineer -> Network Architect / Vendor TAC (P1) -> Incident Manager.
