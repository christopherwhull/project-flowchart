# Post-Implementation Review (PIR) Process

**Purpose:** Capture lessons learned, validate project/change outcomes against success metrics, update knowledge bases, and drive continuous improvement after implementation.

---

## 1. PIR Meeting Structure

**Timing:** Within **5–10 business days** after go-live (or within **48 hours** for failed/rolled-back changes or P1/P2 incidents).  
**Duration:** 45–60 minutes  
**Facilitator:** Project Manager or Change Manager (neutral facilitator preferred for major incidents)  
**Attendees:** Technical Lead, Implementation Engineers, Operations/Support Rep, QA/Testing Rep, Service/Business Owner

| Time | Section | Focus |
| :--- | :--- | :--- |
| 00:00 – 00:05 | **1. Context & Objectives** | Restate original change/project scope, goals, and ground rules (blameless review). |
| 00:05 – 00:15 | **2. Timeline & Actuals vs. Plan** | Compare planned vs. actual schedule, budget, and maintenance window execution. |
| 00:15 – 00:30 | **3. What Went Well / What Could Improve** | Structured feedback from all roles (design, testing, deployment, support). |
| 00:30 – 00:45 | **4. Metrics & Root Cause Analysis** | Review KPIs, any incidents/defects, and underlying process or technical gaps. |
| 00:45 – 00:55 | **5. Action Items & KB Updates** | Assign concrete owners and due dates for runbook, CMDB, and process updates. |
| 00:55 – 01:00 | **6. Closeout & Sign-Off** | Confirm distribution of PIR report and formal closure of the change/project. |

---

## 2. Lessons Learned Template

```markdown
# Post-Implementation Review — [Project / RFC-XXXX]

**Date:** [YYYY-MM-DD]  
**Facilitator:** [Name]  
**Participants:** [Names & Roles]  
**Overall Outcome:** [Successful / Successful with Issues / Rolled Back / Failed]

## 1. Executive Summary
[2–3 sentences summarizing what was delivered, whether objectives were met, and any notable issues.]

## 2. What Went Well
- [Item 1 — e.g., Automated pre-flight checks caught a config drift before cutover.]
- [Item 2]

## 3. What Could Be Improved
- [Item 1 — e.g., Backout step 4 took 25 min instead of estimated 10 min.]
- [Item 2]

## 4. Issues / Incidents Encountered
| Issue ID | Severity | Description | Root Cause | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| [INC-XXXX] | [P1–P4] | [Brief summary] | [Root cause] | [How resolved] |

## 5. Action Items
| Action | Category (Process / Tech / Docs) | Owner | Due Date | Status |
| :--- | :--- | :--- | :--- | :--- |
| [Update runbook X] | Docs | [Name] | [YYYY-MM-DD] | Open |
```

---

## 3. Metrics for Success

Evaluate every implementation across three dimensions:

### Timeline & Execution
- **Schedule Variance:** Planned go-live date vs. actual go-live date.
- **Window Adherence:** Planned maintenance window duration vs. actual duration (did it finish on time?).
- **Rollback Rate:** Was a full or partial rollback required?

### Budget & Effort
- **Cost Variance:** Approved budget vs. actual spend (hardware, licensing, vendor/contractor hours).
- **Resource Utilization:** Planned engineering/support hours vs. actual hours.

### Quality & Stability
- **Post-Change Incidents:** Number and severity (P1–P4) of incidents attributed to the change within 14 days.
- **Defect Escape Rate:** Issues found in production that should have been caught in UAT/staging.
- **Performance & SLA Compliance:** Latency, throughput, and availability vs. baseline targets.

---

## 4. Knowledge Base & Documentation Updates

A PIR is not complete until operational documentation reflects reality:
- [ ] **Runbooks & SOPs:** Update deployment, troubleshooting, and backout procedures with actual timings and commands.
- [ ] **CMDB & Inventory:** Confirm all new, modified, or decommissioned CIs and relationships are updated.
- [ ] **Architecture & Network Diagrams:** Update HLD/LLD and topology diagrams to match the as-built state.
- [ ] **Known Errors / FAQs:** Document any workarounds or edge cases discovered during cutover for the Service Desk.
- [ ] **Monitoring & Alerting:** Verify thresholds, dashboards, and escalation contacts are tuned based on post-go-live behavior.

---

## 5. Team Retrospective Guide

To keep PIRs constructive and actionable:
1. **Keep it blameless:** Focus on *systems, processes, and tooling* rather than individual mistakes.
2. **Use concrete evidence:** Reference timestamps, logs, and metrics rather than memory or assumptions.
3. **Limit action items:** Prioritize 3–5 high-impact actions with named owners and due dates rather than an unmanageable wish list.
4. **Close the loop:** Review open PIR action items at the start of the next CAB or project governance meeting until completed.
