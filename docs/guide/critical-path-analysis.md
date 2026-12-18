# Critical Path Analysis & Resource Reporting

## Project Timeline Dependencies & Bottleneck Management

This guide identifies the critical path, resource constraints, and dependencies that could delay the 20-week project.

---

## 1. Critical Path Definition

The **critical path** is the longest sequence of dependent tasks that determines the minimum project duration (20 weeks).

### Critical Path Activities (Cannot Delay)

```
Week 1: Order Circuits & Issue RFQs
  ↓
  (Parallel paths, but circuit lead time is limiting)
  ↓
Week 8: Circuits Ready & AWS Infrastructure Complete
  ↓
Week 9: Equipment Arrival (must arrive on schedule)
  ↓
Week 10-11: Pilot Build & Testing
  ↓
Week 12-14: Production Build
  ↓
Week 15-16: Acceptance Testing & UAT
  ↓
Week 17-18: Operations Handover
  ↓
Week 20: Project Closure
```

**Critical Path Duration:** 20 weeks (no slack)

### Non-Critical Activities (Have Slack)

- Design documentation (2 weeks slack before pilot needed)
- Team training (1 week slack before implementation)
- Contingency procedures (3 weeks slack before go-live)

---

## 2. Task Dependencies & Sequencing

### Mandatory Sequence (Cannot Start Earlier)

| Task | Depends On | Lead Time | Slack |
|------|-----------|-----------|-------|
| Issue RFQs | Project start | Week 1 | 0 days |
| Receive quotes | RFQs issued | Week 2 | 7 days |
| Issue POs | Quotes approved | Week 3 | 0 days |
| Equipment delivery | POs issued | Week 9 | 0 days |
| Pilot build | Equipment arrival | Week 10 | 0 days |
| Production build | Pilot sign-off | Week 13 | 0 days |
| UAT | Production build | Week 15 | 0 days |
| Operations ready | UAT sign-off | Week 17 | 0 days |

### Parallel Activities (Can Run Simultaneously)

**Weeks 1-6 (Design Phase):**
- Architecture design → Design approval (critical)
- AIA development → AIA document (critical)
- Security review → Security approval (critical)
- Team training prep → Training materials (non-critical, 1 week slack)
- RFQ issuing & procurement → Equipment orders (critical)

**Weeks 7-8 (Change Authorization Phase):**
- RFC creation → CAB approval (critical)
- AWS infrastructure setup → Cloud ready (critical)
- Receiving area prep → Ready for equipment (1 week slack)
- Pilot lab setup → Ready for pilot build (1 week slack)

**Weeks 9-16 (Implementation Phase):**
- Equipment arrival & inspection (parallel with other activities)
- Pilot build (Weeks 10-11)
- Production build (parallel with pilot, Weeks 13-14)
- UAT testing (Weeks 15-16)

---

## 3. Circuit Ordering — Critical Path Bottleneck

### Why Circuits Are Critical Path

**Timeline:**
- Week 1: Order circuits
- Weeks 2-7: Manufacturing (AWS DX 6-8 weeks, ISP 2-4 weeks)
- Week 8: Circuits must be installed
- Week 9: Circuits operational for pilot

**If Circuits Delayed 1 Week:**
- Impact: Entire Phase 3 delayed 1 week
- New end date: Week 21 (instead of Week 20)
- Cost: ~$50K in extended project labor

**If Circuits Delayed 2+ Weeks:**
- Impact: Pilot start delayed, whole project at risk
- Sponsor escalation required
- Activate contingency ISP options

### Contingency Circuits

**Primary Path:**
- AWS Direct Connect (100 Mbps) — 6-8 weeks
- ISP backup (1 Gbps) — 2-3 weeks

**Contingency If Delayed:**
- Expedited AWS DX (Express service) — $5,000 extra, same lead time
- Backup ISP circuit — $3,000 extra, faster delivery
- Temporary internet circuit as stopgap — Available immediately

---

## 4. Resource Leveling & Constraints

### Team Availability by Phase

```
        Phase 1    Phase 2    Phase 3    Phase 4
        (1-6)      (7-8)      (9-16)    (17-20)
Arch    ████████   ██         ░░         ░░
SolArch ████       ░░         ░░         ░░
SenEng  ░░         ░░         ████████   ██
NetEng  ░░         ░░         ████████   ░░
QA      ████       ░░         ████████   ██
PM      ████████   ████       ████████   ████
Ops     ░░         ░░         ░░         ████

Legend: ████ = Full time  ██ = Part time  ░░ = As needed
```

