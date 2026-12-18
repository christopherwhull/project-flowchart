# Hardware Tracking & Labor Hour Consumption

## Equipment Delivery, Installation, and Resource Allocation Across Timeline

This guide tracks hardware delivery, installation procedures, and shows when project labor hours are consumed across the 20-week timeline.

---

## CRITICAL: PARALLEL WORK STREAMS REQUIRED

### ⚠️ Sequential Work = Project Failure

**This project CANNOT be completed on time if any team is idle waiting for another team to finish.**

### Mandatory Parallel Work Streams

**Stream 1: Design & Planning (Weeks 1-6)**
- Network Architect: Architecture design
- Solutions Architect: AIA development (simultaneously)
- QA Engineer: Test planning
- PM: Procurement & change management
- **CANNOT WAIT:** All 4 teams working simultaneously

**Stream 2: Procurement (Weeks 1-8)**
- Procurement: Equipment sourcing
- PM: Vendor management
- Finance: Budget approval
- **PARALLEL with Stream 1:** While design happening, procure equipment

**Stream 3: AWS Infrastructure (Weeks 1-8)**
- Cloud Architect: AWS infrastructure changes
- AWS TAM: Configuration support
- **PARALLEL with Streams 1-2:** While team designs/procures, AWS preps cloud side

**Stream 4: Pilot Build (Weeks 10-11)**
- Senior Network Engineer: Equipment installation
- QA Engineer: Testing in parallel (not waiting for 100% complete)
- **PARALLEL:** While Sr. Eng installs, QA prepares test cases

**Stream 5: Production Build (Weeks 13-14)**
- Same parallel as Stream 4
- **CANNOT SEQUENTIAL:** Production must start DURING pilot testing (not after)

**Stream 6: Ops Handover (Weeks 17-20)**
- Ops team: Learning/training
- PM: Documentation
- Senior Eng: Knowledge transfer
- **PARALLEL:** All happening simultaneously

### Resource Allocation Rules

```
❌ WRONG (Sequential):
  Week 1-6:   Architect working (Sr. Eng idle)
  Week 10-11: Sr. Eng working (Architect idle)
  
✅ CORRECT (Parallel):
  Week 1-6:   Architect + Sr. Eng both working
              (Sr. Eng doing other tasks/prep)
  Week 10-11: Sr. Eng + Architect both working
              (Architect doing other tasks/oversight)
```

---

## 1. Hardware Delivery Timeline

### Expected Delivery Schedule

| Equipment | Supplier | Order Week | Lead Time | Expected Week | Buffer |
|-----------|----------|-----------|-----------|---------------|--------|
| **Arista Switches** | Arista | Week 1 | 8 weeks | Week 9 | 0 days |
| **F5 Load Balancer** | F5 Networks | Week 1 | 6 weeks | Week 7-8 | 1 week |
| **Palo Alto Firewalls** | Palo Alto | Week 1 | 6 weeks | Week 7-8 | 1 week |
| **Transceivers (DR)** | Arista | Week 1 | In stock | Week 2-3 | N/A |
| **Transceivers (LR)** | Arista | Week 1 | 2-3 weeks | Week 3-4 | 4-5 weeks |
| **Infrastructure** | Various | Week 1 | 2-6 weeks | Week 3-7 | 1-3 weeks |
| **Cables & Cabling** | Various | Week 1 | 2-4 weeks | Week 3-5 | 4-6 weeks |

### Receiving & Inspection Procedure

**Upon Delivery (Week 9):**

```
Equipment Arrives
       ↓
Step 1: Receiving Sign-Off (1 hour)
  - Confirm shipment quantity
  - Check for visible damage
  - Verify bill of lading
       ↓
Step 2: Initial Inspection (2 hours)
  - Unbox all equipment
  - Verify serial numbers
  - Check for shipping damage
  - Document any issues
       ↓
Step 3: DOA Testing (4 hours)
  - Power on each unit
  - Verify fans/lights
  - Check ports (visual only)
  - Confirm no obvious defects
       ↓
Step 4: Documentation (1 hour)
  - File warranties
  - Record serial numbers
  - Create equipment inventory
  - Secure in storage
       ↓
Complete: Equipment Ready for Burn-In (8 hours total)
```

