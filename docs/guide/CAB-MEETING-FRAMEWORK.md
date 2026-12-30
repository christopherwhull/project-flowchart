# CAB Meeting & Decision Framework

**Purpose:** How to run an effective Change Advisory Board (CAB) review, evaluate Requests for Change (RFCs), and document formal authorization decisions.

---

## 1. CAB Meeting Agenda Template

**Standard Duration:** 60 minutes (adjust based on RFC volume)  
**Cadence:** Weekly (plus Emergency CAB / eCAB on demand)  
**Chair:** Change Manager  
**Required Attendees:** Change Manager, Technical Lead(s), Infrastructure/Network Rep, Security Rep, Operations/Support Rep, Business/Service Owner (for high-impact RFCs)

| Time | Agenda Item | Owner | Notes |
| :--- | :--- | :--- | :--- |
| 00:00 – 00:05 | **1. Opening & Quorum Check** | Change Manager | Confirm required roles are present; note conflicts of interest. |
| 00:05 – 00:15 | **2. Review of Prior Changes & PIRs** | Operations / Change Manager | Review any failed, rolled-back, or incident-causing changes since last CAB. |
| 00:15 – 00:45 | **3. New & Resubmitted RFC Reviews** | RFC Owners | 5–10 min per RFC: scope, impact, risk, test results, backout plan. |
| 00:45 – 00:52 | **4. Schedule & Collision Check** | Change Manager | Check maintenance windows, freeze periods, and overlapping changes. |
| 00:52 – 00:57 | **5. Risk Escalations & Conditional Approvals** | Change Manager | Confirm owners and due dates for any conditions or escalations. |
| 00:57 – 01:00 | **6. Summary of Decisions & Action Items** | Change Manager | Read back approved/rejected/deferred RFCs and close meeting. |

---

## 2. RFC Review Checklist

Every RFC submitted to CAB must be complete before the meeting. Incomplete RFCs are automatically **Deferred** without discussion.

### Documentation & Scope
- [ ] **RFC ID & Title** clearly state what is changing and where.
- [ ] **Business Justification** explains why the change is needed now.
- [ ] **Affected Configuration Items (CIs)** and dependent services are listed.
- [ ] **Implementation Plan** includes step-by-step tasks, owners, and estimated duration.

### Risk & Testing
- [ ] **Risk & Impact Assessment** is completed (probability, blast radius, customer impact).
- [ ] **Pre-Implementation Testing** (lab/staging/UAT) is documented with pass/fail evidence.
- [ ] **Security & Compliance Review** is attached (if applicable: firewall, IAM, encryption, PII).

### Backout & Operations
- [ ] **Backout / Rollback Plan** is documented, tested, and fits within the maintenance window.
- [ ] **Go/No-Go Trigger** is explicitly defined (e.g., "If health check fails at T+30 min, execute rollback").
- [ ] **Monitoring & Validation Plan** specifies how success is verified post-change.
- [ ] **Communication Plan** identifies who is notified before, during, and after the window.

---

## 3. Decision Criteria

CAB issues one of four formal decisions for each RFC:

| Decision | Criteria | Next Step |
| :--- | :--- | :--- |
| **Approved** | All checklist items complete; risk is acceptable and mitigated; tested backout plan exists; no window collisions. | Schedule implementation and send change notification. |
| **Conditionally Approved** | Core design is sound, but minor non-blocking gaps remain (e.g., pending final UAT sign-off or updated runbook). | Owner must satisfy conditions by a set deadline before implementation; Change Manager verifies. |
| **Deferred** | Missing required documentation, unresolved schedule collision, unmitigated medium/high risk, or key stakeholder absent. | Return to RFC owner with specific items required for resubmission at next CAB. |
| **Rejected** | Unacceptable risk to production/business, no viable backout plan, or misaligned with architecture/security standards. | Close RFC; owner must redesign or escalate via executive sponsor if contesting. |

---

## 4. Risk Escalation Matrix for CAB

Use this matrix to determine whether CAB can authorize a change or must escalate it.

| Risk Level | Impact / Blast Radius | Backout Complexity | Required Authorization |
| :--- | :--- | :--- | :--- |
| **Low** | Single non-critical service or < 5% users; no downtime | Immediate (< 15 min), fully automated or trivial | Standard Change (pre-approved) or Change Manager |
| **Medium** | Single critical service or 5–25% users; brief/planned downtime | Moderate (15–60 min), tested manual steps | Full CAB Majority Approval |
| **High** | Multiple critical services, > 25% users, or revenue/compliance impact | Complex (> 60 min) or partial rollback only | Full CAB + **Executive / IT Director Sign-off** |
| **Critical / Emergency** | Active P1/P2 outage or imminent security/data-loss threat | N/A (break-fix) | **eCAB** (Change Manager + Technical Lead + Service Owner) |

### Escalation Triggers
Escalate immediately outside standard CAB if:
1. Implementation requires extending past the approved maintenance window.
2. Any **High** or **Critical** security vulnerability is introduced or left unmitigated.
3. Conflicting high-risk changes target the same shared infrastructure in the same window.

---

## 5. CAB Meeting Notes Template

```markdown
# CAB Meeting Minutes — [YYYY-MM-DD]

**Chair:** [Name]  
**Note Taker:** [Name]  
**Attendees:** [Names & Roles]  
**Absentees:** [Names & Roles]  

## 1. Prior Change & PIR Follow-Ups
- [RFC-XXXX]: [Summary of outcome / action item]

## 2. RFCs Reviewed

### [RFC-XXXX]: [Title]
- **Owner:** [Name]
- **Window:** [YYYY-MM-DD HH:MM–HH:MM TZ]
- **Risk Level:** [Low / Medium / High]
- **Key Discussion Points:**
  - [Point 1]
  - [Point 2]
- **Decision:** [Approved / Conditionally Approved / Deferred / Rejected]
- **Conditions / Action Items (if any):**
  - [Action] — Owner: [Name], Due: [Date]

## 3. Schedule & Collision Notes
- [Any freeze periods, overlapping windows, or capacity notes]

## 4. Next Meeting
- **Date/Time:** [YYYY-MM-DD HH:MM]
```

---

## 6. Decision Documentation & Audit Trail

After every CAB meeting, the Change Manager must within **24 hours**:
1. **Update the RFC record** in the ITSM/ticketing system with the formal decision, approver names, timestamp, and any conditions.
2. **Publish meeting minutes** to the shared governance repository.
3. **Send decision notifications** to RFC owners and affected service/operations teams.
4. **Verify conditional approvals** prior to the scheduled maintenance window; if conditions are not met by the deadline, automatically move the RFC to **Deferred**.