### Resource Conflicts to Avoid

**Week 9 (Equipment Arrival):**
- Cannot be testing at another site (need people for receiving)
- Cannot have team on vacation
- Need full receiving team available

**Weeks 10-11 (Pilot Build):**
- Senior Network Engineer must be 100% available
- Cannot have multiple projects competing
- Support team may be thin (escalate if issues)

**Weeks 15-16 (UAT/Acceptance):**
- All QA team needed
- Application teams must be available for testing
- Cannot slip if users busy

---

## 5. What-If Scenarios

### Scenario 1: Delay in Design Approval (Week 6)

**Delay:** 1 week

**Impact:** 1 week slack consumed
- Week 7 (RFC) pushed to Week 8
- CAB approval pushed to Week 9
- Pilot start delayed to Week 11 (not Week 10)
- Project end: Week 21 instead of Week 20

**Mitigation:**
- Design review can start earlier (Week 4)
- Get preliminary CAB approval Week 7
- Formal approval Week 8

---

### Scenario 2: Equipment Delivery Late (Week 10 instead of Week 9)

**Delay:** 1 week

**Impact:** Entire Phase 3 delayed 1 week
- Pilot start: Week 11 (not Week 10)
- Production start: Week 13 (not Week 12)
- Project end: Week 21 instead of Week 20
- Cost: ~$50K

**Mitigation:**
- **Week 1:** Confirm delivery addresses with all vendors
- **Week 2:** Get written delivery date commitments
- **Weeks 3-7:** Monitor with weekly vendor calls
- **Week 7:** Have backup equipment source identified
- **Week 8:** If delay likely, trigger contingency + expedite

---

### Scenario 3: AWS Infrastructure Not Ready (Week 8)

**Delay:** 2 weeks

**Impact:** Cannot pilot cloud connectivity Week 11
- Cloud testing pushed to Week 13
- Cloud validation pushed to Week 15
- Might push UAT back (but maybe not critical path)

**Mitigation:**
- **Week 1:** Get AWS TAM assigned
- **Week 2:** Start AWS infrastructure changes immediately
- **Week 4:** Have draft AWS config done
- **Week 6:** Finish AWS config (2 week buffer)
- **Week 8:** AWS ready with 1 week buffer

---

### Scenario 4: Pilot Testing Finds Critical Issue (Week 12)

**Delay:** 2 weeks (for diagnosis & fix)

**Impact:** Production start pushed to Week 14
- Production testing pushed to Week 16
- UAT delayed to Week 17
- Ops handover Week 19
- Project end: Week 22 instead of Week 20

**Mitigation:**
- **Week 11:** Have vendor TAMs on-call during pilot testing
- **Week 11:** Have backup configuration options pre-planned
- **Week 11:** Have escalation path ready (VP approval for fixes)
- **Week 12:** If issue found, determine severity immediately
- **If critical:** Activate contingency procedures

---

## 6. Resource Histogram

### Personnel Utilization Over Time

```
8 FTE |
      |     ▁▁▁                  ▁▁▁▁▁▁▁▁
7 FTE |     █████             ███████████
6 FTE |     █████            ████████████
5 FTE |▁▁▁▁█████▁▁▁▁        ███████████▁▁
4 FTE |██████████████      ███████████████
3 FTE |██████████████      ███████████████
2 FTE |██████████████▁▁▁▁▁█████████████
1 FTE |██████████████████████████████████
      |─────────────────────────────────────
       1  5  10 15 20 Weeks
      
Peak: Week 12-14 (7.5 FTE during production build)
```

### Budget S-Curve (Cumulative Cost Over Time)

```
$900K |                              ╱╱╱╱
      |                        ╱╱╱╱╱╱
$600K |                  ╱╱╱╱╱╱
      |            ╱╱╱╱╱╱
$300K |      ╱╱╱╱╱╱
      |  ╱╱╱╱
    0 |╱─────────────────────────────────
      1  5  10 15 20 Weeks
      
Spending accelerates Weeks 9-14 (equipment delivery + team labor)
```

---

## 7. Bottleneck Analysis