**Receiving Checklist:**
- [ ] Delivery notification received
- [ ] Physical receipt confirmed
- [ ] Damage assessment (none/minor/major)
- [ ] Serial numbers verified
- [ ] Quantity verification
- [ ] Receiving report signed
- [ ] Insurance claim if damaged
- [ ] Storage location assigned
- [ ] Handoff to engineering

---

## 2. Hardware Burn-In & Rack & Stack

### Burn-In Procedures (Pre-Installation)

**Duration:** 24-72 hours per equipment set

**Procedure:**

```
Week 10 (Day 1-3): Burn-In Phase

Equipment Setup (4 hours)
  - Power connections
  - Console cable connections
  - Fans running
  - Temperature monitoring
       ↓
Automated Testing (72 hours continuous)
  - LED monitoring (all green)
  - Temperature sensors (normal)
  - Log collection for errors
       ↓
Post-Burn-In Inspection (2 hours)
  - Review system logs (no errors)
  - Check for thermal issues
  - Verify all ports accessible
  - Sign-off for rack installation

Total Hours: 6-8 hours direct labor + 72 hours equipment runtime
```

### Rack & Stack Installation

**Timeline:** Weeks 10-11 (Pilot) and Weeks 13-14 (Production)

**Hour Consumption per Switch:**

| Task | Hours | Notes |
|------|-------|-------|
| Rack mount | 1.5 | Physical installation |
| Power connections | 1.0 | PDU setup, verify power |
| Console connections | 0.5 | Serial/USB to laptop |
| Network cables | 2.0 | Fiber management, labeling |
| Initial config | 1.5 | IP address, management |
| Testing | 1.0 | Ping tests, link status |
| **Total per switch** | **7.5 hours** | 1 day per switch |

**Pilot Installation (Week 10-11):**
- 2 Spine switches: 15 hours
- 4 Leaf switches: 30 hours
- 1 F5 Load Balancer: 8 hours
- 1 Palo Alto Firewall: 8 hours
- **Total: 61 hours** (8 days × 7-8 hours/day)

**Production Installation (Week 13-14):**
- Same as pilot: 61 hours

---

## 3. Labor Hour Consumption Chart

### Total Project Hours by Week

```
Week  Phase           Hours  Team      Activity
────────────────────────────────────────────────────────
1     Design          40     Arch, PM  Kickoff, RFQs, planning
2     Design          48     Arch, PM  Design start, quotes
3     Design          44     Arch, QA  Design, PO issuance
4     Design          44     Arch, QA  Design documentation
5     Design          44     Arch+     Design + AIA complete
6     Design          40     Arch, PM  Design approval gate

7     Authorize       32     PM, Ops   RFC creation
8     Authorize       32     PM, CAB   Change approval

9     Implement       56     SenEng    Equipment arrival, inspection
10    Implement       80     SenEng+   Pilot build, burn-in
11    Implement       80     SenEng+   Pilot installation
12    Implement       88     All       Pilot testing, sign-off

13    Implement       96     SenEng+   Production build
14    Implement       96     SenEng+   Production installation

15    Implement       72     QA, Arch  Production UAT testing
16    Implement       64     QA, PM    Acceptance, sign-off

17    Transition      56     Ops, PM   Operations handover
18    Transition      40     Ops, PM   Training complete
19    Transition      32     PM        Lessons learned
20    Transition      24     PM        Closure

────────────────────────────────────────────────────────
      TOTAL:        1,088    6.5 FTE  20 weeks
```

### Labor Hours by Person/Role

**Network Architect (1.0 FTE = 160 hrs/week × 20 = 3,200 possible)**
```
Week  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20  Total
Hrs  40 48 44 44 44 40  8  8  0  0  0  0  0  0  8  8  0  0  0  0 → 352 hrs
% Usage: 11% across full project, 100% Weeks 1-6 (design lead)
```

**Senior Network Engineer (1.0 FTE)**
```
Week  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20  Total
Hrs   0  0  0  0  0  0  0  0 56 80 80 40 96 96 32  0  0  0  0  0 → 480 hrs
% Usage: 15% across full project, 100% Weeks 9-14 (implementation lead)
```

