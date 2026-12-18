# Testing Milestones & Validation Framework

## Comprehensive Testing Strategy for Network Infrastructure Projects

This guide defines testing phases, validation criteria, and sign-off procedures aligned with the ITIL 4 project flowchart.

> **NEW:** See [Testing Milestones Framework (Comprehensive)](testing-milestones-framework.md) for detailed client-owned testing methodology with PM-driven execution tracking, 8 test types, templates, and sign-off procedures.

---

## 1. Testing Phases & Timeline

### Phase 1: Govern & Design (Weeks 1-6)
**Testing Activity:** Specification Review & Testability Assessment

- Design review for testability
- Identify test points & measurement locations
- Define success criteria & acceptance thresholds
- Plan test equipment & tools
- **Deliverable:** Test Plan document

### Phase 2: Authorize Change (Weeks 7-8)
**Testing Activity:** Test Environment Setup & Readiness

- Establish lab/pilot test environment
- Configure monitoring & instrumentation
- Prepare test tools & licenses
- Create test scripts & procedures
- **Deliverable:** Test environment ready, tools validated

### Phase 3: Implement & Validate (Weeks 9-16)
**Testing Activity:** Pilot Testing → Production Testing → UAT → Acceptance

- Week 10-11: Pilot testing (non-production)
- Week 12: Pilot sign-off & readiness gate
- Week 13-15: Production build & integration testing
- Week 16: UAT & acceptance testing
- **Deliverable:** UAT sign-off, acceptance criteria met

### Phase 4: Transition & Improve (Weeks 17-20)
**Testing Activity:** Operational Validation & Monitoring

- Operational readiness validation
- Baseline performance monitoring
- Incident response testing
- **Deliverable:** Operational handover sign-off

---

## 2. Testing Milestones (12 Total)

### Milestone 1: Pilot Build Complete (Week 11)
**What:** Test environment fully operational with all new equipment

**Success Criteria:**
- All switches configured & accessible
- Load balancer HA pair validated
- Firewalls in defensive mode, no blocking
- Network paths up & routing working
- Monitoring & alerting operational

**Sign-off:** Senior Network Engineer, QA Lead

---

### Milestone 2: Pilot Testing Complete (Week 12)
**What:** All pilot-phase tests executed & passed

**Success Criteria:**
- Performance baseline established
- Security validation complete
- Failover procedures tested
- Cloud connectivity validated
- Zero critical/high findings

**Sign-off:** QA Lead, Security Team

---

### Milestone 3: Production Build Complete (Week 15)
**What:** Production equipment fully configured, ready for testing

**Success Criteria:**
- All 6 switches configured (spines + leaves)
- Load balancer production setup complete
- Firewall HA pair production ready
- Security policies in place
- Monitoring for production thresholds

**Sign-off:** Senior Network Engineer

---

### Milestone 4: Acceptance Tests Passed (Week 16)
**What:** All UAT & acceptance criteria met

**Success Criteria:**
- 95%+ test pass rate
- Performance meets/exceeds targets
- Security posture validated
- Cloud/on-prem integration working
- Operations ready for support

**Sign-off:** QA Lead, Cloud Ops, App Teams

---

## 3. Performance Baseline & Testing

### Latency Testing

**Measurement Points:**
- Core-to-Core (Spine-to-Spine): Target < 1ms
- Core-to-Leaf: Target < 2ms
- Leaf-to-Server: Target < 5ms
- Server-to-Cloud: Target < 50ms

**Testing Method:**
```
ping -c 1000 <target> (measure min/avg/max/stddev)
iPerf3 latency mode (10 second test, 1 Mbps)
```

**Pass Criteria:**
- Average latency within target
- Max latency < 2× average
- Jitter < 0.5ms

---

### Throughput Testing

**Measurement Points:**
- Spine-to-Leaf: Target 100 Gbps per link
- Core-to-Load Balancer: Target 1.6 Tbps
- Core-to-Firewall: Target 1.6 Tbps

**Testing Method:**
```
iPerf3 -c <target> -t 60 -P 10 (10 parallel streams, 60 sec)
Netflow analysis (measure aggregate traffic)
```

**Pass Criteria:**
- Achieve 95%+ of target throughput
- No packet loss at target rate
- CPU utilization < 80%

---

### Packet Loss Testing

**Measurement:** Loss rate < 0.001% under normal load

**Testing Method:**
```
iPerf3 with UDP at 10 Gbps for 5 minutes
Measure drops reported by receiver
```

**Pass Criteria:**
- < 1 dropped packet per 100,000 transmitted
- Consistent across all links
- No increase under sustained load

---

### Availability Testing

**Measurement:** Network availability 99.99%

**Testing Method:**
```
Continuous ping (every 60 seconds) for 7 days
Alert on any lost response
Measure downtime minutes
```

**Pass Criteria:**
- Maximum downtime: 5.26 minutes/week
- No single link down > 30 seconds
- Automatic failover within 1 second

---

## 4. Security Validation

### DPI (Deep Packet Inspection) Testing

**Validation Points:**
- Application identification working
- Threat patterns recognized
- Logging enabled & readable
- Performance impact < 5%

**Testing:** Send known threat signatures (benign test traffic mimicking threats)

