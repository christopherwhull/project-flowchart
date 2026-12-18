# Interconnect Deployment Schedule

## Phased Network Implementation Strategy

Detailed schedule for deploying interconnections between network equipment during the pilot and production phases.

---

## Overview

The interconnect schedule defines the sequence, timing, and testing procedures for each network connection during deployment. This minimizes disruption and allows validation at each step.

**Total Deployment:** 8 weeks (Weeks 9-16)
- **Weeks 9-11:** Pilot interconnects (lab environment)
- **Weeks 12-14:** Production interconnects (staged cutover)
- **Weeks 15-16:** Final validation & acceptance

---

## Critical Path: Circuit & Cloud Orders

### Circuit Ordering Timeline (Pre-Deployment)

⚠️ **CRITICAL:** Circuits must be ordered in **Week 1** (not Week 9)  
Lead time: 6-8 weeks from order to delivery

**Circuit Requirements:**

| Circuit Type | Quantity | Speed | Vendor | Purpose | Lead Time |
|-----------|----------|-------|--------|---------|-----------|
| **AWS Direct Connect** | 1 | 100 Mbps | AWS | Primary cloud link | 4-6 weeks |
| **AWS DX Backup** | 1 | 1 Gbps | ISP (redundant) | Failover to cloud | 2-3 weeks |
| **Internet (DIA)** | 1 | 10 Gbps | ISP | General internet | 2-4 weeks |
| **MPLS Private Line** | 1 | 1 Gbps | ISP | On-prem site links | 3-5 weeks |

**Ordering Schedule:**
- **Week 1:** Submit orders for all circuits
- **Week 2:** Confirm order acceptance & port assignments
- **Week 3-7:** Monitor provisioning progress
- **Week 8:** Confirm delivery dates (must arrive Week 9)
- **Week 9:** Circuits delivered to data center

**If Circuits Delayed Beyond Week 9:**
- Delay entire Phase 3 (Implement & Validate)
- Escalate to sponsor immediately
- Activate contingency ISP options

---

### Cloud Change Management (Weeks 1-8)

⚠️ **CRITICAL:** AWS infrastructure changes required BEFORE Week 15 production interconnect

**AWS Changes Required:**

| Change | Detail | Owner | Timeline | Sign-off |
|--------|--------|-------|----------|----------|
| **VPC Configuration** | Create/modify VPC for on-prem connectivity | Cloud Arch | Week 2-3 | Cloud Lead |
| **Direct Connect VIF** | Create Virtual Interface (VIF) on AWS side | AWS TAM | Week 3 | AWS TAM |
| **Route53 Setup** | DNS failover & health checks | Cloud Ops | Week 4 | Cloud Ops |
| **Security Groups** | Inbound rules for on-prem CIDR | Security | Week 5 | Security Lead |
| **NAT Gateways** | Configure for outbound traffic | Cloud Ops | Week 6 | Cloud Ops |
| **BGP Configuration** | BGP ASN, route propagation | Cloud Arch | Week 7 | Cloud Arch |
| **Testing Schedule** | Pilot testing (Week 11), Production (Week 15) | Cloud Ops | Week 8-15 | Cloud Ops |
| **Monitoring Setup** | CloudWatch, SNS alerts for connectivity | Cloud Ops | Week 7-8 | Cloud Ops |

**Cloud Change Authority:** AWS Technical Account Manager (TAM)

**Change Freeze:** No AWS changes Week 14-16 (pre-cutover)

---

### Resources Required for Interconnect

---

## Phase 1: Pilot Interconnects (Weeks 10-11)

### Stage 1A: Spine Switch Interconnection (Week 10, Day 1-2)

**Equipment:** Arista DCS-7280SE48.6 Spines (2 units)

**Interconnection Sequence:**

```
Spine-01                          Spine-02
  Port 1 ←→ 100G fiber ←→ Port 1
  Port 2 ←→ 100G fiber ←→ Port 2
  Port 3 ←→ 100G fiber ←→ Port 3
  Port 4 ←→ 100G fiber ←→ Port 4
  
Total: 4× 100G links = 400 Gbps aggregate
```