**QA/Test Engineer (1.0 FTE)**
```
Week  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20  Total
Hrs  16 16 16 16 16 16  0  0  0 40 40 48 32 32 40 64  0  0  0  0 → 352 hrs
% Usage: 11% across full project, 100% Weeks 10-16 (testing lead)
```

**Project Manager (1.0 FTE)**
```
Week  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20  Total
Hrs  24 24 24 24 24 24 16 16 24 24 24 24 24 24 24 24 32 32 24 24 → 480 hrs
% Usage: 15% across full project, consistent presence (oversight)
```

---

## 4. Hour Consumption Timeline Graph

### Stacked Area Chart (All Roles)

```
Hours
 180 |                              ╱╲    ╱╲
     |                            ╱╱  ╲  ╱  ╲
 160 |                          ╱╱      ╲╱
     |                        ╱╱
 140 |                      ╱╱
     |                    ╱╱
 120 |                  ╱╱
     |     ▁▁▁▁▁▁▁▁▁╱╱
 100 |   ▁▁█████████
     |  ▁█████████
  80 | ▁█████████              ╱╱╱╱╱╱
     |▁█████████            ╱╱╱
  60 |████████           ╱╱╱
     |████████         ╱╱╱
  40 |████████       ╱╱╱
     |████████      ╱
  20 |████████     ╱
     |
   0 |_____________________________________________
     1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20
     Weeks

Peak hours: Weeks 13-14 (production build, 96 hrs/week)
Baseline: Weeks 1-6 (design, ~44 hrs/week)
```

### Cumulative Hours (Project Burn-Down)

```
Cumulative Hours Spent
 1,088 |                                    ╱╱╱╱╱╱
       |                              ╱╱╱╱╱
       |                        ╱╱╱╱╱
   816 |                  ╱╱╱╱╱
       |            ╱╱╱╱╱
   544 |      ╱╱╱╱╱
       |  ╱╱╱
   272 |╱
       |
     0 |_______________________________
       1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20
       
Spending rate accelerates Weeks 9-14 (peak implementation)
Tapers Weeks 17-20 (closure)
```

---

## 5. Hardware Installation Schedule with Hours

### Week-by-Week Hardware Activity

**Week 9: Equipment Arrival**
- Hours: 56 (receiving + inspection)
- Activities:
  - Receiving & sign-off (8 hrs)
  - DOA testing (12 hrs)
  - Inventory & documentation (4 hrs)
  - Storage & staging (8 hrs)
  - Burn-in setup (24 hrs)

**Week 10: Pilot Rack & Stack**
- Hours: 80
- Activities:
  - Burn-in monitoring (ongoing, 8 hrs oversight)
  - Rack preparation (4 hrs)
  - Spine switch installation (15 hrs)
  - Leaf switch installation (30 hrs)
  - Load balancer setup (8 hrs)
  - Console/network setup (12 hrs)
  - Testing & validation (3 hrs)

**Week 11: Pilot Installation Complete**
- Hours: 80
- Activities:
  - Firewall installation (8 hrs)
  - Cable management (8 hrs)
  - Configuration baseline (12 hrs)
  - BGP peering setup (16 hrs)
  - Performance baseline testing (12 hrs)
  - Sign-off & documentation (8 hrs)
  - Contingency buffer (16 hrs)

**Week 13-14: Production Rack & Stack** (Same as Weeks 10-11)
- Hours: 96 each week (61 hrs installation + 35 hrs testing/config)
- **Peak labor weeks:** 96 hours combined

---

## 6. Hardware Licensing & Burn-In Tracking

### License Activation Timeline

| Equipment | License Type | Activation | Deadline | Status |
|-----------|---|---|---|---|
| Arista Spines | EOS Software | Upon boot | Day 1 | Critical |
| F5 Load Balancer | LTM License | Within 24hr | Week 10 | Critical |
| F5 ATP License | 1-year subscription | Upon activation | Day 1 | Important |
| Palo Alto FW | PAN-OS License | Upon boot | Day 1 | Critical |
| Threat License | 1-year subscription | Upon activation | Week 10 | Important |

**Activation Procedure (4 hours per equipment set):**
1. Record serial numbers (30 min)
2. Access vendor portal (15 min)
3. Enter activation codes (15 min)
4. Verify license status (30 min)
5. Test licensed features (1 hour)