**Pass Criteria:**
- 100% detection of test threats
- Zero false positives
- Sub-millisecond inspection

---

### Failover & HA Testing

**Testing Procedure:**

**Firewall Failover:**
1. Active-Passive failover test
2. Simulate active failure (shutdown interface)
3. Measure failover time (target: < 1 second)
4. Verify traffic flows through standby
5. Restore active & verify failback

**Pass Criteria:**
- Failover within 1 second
- Zero packet loss during failover
- Connections remain established

---

### Cloud Connectivity Testing

**AWS Connection Validation:**
- Ping AWS instances from on-prem (target latency < 50ms)
- Throughput test on-prem ↔ AWS (target > 900 Mbps on 1G link)
- Failover to secondary connection
- Measure convergence time (< 10 seconds)

**Pass Criteria:**
- Both connections up simultaneously
- Latency within acceptable range
- Failover automatic & fast

---

## 5. User Acceptance Testing (UAT)

### UAT Scope
- **Week 15-16:** Execute end-to-end application scenarios
- **Participants:** Cloud Ops, App Teams, Business Users
- **Duration:** 2 weeks minimum

### UAT Scenarios

**Scenario 1: Normal Operations**
- Application deployment on cloud & on-prem
- Data transfer between tiers
- Performance validation

**Scenario 2: Growth Handling**
- Scale application from 10% to 100% traffic
- Monitor performance degradation (should be linear)
- Verify no errors or dropped connections

**Scenario 3: Failover Events**
- Single link failure (verify automatic reroute)
- Firewall failure (verify HA failover)
- Cloud connection loss (verify failback)

**Scenario 4: Security Incidents**
- Simulate attack traffic (should be blocked)
- Verify logging & alerting
- Confirm incident response procedures

---

## 6. Acceptance Criteria Checklist

### Must-Have (Go/No-Go)
- [ ] Network uptime 99.99%
- [ ] Latency core-to-core < 1ms
- [ ] Zero packet loss at normal load
- [ ] Cloud connectivity redundant & working
- [ ] Firewall threat detection 100% accurate
- [ ] HA failover < 1 second
- [ ] UAT pass rate ≥ 95%

### Should-Have (Nice-to-Have)
- [ ] Performance exceeds targets by 10%+
- [ ] Zero security incidents in testing
- [ ] Ops team certification 100% completion
- [ ] Monitoring coverage > 95%

### Documentation
- [ ] Test results documented
- [ ] Performance baselines recorded
- [ ] Lessons learned captured
- [ ] Runbooks completed & validated

---

## 7. Test Sign-off Matrix

| Test Phase | Owner | Sign-off Authority | Timeline |
|-----------|-------|------------------|----------|
| Pilot Build | Senior Eng | QA Lead | Week 11 |
| Pilot Testing | QA Engineer | QA Lead | Week 12 |
| Production Build | Senior Eng | QA Lead | Week 15 |
| Performance Testing | QA Engineer | QA Lead | Week 16 |
| Security Testing | Security Team | Security Lead | Week 16 |
| Cloud Testing | Cloud Ops | Cloud Ops Lead | Week 16 |
| UAT | App Teams | App Lead | Week 16 |
| Operations Readiness | Ops Manager | Ops Manager | Week 18 |

---

## 8. Test Failure Response

**If a milestone test fails:**

1. **Classify:** Critical (stop work) vs. Non-Critical (track & fix)

2. **Critical Failure Response:**
   - Notify PM immediately
   - Investigate root cause
   - Create fix plan with new timeline
   - Retest after fix
   - If > 1 week delay, escalate to sponsor

3. **Non-Critical Failure Response:**
   - Document defect
   - Add to known issues log
   - Plan fix for future phase
   - Re-test after fix
   - Track in risk register

---

## 9. Performance Monitoring Post-Go-Live

**Week 1-4 (Intensive):**
- Daily performance reviews
- Alert on any anomalies
- Adjust thresholds based on real usage

**Week 5-12 (Baseline Period):**
- Weekly performance reviews
- Establish seasonal patterns
- Identify optimization opportunities

**Month 3+ (Operational):**
- Monthly reviews
- Trending analysis
- Capacity planning

---

## 10. Testing Checklist

### Pre-Testing
- [ ] Test environment matches production (spec for spec)
- [ ] Monitoring tools installed & calibrated
- [ ] Test scripts written & reviewed
- [ ] Baselines defined & documented
- [ ] Success criteria agreed by all parties

### During Testing
- [ ] All test cases executed
- [ ] Results documented in real-time
- [ ] Anomalies investigated immediately
- [ ] Findings logged & categorized
- [ ] Team communication clear & frequent

### Post-Testing
- [ ] Test results compiled & analyzed
- [ ] Sign-offs obtained
- [ ] Issues resolved or documented
- [ ] Lessons learned captured
- [ ] Baselines archived

---

## Related Documentation

- [Complete Project Checklist](../examples/project-checklist.md)
- [Post-Project Capacity Report](../examples/capacity-report.md)
- [Data Center Modernization Example](../examples/data-center-modernization.md)
- [ITIL 4 Framework Reference](../reference/itil-framework.md)

---

**Last Updated:** December 2026  
**Status:** Reference Documentation  
**Classification:** Internal Use