**Testing After Interconnection:**
- [ ] Link up status confirmed
- [ ] BGP peering established
- [ ] Zero routing loops detected
- [ ] Latency between spines < 0.5ms
- [ ] Throughput test: 400 Gbps aggregate
- [ ] Failover test: Disable one link, verify reroute

**Success Criteria:** All links operational, BGP stable, latency target met

---

### Stage 1B: Leaf-to-Spine Interconnection (Week 10, Day 3-5)

**Equipment:** Arista DCS-7050SX3-48YC8 Leaves (4 units) → Spines (2 units)

**Interconnection Sequence:**

```
Spine-01                                 Spine-02
  Port 5-8 ←→ 100G ←→ Leaf-01 Ports 1-4
  Port 9-12 ←→ 100G ←→ Leaf-02 Ports 1-4
  Port 13-16 ←→ 100G ←→ Leaf-03 Ports 1-4
  Port 17-20 ←→ 100G ←→ Leaf-04 Ports 1-4

Also Spine-02 (redundancy):
  Port 5-8 ←→ 100G ←→ Leaf-01 Ports 5-8
  Port 9-12 ←→ 100G ←→ Leaf-02 Ports 5-8
  ... etc
  
Total: 16× 100G links = 1.6 Tbps core fabric
```

**Testing After Each Leaf Connection:**
- [ ] Link up status confirmed
- [ ] BGP neighbors established
- [ ] Latency Leaf → Spine < 1ms
- [ ] Throughput per leaf: 800 Gbps (4×100G×2 spines)
- [ ] No BGP convergence delays (< 2 seconds if link fails)

**Success Criteria:** All leaves connected, fabric stable, equal-cost multipath (ECMP) working

**Deployment Sequence (minimize disruption):**
1. Connect Leaf-01 (non-critical test servers)
2. Validate, then connect Leaf-02
3. Validate, then connect Leaf-03
4. Validate, then connect Leaf-04

---

### Stage 1C: Load Balancer Interconnection (Week 11, Day 1-2)

**Equipment:** F5 BIG-IP 12800 vCMP (1 unit, HA pair with software)

**Interconnection Sequence:**

```
                F5 LB (HA)
        10 × 100G ports
        |
Spine-01 & Spine-02
  Ports 21-25 ←→ 100G ←→ F5 HA-01
  Ports 26-30 ←→ 100G ←→ F5 HA-02
  
Total: 10× 100G links = 1 Tbps bandwidth to LB
```

**Testing After Interconnection:**
- [ ] HA pair synchronized
- [ ] Virtual IPs reachable from both spines
- [ ] Failover between HA nodes (< 1 second)
- [ ] Load distribution across links
- [ ] Connection persistence validated

**Success Criteria:** F5 operational, HA working, connections maintained during failover

---

### Stage 1D: Firewall Interconnection (Week 11, Day 3-5)

**Equipment:** Palo Alto PA-5440 (HA Pair, 2 units)

**Interconnection Sequence:**

```
Spine-01 & Spine-02
  Ports 31-35 ←→ 100G ←→ Firewall-01 (HA primary)
  Ports 36-40 ←→ 100G ←→ Firewall-02 (HA secondary)
  
F5 LB (behind firewalls)
  Firewall-01 Ports 11-15 ←→ 100G ←→ F5 LB internal

Total: 10× 100G links from core = 1 Tbps
```

**Testing After Interconnection:**
- [ ] HA pair synchronized
- [ ] Traffic flows through active firewall
- [ ] Failover to secondary (< 1 second)
- [ ] DPI (Deep Packet Inspection) working
- [ ] Threat detection operational
- [ ] Logging & alerting active

**Success Criteria:** Firewalls operational, HA working, threat detection validated

---

### Stage 1E: Cloud Connectivity (Week 11, Day 5)

**Equipment:** AWS VPN / Direct Connect via Firewall

**Interconnection Sequence:**

```
Data Center Network
    ↓
Firewall (HA)
    ↓
  AWS Direct Connect / VPN Tunnel
    ↓
AWS VPC
  - Application tier
  - Database tier (read-only replica)
```