### Primary Bottleneck: Circuit Lead Time

**Problem:** AWS Direct Connect has 6-8 week lead time

**Risk:** Single point of failure

**Mitigation:**
- Order Week 1 (not negotiable)
- Have backup ISP circuit identified
- Expedite process documented ($5K extra = acceptable)
- Weekly vendor follow-up starting Week 2

---

### Secondary Bottleneck: AWS Infrastructure Changes

**Problem:** AWS changes must complete before Week 11 pilot

**Risk:** Delays if AWS TAM unavailable or changes complex

**Mitigation:**
- Get TAM assigned Week 1
- Start changes Week 2 (not Week 7)
- Two-week buffer (finish Week 6, test Week 7-8)
- Have AWS solutions architect on-call

---

### Tertiary Bottleneck: Pilot Testing Sign-Off

**Problem:** If pilot fails testing, entire schedule slips

**Risk:** 1-2 week delay possible

**Mitigation:**
- Have senior engineers sign off (not just QA)
- Pre-test vendor configs in lab Week 10
- Have vendor TAM on-site during pilot Week 11
- Document pass/fail criteria explicitly

---

## 8. Critical Path Reporting Template

### Weekly Status Report (Track Critical Path)

**Report Format:**

```
PROJECT: Data Center Network Modernization
WEEK:    [Current Week]
STATUS:  On Track / At Risk / Behind Schedule

CRITICAL PATH ANALYSIS:
- Current week activity: [What's happening]
- On schedule: YES / NO
- Completion %: [%]
- Variance from plan: [+/- days]

TOP RISKS THIS WEEK:
1. [Risk] - Mitigation: [Action]
2. [Risk] - Mitigation: [Action]
3. [Risk] - Mitigation: [Action]

RESOURCE STATUS:
- Team utilization: [%]
- Budget spent: [$ / $900K]
- Budget variance: [+/- %]

BOTTLENECK ALERTS:
- Circuits: Delivery on track (Week 8)
- AWS: Infrastructure on track (Week 8)
- Equipment: [Status]

NEXT WEEK PRIORITIES:
1. [Action item]
2. [Action item]
3. [Action item]
```

---

## 9. Slack Calculation

### Which Activities Have Float (Delay Buffer)?

**Activities With NO Slack (Critical Path):**
- Week 1: Issue RFQs & order circuits (0 days slack)
- Weeks 2-7: AWS infrastructure (0 days slack after Week 2 start)
- Week 8-9: Equipment delivery (0 days slack)
- Weeks 10-11: Pilot build & testing (0 days slack)
- Weeks 13-14: Production build (0 days slack)
- Weeks 15-16: UAT (0 days slack)

**Activities WITH Slack (Can delay slightly):**

| Activity | Total Duration | Slack | Latest Start |
|----------|---|---|---|
| Design documentation | 6 weeks | 2 weeks | Week 2 |
| Team training prep | 2 weeks | 1 week | Week 7 |
| Receiving area prep | 1 week | 1 week | Week 8 |
| Pilot lab setup | 1 week | 1 week | Week 9 |
| Risk documentation | 2 weeks | 3 weeks | Week 5 |

**Strategy:** Use slack activities to absorb minor delays without affecting end date

---

## 10. Critical Path Checklist

### Weekly Tasks

**Every Monday (Critical Path Review):**
- [ ] Check current week activities on schedule
- [ ] Review next week's critical path items
- [ ] Identify any emerging delays
- [ ] Escalate if variance > 3 days

**Every Friday (Status Report):**
- [ ] Update project schedule with actual progress
- [ ] Calculate new critical path
- [ ] Report any changes to PM
- [ ] Confirm resource availability for next week

**Monthly (Variance Analysis):**
- [ ] Recalculate entire project critical path
- [ ] Identify new bottlenecks
- [ ] Review what-if scenarios
- [ ] Adjust contingency if needed

---

## Related Documentation

- [Complete Project Checklist](../examples/project-checklist.md)
- [Resources & Requirements](resources-requirements.md)
- [Interconnect Deployment Schedule](interconnect-schedule.md)
- [Testing Milestones & Validation](testing-milestones.md)

---

**Last Updated:** December 2026  
**Status:** Reference Documentation  
**Classification:** Internal Use  
**Owner:** Project Manager
