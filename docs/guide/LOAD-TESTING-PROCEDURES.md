# Load Testing & Performance Validation Procedures

**Document ID:** GUIDE-LOAD-TEST-01  
**Purpose:** Step-by-step load testing runbook for validating infrastructure, network, VDI, and application performance prior to production cutover.  
**Related:** Performance Targets, Readiness Gate, Acceptance Tests  

---

## 1. Overview & Objectives

Load testing validates that the deployed solution meets agreed Service Level Agreements (SLAs) and non-functional requirements under expected, peak, sustained, and degraded operating conditions. All tests must be executed in a non-production (staging/pre-prod) environment that mirrors production topology, or during an approved maintenance window with rollback readiness.

---

## 2. Tools & Configuration

### Recommended Tooling
| Layer | Tooling Options | Primary Use Case |
| :--- | :--- | :--- |
| **HTTP / API / Web** | k6, JMeter, Locust, Apache Bench (`ab`) | Throughput (RPS), latency percentiles (p95/p99), error rates |
| **Network / Throughput** | `iperf3`, Ostinato, Spirent / IXIA | Link saturation, packet loss, jitter, QoS queue validation |
| **VDI / Citrix** | Login VSI, ControlUp, Citrix Director | Concurrent session logon storms, ICA/HDX round-trip time |
| **Database** | HammerDB, `pgbench`, `sysbench` | IOPS, query latency, connection pool saturation |
| **Observability** | Prometheus/Grafana, SolarWinds, Datadog, Wireshark | CPU, memory, disk I/O, interface drops, TCP retransmissions |

### Standard Test Configuration
- **Ramp-up:** Gradual increase (e.g., 10% load every 2 minutes) unless testing a burst/storm scenario.
- **Telemetry Sampling:** Minimum 5-second polling interval on compute, network interfaces, and load balancers.
- **Log Capture:** Enable debug/verbose logging only on synthetic test injectors; keep target systems at production log levels to avoid artificial I/O overhead.
- **Environment Isolation:** Ensure test traffic does not traverse production WAN links or shared third-party rate-limited APIs without prior coordination.

---

## 3. The 5 Load Testing Scenarios

### Scenario 1: Peak Load (Expected Maximum)
- **Objective:** Verify system stability and SLA compliance at 100%–120% of projected peak concurrent users/traffic.
- **Execution:**
  1. Ramp from 0% to 100% target peak load over 15 minutes.
  2. Hold at 100% for 30 minutes; step to 120% for 15 minutes.
  3. Ramp down and verify resource recovery.
- **Success Criteria:**
  - p95 response time within SLA (e.g., `< 500 ms` for web/API, `< 150 ms` ICA RTT).
  - Error rate `< 0.1%` (HTTP 5xx / failed transactions).
  - CPU/Memory utilization `< 80%` sustained; zero interface output drops.

### Scenario 2: Failover Under Load
- **Objective:** Validate HA/failover behavior (F5 BIG-IP, firewall pair, HSRP/VRRP, database replica) while actively serving 75% peak load.
- **Execution:**
  1. Stabilize load at 75% of peak.
  2. Trigger a controlled active-node failure (e.g., shut primary interface or force HA failover).
  3. Maintain load for 15 minutes post-failover, then fail back and observe.
- **Success Criteria:**
  - Failover completes within target RTO (e.g., `< 5 seconds` for F5/FHRP, `< 30 seconds` for DB).
  - Dropped connections `< 1%` of active sessions; automatic client reconnect succeeds.
  - No split-brain or asymmetric routing observed.

### Scenario 3: Cascade / Dependency Bottleneck
- **Objective:** Identify cascading failures when a downstream dependency (DB, auth/RADIUS/AD, external API) degrades or slows.
- **Execution:**
  1. Run steady-state 50% load.
  2. Inject artificial latency (`+500 ms` to `+2000 ms`) or connection limits on a downstream dependency.
  3. Observe thread pools, connection queues, and circuit breakers on upstream tiers.
- **Success Criteria:**
  - Circuit breakers / timeouts trip cleanly without exhausting upstream worker threads.
  - Graceful degradation (cached responses or clear 503s) rather than full process crashes/OOM.
  - System self-heals within 2 minutes of removing the injected fault.

### Scenario 4: Sustained / Soak Test
- **Objective:** Detect memory leaks, connection/port exhaustion (`TIME_WAIT`), log disk filling, and thermal/buffer degradation over time.
- **Execution:**
  1. Ramp to 60%–70% of peak load.
  2. Maintain continuously for 8–24 hours.
- **Success Criteria:**
  - Flat memory and heap usage curve (no monotonic upward trend after warm-up).
  - Ephemeral port usage and `TIME_WAIT` sockets remain below 50% of OS limits.
  - Zero disk-full alerts; p95 latency variance `< 10%` between Hour 1 and Hour 24.

### Scenario 5: Component Failure & Degraded Capacity
- **Objective:** Confirm the system can operate in `N-1` capacity (e.g., one web node, one hypervisor host, or one WAN circuit offline) without breaching critical SLAs.
- **Execution:**
  1. Remove one redundant component from service (`N-1` state).
  2. Ramp to 80%–100% peak load and hold for 30 minutes.
- **Success Criteria:**
  - Remaining nodes absorb traffic without triggering OOM kills or CPU throttling.
  - Error rate `< 0.5%`; latency remains within degraded-mode SLA.

---

## 4. Performance Baseline Documentation

Record all baseline results before Readiness Gate sign-off:

| Metric | Baseline (Idle) | Peak (100%) | Degraded (`N-1`) | Target SLA | Pass/Fail |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Throughput (RPS / Mbps)** | | | | | |
| **Latency p50 / p95 / p99** | | | | | |
| **Error Rate (%)** | | | | | |
| **CPU / Memory Peak (%)** | | | | | |
| **Network Drops / Retransmits** | | | | | |
| **Failover Time (sec)** | N/A | | N/A | | |

---

## 5. Troubleshooting Guide

| Symptom | Likely Cause | Diagnostic Action |
| :--- | :--- | :--- |
| **High latency, low CPU** | Lock contention, downstream DB/API wait, or thread pool exhaustion | Check DB active locks, connection pool wait queues, and TRANSUM/APM service time |
| **Connection resets / timeouts at high RPS** | Ephemeral port exhaustion, `somaxconn` / SYN backlog overflow, or F5 SNAT port limit | Check `ss -s` / `netstat -an`, `sysctl net.core.somaxconn`, and F5 `/var/log/ltm` |
| **Packet loss / retransmissions** | Interface microbursts, duplex mismatch, or QoS queue drops | Inspect `show interfaces` output drops, `ethtool -S`, and TCP retransmissions in Wireshark |
| **Memory climbs steadily in soak test** | Application memory leak, unclosed DB/HTTP sessions, or growing cache | Capture heap dumps at Hour 1 and Hour 6; review GC pause times |
| **Failover causes prolonged outage** | Stale ARP/MAC cache, missing Gratuitous ARP, or stateful firewall asymmetric path | Verify GARP/NDP updates, check firewall connection table sync, and trace active path |