**Testing After Interconnection:**
- [ ] VPN tunnel stable (IPSec established)
- [ ] Ping AWS instances from on-prem (latency < 50ms)
- [ ] Throughput test on-prem ↔ AWS (> 900 Mbps on 1G link)
- [ ] Failover to backup tunnel
- [ ] Routing failback automatic

**Success Criteria:** Cloud connectivity working, latency target met, redundancy validated

---

## Phase 2: Production Interconnects (Weeks 12-14)

### Production Timeline

**Week 12:** Parallel production build (while pilot running)

**Week 13:** Production equipment interconnection (same sequence as pilot)

**Week 14:** Production validation & optimization

---

### Production Stage 1: Spine Interconnection (Week 13, Day 1-2)

**Same as Pilot Stage 1A**
- 4× 100G links between Spines
- BGP peering
- Link validation

**Success Criteria:** Spines operational, ready for leaf connectivity

---

### Production Stage 2: Leaf Interconnection (Week 13, Day 3 - Week 14, Day 1)

**Same topology as Pilot Stage 1B**
- 16× 100G links (Leaves to Spines)
- Equal-cost multipath (ECMP)
- Per-leaf validation before proceeding

**Deployment Sequence (minimize disruption):**
1. Leaf-01 (Day 3)
2. Leaf-02 (Day 4)
3. Leaf-03 (Day 5)
4. Leaf-04 (Week 14, Day 1)

**Testing Between Each Leaf:**
- Wait 30 minutes after each connection
- Verify BGP stability
- Run throughput test
- Confirm no flapping links
- Proceed only if green

---

### Production Stage 3: Load Balancer & Firewall (Week 14, Day 2-3)

**F5 & Palo Alto interconnection**

Same procedure as pilot, but on production equipment:
- F5 HA pair validation
- Firewall HA pair validation
- DPI performance testing
- Failover procedures

---

### Production Stage 4: Cloud Connectivity (Week 14, Day 4-5)

**AWS interconnection production**

- Primary VPN/Direct Connect up
- Secondary backup connection
- Automatic failover testing
- Latency/throughput validation

**Success Criteria:** Redundant cloud connectivity, all services validated

---

## Contingency Procedures

### Link Failure During Deployment

**If a link fails during interconnection:**

1. Immediate Actions (< 1 min):
   - Alert PM & team
   - Verify no production impact
   - Document link/transceiver info

2. Diagnosis (1-5 min):
   - Check transceiver (optical power)
   - Check port configuration
   - Verify fiber connection

3. Recovery (5-30 min):
   - If transceiver issue: Swap spare
   - If fiber issue: Re-terminate or replace cable
   - If port issue: Use alternative port

4. Re-testing (30+ min):
   - Link up validation
   - Routing convergence check
   - Throughput verification

**If > 1 hour to restore:**
   - Escalate to sponsor
   - Delay subsequent interconnects by 1 day minimum
   - Investigate root cause

---

### BGP Convergence Issues

**If BGP neighbors don't establish:**

1. Check BGP configuration on both sides
2. Verify IP addresses match
3. Test ping between neighbors
4. Clear BGP session and re-establish
5. Monitor convergence time (target: < 5 seconds)

**If convergence > 30 seconds:**
   - Investigate routing loop possibility
   - Check for configuration conflicts
   - Contact vendor support

---

### Performance Below Target

**If throughput test fails:**

1. Run single-stream test (rule out bandwidth aggregation issues)
2. Check buffer overflows on switches
3. Verify optical signal strength (QSFP power levels)
4. Check for packet retransmissions
5. Consider tuning TCP window size (may help long-distance links)

**If latency > target:**