---

## 7. Hardware Burn-In Success Criteria

### Pass/Fail Checklist

**Equipment Powers On:**
- [ ] All fans spinning normally
- [ ] LEDs status normal (no errors)
- [ ] Temperature sensors reading < 50°C
- [ ] No burning smell or smoke

**24-Hour Burn-In (Continuous Operation):**
- [ ] No thermal throttling
- [ ] No crash logs or error messages
- [ ] All ports responsive to polling
- [ ] Memory/CPU usage stable

**72-Hour Burn-In (Extended):**
- [ ] Zero system crashes
- [ ] Zero unresponsive interfaces
- [ ] Consistent performance
- [ ] Log files normal (no errors)

**If Burn-In Fails:**
- Immediately open RMA with vendor
- Activate backup equipment
- Delay pilot by 1 week minimum

---

## 8. Installation Sign-Off Template

### Hardware Installation Completion Report

```
EQUIPMENT INSTALLATION COMPLETION REPORT
Project: Data Center Network Modernization
Week: [Week #]
Equipment: [Arista Spine-01 / F5 LB / PA Firewall / etc]
Installed By: [Name]
Installation Date: [Date]
Hours Spent: [X hours]

PHYSICAL INSTALLATION:
✓ Rack mounted securely
✓ Power connections verified (input + backup)
✓ Ground connections verified
✓ All cables labeled and organized
✓ Fiber optic connections clean

INITIAL CONFIGURATION:
✓ Management IP configured
✓ Console access verified
✓ SSH access confirmed
✓ NTP time synchronized
✓ License activated successfully

TESTING:
✓ All interfaces accessible
✓ Latency to other devices < 1ms
✓ Throughput on 1G test > 950 Mbps
✓ No errors in system logs
✓ Failover test successful (if HA)

SIGN-OFF:
Installed by: __________________ Date: ________
Verified by: ___________________ Date: ________
Approved by: __________________ Date: ________

Next Step: Proceed to [next equipment] or [next phase]
```

---

## 9. Labor Hours Summary Table

### Total Hours by Phase

| Phase | Duration | Total Hours | Avg/Week | Peak Week | Team Size |
|-------|----------|-------------|----------|-----------|-----------|
| Govern & Design | 6 weeks | 260 hrs | 43 hrs | Week 2 (48) | 2.5 FTE |
| Authorize Change | 2 weeks | 64 hrs | 32 hrs | Week 7 (32) | 1.0 FTE |
| Implement & Validate | 8 weeks | 696 hrs | 87 hrs | Week 14 (96) | 4.5 FTE |
| Transition & Improve | 4 weeks | 152 hrs | 38 hrs | Week 17 (56) | 2.0 FTE |
| **TOTAL** | **20 weeks** | **1,088 hrs** | **54 hrs** | **Week 14** | **6.5 FTE** |

### Cost Summary (Labor Only)

```
Phase 1: 260 hrs × $165/hr = $42,900
Phase 2: 64 hrs × $165/hr = $10,560
Phase 3: 696 hrs × $165/hr = $114,840
Phase 4: 152 hrs × $165/hr = $25,080

TOTAL LABOR: $193,380
(Plus consulting, training, management: +$246,620)
TOTAL PROJECT: $440,000 personnel cost
```

---

## 10. Hardware Tracking Checklist

### Weekly Checklist (Updated Every Friday)

- [ ] All ordered equipment on track for delivery?
- [ ] Any DOA (Dead On Arrival) claims filed?
- [ ] Burn-in procedures running on schedule?
- [ ] Installation hours tracking to plan?
- [ ] All licenses activated successfully?
- [ ] Hardware sign-offs complete?
- [ ] No safety incidents or concerns?
- [ ] Next week equipment ready?

---

## Related Documentation

- [Complete Project Checklist](../examples/project-checklist.md)
- [Critical Path Analysis](critical-path-analysis.md)
- [Resources & Requirements](resources-requirements.md)
- [Interconnect Deployment Schedule](interconnect-schedule.md)

---

**Last Updated:** December 2026  
**Status:** Reference Documentation  
**Classification:** Internal Use  
**Owner:** Project Manager / Senior Network Engineer
