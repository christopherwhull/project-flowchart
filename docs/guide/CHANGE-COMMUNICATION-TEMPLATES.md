# Change Management Communication Templates

**Purpose:** Standardized email and announcement templates for every phase of the project and change management lifecycle—ensuring clear, consistent communication with stakeholders, CAB members, support teams, and end users.

---

## 1. Change Announcement Template (Initial Notice)

**When to use:** When a new infrastructure or application change is initiated and enters the planning/RFC pipeline.

```text
Subject: [Change Notice] <Project/Change Name> – <Site/Service> (Target: <YYYY-MM-DD>)

Team,

A new change has been initiated for <Project/System Name>.

• Change / Project ID: <RFC-XXXX / PRJ-XXXX>
• Scope: <Brief 1–2 sentence description of what is changing>
• Affected Services / Sites: <List services, sites, or user groups>
• Target Implementation Window: <YYYY-MM-DD HH:MM – HH:MM TZ>
• Expected User Impact: <None / Brief interruption / Full outage during window>
• Project / Change Owner: <Name, Email, Phone>

Next steps: Architecture and Low-Level Design reviews are underway. A formal CAB review and implementation window confirmation will follow.

Please reply with any scheduling conflicts or dependencies we should account for.

Regards,
<Your Name>
<Title / Team>
```

---

## 2. Design Approval Notification

**When to use:** After Design Gate 1 (AIA) or Design Gate 2 (LLD) is approved.

```text
Subject: [Design Approved] <Project Name> – <AIA / LLD> (Gate <1 / 2>)

All,

The <Architecture Impact Assessment (AIA) / Low-Level Design (LLD)> for <Project Name> has been formally approved at Design Gate <1 / 2>.

• Project ID: <PRJ-XXXX>
• Approved Document: <Link to AIA/LLD>
• Approval Date: <YYYY-MM-DD>
• Approvers: <Names / Roles>
• Key Conditions / Notes: <None, or list any conditions/action items>

Next Phase: <Proceeding to Low-Level Design / Proceeding to Procurement, Build & Readiness Testing>.

Regards,
<Your Name>
```

---

## 3. CAB Decision Notification

**When to use:** Immediately following the Change Advisory Board (CAB) review of an RFC.

```text
Subject: [CAB Decision: <APPROVED / CONDITIONAL / REJECTED>] <RFC-XXXX> – <Change Title>

All,

The Change Advisory Board (CAB) has reviewed <RFC-XXXX> (<Change Title>) and issued the following decision:

• Decision: <APPROVED / CONDITIONALLY APPROVED / REJECTED / DEFERRED>
• RFC Number: <RFC-XXXX>
• Scheduled Window: <YYYY-MM-DD HH:MM – HH:MM TZ>
• Risk Level: <Low / Medium / High>
• Conditions / Action Items (if any):
  1. <Condition or pre-requisite>
  2. <Owner & due date>

If approved, the implementation team will send a final 48-hour window reminder prior to cutover.

Regards,
<Change Manager / CAB Chair>
```

---

## 4. Implementation Window Notification (48-Hour Reminder)

**When to use:** 48 hours before a scheduled production change or maintenance window.

```text
Subject: [Maintenance Window] <RFC-XXXX> – <Service/Site> on <YYYY-MM-DD>

All,

This is a reminder of the upcoming scheduled maintenance window:

• Change / RFC: <RFC-XXXX> – <Short Description>
• Date & Time: <YYYY-MM-DD>, <HH:MM> to <HH:MM TZ>
• Affected Systems / Sites: <List>
• Expected Impact: <e.g., No outage expected (redundant failover) / 15-minute service interruption>
• Implementation Lead: <Name, Phone/Bridge>
• Rollback Plan: <Confirmed & tested; rollback trigger at HH:MM>

Bridge / War Room Link: <Teams/Zoom link or phone bridge>
Help Desk / NOC: Please reference <RFC-XXXX> for any alerts during this window.

Thank you,
<Your Name>
```

---

## 5. Status Update Templates

### 5A. Regular Project Status Update (On-Track / At-Risk)
```text
Subject: [Status Update – <GREEN / YELLOW / RED>] <Project Name> (<YYYY-MM-DD>)

Summary:
• Overall Status: <GREEN (On Track) / YELLOW (At Risk) / RED (Blocked)>
• Current Phase: <Initiation / Design / Build & Test / Implementation / Handover>
• Target Completion: <YYYY-MM-DD>

Completed This Period:
• <Milestone or deliverable completed>

Planned Next Period:
• <Upcoming milestone or gate>

Risks / Blockers (if YELLOW or RED):
• <Issue description> | Impact: <Timeline/Budget/Scope> | Mitigation: <Action & Owner>

Regards,
<Project Manager>
```

### 5B. Live Cutover / Maintenance Window Update
```text
Subject: [Cutover Update – <STARTED / IN PROGRESS / VALIDATING>] <RFC-XXXX>

• Status: <Change started on schedule / Step X of Y complete / Validation in progress>
• Timestamp: <HH:MM TZ>
• User Impact Observed: <None / As expected / Describe>
• Next Update: <HH:MM TZ or upon completion>

Bridge: <Link>
```

---

## 6. Incident Notification Template (During or Post-Change)

**When to use:** When an unexpected issue, outage, or rollback occurs during or immediately after a change.

```text
Subject: [INCIDENT – <SEV1/SEV2/SEV3>] <Service/Site> – Related to <RFC-XXXX>

All,

An incident has been identified during/following <RFC-XXXX>:

• Incident ID: <INC-XXXX>
• Severity: <Sev 1 (Critical) / Sev 2 (High) / Sev 3 (Medium)>
• Start Time: <YYYY-MM-DD HH:MM TZ>
• Symptoms / Impact: <What users or systems are experiencing>
• Current Action: <Investigating / Executing rollback / Failover in progress>
• Incident Commander: <Name, Contact>
• Bridge Link: <Teams/Zoom/Phone>

Next update will be sent in <15 / 30> minutes.

Regards,
<Incident Commander / Change Lead>
```

---

## 7. Completion Announcement

**When to use:** Once implementation, validation, and monitoring checks are complete and the change is closed.

```text
Subject: [Change Complete] <RFC-XXXX> – <Project/Change Name>

All,

The scheduled change <RFC-XXXX> (<Project/Change Name>) has been completed successfully.

• Completion Time: <YYYY-MM-DD HH:MM TZ>
• Validation Results: <All health checks, failover tests, and user acceptance checks passed>
• CMDB & Documentation: <Updated / Scheduled for reconciliation by YYYY-MM-DD>
• Post-Implementation Review (PIR): <Scheduled for YYYY-MM-DD, if applicable>

If you notice any unexpected behavior, please contact the Service Desk / NOC and reference <RFC-XXXX>.

Thank you to everyone involved.

Regards,
<Your Name>
```