1. Measure end-to-end latency (don't assume switch latency is issue)
2. Check for buffering in intermediate devices
3. Verify jumbo frames enabled (if applicable)
4. Contact vendor if suspect hardware issue

---

## Rollback Procedures

### By-Stage Rollback

**If a stage fails validation:**

1. Disconnect newly added interconnects
2. Revert to previous known-good configuration
3. Investigate root cause
4. Fix issue (usually configuration)
5. Re-test in controlled manner
6. Proceed only when issue understood & resolved

**Estimated Rollback Time:** 15-30 minutes per stage

---

### Full Rollback (Back to Baseline)

**If entire production deployment has critical failure:**

1. Isolate new network from production traffic
2. Restore previous network configuration
3. Verify production services restored
4. Investigate failure thoroughly before retry

**Estimated Rollback Time:** 1-2 hours

**Decision Authority:** VP Infrastructure + PM

---

## Monitoring During Interconnection

### Real-Time Metrics to Watch

**During each interconnect stage:**

| Metric | Good | Warning | Critical |
|--------|------|---------|----------|
| Link Status | UP | Flapping | DOWN |
| BGP Status | Established | Connecting | Failed |
| Latency | < 1ms | 1-5ms | > 5ms |
| Jitter | < 0.1ms | 0.1-0.5ms | > 0.5ms |
| Packet Loss | 0% | 0-0.001% | > 0.001% |
| CPU % | < 30% | 30-60% | > 60% |

---

## Post-Interconnection Validation

### Immediate (5 minutes after last link connected)

- [ ] All links UP
- [ ] BGP neighbors ESTABLISHED
- [ ] No syslog errors or warnings
- [ ] Monitoring dashboard green

### Short-term (30 minutes)

- [ ] Throughput test passed
- [ ] Latency within target
- [ ] No BGP flapping
- [ ] No link errors accumulating

### Medium-term (4 hours)

- [ ] Sustained traffic patterns normal
- [ ] No anomalies in traffic engineering
- [ ] Failover tested & working
- [ ] Performance trending stable

---

## Checklist: Interconnect Deployment

### Pre-Deployment
- [ ] All equipment unboxed & tested
- [ ] Cables cut to length & labeled
- [ ] Transceivers installed & tested
- [ ] Configuration reviewed & validated
- [ ] Team briefed & ready

### During Deployment (Per Stage)
- [ ] Cables connected
- [ ] Link status verified UP
- [ ] Configuration applied
- [ ] BGP neighbors check
- [ ] Throughput test run
- [ ] Results documented

### Post-Deployment (Entire Phase)
- [ ] All stages completed per schedule
- [ ] All success criteria met
- [ ] Gate sign-off obtained
- [ ] Performance baseline recorded
- [ ] Team released to next phase

---

---

## Resources Required for Interconnect Success

### Physical Resources

**Network Equipment:**
- [ ] Arista Spine switches (2×) + Leaf switches (4×)
- [ ] F5 BIG-IP load balancer (HA pair)
- [ ] Palo Alto firewalls (HA pair, 2×)
- [ ] 100G transceivers (48 total)
- [ ] Fiber optic cables (cut to length, labeled)
- [ ] Copper patch cables (Cat 6A)
- [ ] Power distribution units (PDUs)
- [ ] Rack space (2× 42U racks)

**Testing Equipment:**
- [ ] Network analyzer (optional, for detailed testing)
- [ ] Optical power meter (for QSFP diagnostics)
- [ ] iPerf3 tool (throughput testing)
- [ ] Netflow collector (traffic analysis)
- [ ] Packet capture tools (tcpdump/Wireshark)

### Telecommunications Resources

**Circuits (Pre-ordered Week 1):**
- [ ] AWS Direct Connect (100 Mbps) — 6-8 week lead time
- [ ] AWS DX Backup (1 Gbps) — 2-3 week lead time
- [ ] Internet DIA (10 Gbps) — 2-4 week lead time
- [ ] MPLS private line (1 Gbps) — 3-5 week lead time

**Circuit Verification Before Week 9:**
- [ ] All circuits scheduled for delivery
- [ ] Port assignments confirmed
- [ ] Termination locations verified
- [ ] Backup options if primary delayed

### Cloud Infrastructure Changes

**AWS Preparation (Weeks 1-8):**
- [ ] VPC created/modified for on-prem connectivity
- [ ] Direct Connect VIF provisioned
- [ ] Route53 DNS failover configured
- [ ] Security groups allow on-prem CIDR
- [ ] NAT gateways configured
- [ ] BGP settings configured (ASN, route propagation)
- [ ] CloudWatch monitoring enabled
- [ ] SNS alerts set up for outages

**AWS Sign-off Before Week 11 Pilot:**
- [ ] AWS TAM confirms all changes ready
- [ ] Pilot testing plan reviewed
- [ ] Production timeline confirmed
- [ ] Contingency procedures documented

### Team & Skills

**Key Personnel:**
- [ ] Network Architect (design lead)
- [ ] Senior Network Engineer (implementation lead)
- [ ] 2× Network Engineers (support)
- [ ] QA Engineer (testing)
- [ ] Cloud Operations lead (AWS coordination)
- [ ] Project Manager (oversight)

**Skills Required:**
- [ ] Arista EOS configuration
- [ ] BGP routing protocol
- [ ] AWS networking & Direct Connect
- [ ] F5 load balancing
- [ ] Palo Alto firewall configuration
- [ ] Network testing & troubleshooting

### Documentation Required

**Before Deployment:**
- [ ] Final design diagrams (topology)
- [ ] BGP configuration documentation
- [ ] Security policy documentation
- [ ] Testing procedures & checklists
- [ ] Rollback procedures
- [ ] Emergency contacts list

**During Deployment:**
- [ ] Link status logs (each interconnect stage)
- [ ] BGP neighbor status records
- [ ] Throughput test results
- [ ] Issues & resolutions log

**After Deployment:**
- [ ] As-built documentation
- [ ] Performance baseline report
- [ ] Lessons learned summary
- [ ] Operational handover package

### Time & Schedule

**Pre-Deployment (Weeks 1-8):**
- 15 hours: AWS infrastructure changes
- 10 hours: Circuit coordination & follow-up
- 5 hours: Final documentation & testing prep

**Deployment (Weeks 9-16):**
- 40 hours: Pilot interconnects & testing
- 60 hours: Production interconnects & testing
- 20 hours: Validation & sign-offs

**Total Effort:** ~150 person-hours

### Budget for Interconnect Phase

| Item | Cost | Notes |
|------|------|-------|
| AWS Direct Connect (1st month) | $0.30/hour | 730 hrs/month = $219/month ongoing |
| AWS DX Backup ISP Circuit | $3,000/month | 1 Gbps redundancy |
| Internet DIA (10 Gbps) | $5,000/month | General internet uplink |
| MPLS Private Line | $2,000/month | Site interconnection |
| Contingency | $5,000 | Emergency changes/expedite fees |
| **Monthly Recurring (Circuits Only)** | **$10,219/month** | Ongoing after deployment |

---

## Success Checklist: Pre-Interconnect Readiness

### Week 1 (Order Circuits)
- [ ] All circuit orders submitted
- [ ] Lead times confirmed
- [ ] Delivery addresses provided
- [ ] Contact info for delivery coordination

### Weeks 2-8 (Prepare AWS & Lab)
- [ ] AWS VPC configuration complete
- [ ] Direct Connect VIF created
- [ ] Security groups updated
- [ ] BGP configuration documented
- [ ] Pilot lab environment ready
- [ ] Testing tools installed & validated

### Week 9 (Equipment Arrival)
- [ ] All equipment received & inspected
- [ ] Circuits delivered to data center
- [ ] Transceivers installed
- [ ] Cables cut to length
- [ ] Power connections ready

### Week 10 (Pilot Ready)
- [ ] Pilot interconnects can begin
- [ ] Monitoring active
- [ ] Team briefed & ready
- [ ] Contingency procedures reviewed

---

## Related Documentation

- [Interconnect Deployment Skill](interconnect-deployment-skill.md) — Reusable framework for planning interconnect deployments
- [Complete Project Checklist](../examples/project-checklist.md)
- [Testing Milestones & Validation](testing-milestones.md)
- [Network Switchport & Optics Tracker](https://claude.ai/artifact/6vMHURNeM8NetADkVestq6)
- [Data Center Modernization Example](../examples/data-center-modernization.md)
- [Bill of Materials & Procurement Plan](../examples/procurement-bom.md)

---

**Last Updated:** December 2026  
**Status:** Reference Documentation  
**Classification:** Internal Use  
**Critical Path:** Circuit ordering (Week 1) → AWS changes (Weeks 1-8) → Interconnect deployment (Weeks 9-16)
