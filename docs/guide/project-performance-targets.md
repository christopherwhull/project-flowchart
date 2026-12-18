# Project Performance Targets & Metrics

Comprehensive framework for defining hard number project goals, capacity planning, and performance targets. Essential for infrastructure sizing, testing scenarios, and success criteria.

---

## User & Session Metrics

### Small Project (500-1000 Users)

```
DAILY USERS & SESSIONS:
  Peak concurrent users (business hours): 150 users
  Average daily active users: 400 users
  Total registered users: 1,000 users
  
SESSION METRICS:
  Average session duration: 45 minutes
  Sessions per user per day: 2.5 sessions
  Total daily sessions: 1,000 sessions
  Peak session creation rate: 8 sessions/second
  
TIME ZONE DISTRIBUTION:
  US Eastern: 50% (peak 9am-5pm ET)
  US Central: 30% (peak 9am-5pm CT)
  US Pacific: 20% (peak 9am-5pm PT)
  Peak simultaneous users: 150 (2pm ET / 1pm CT / 11am PT)
```

### Medium Project (5000-10000 Users)

```
DAILY USERS & SESSIONS:
  Peak concurrent users (business hours): 1,500 users
  Average daily active users: 4,000 users
  Total registered users: 10,000 users
  
SESSION METRICS:
  Average session duration: 50 minutes
  Sessions per user per day: 2.8 sessions
  Total daily sessions: 11,200 sessions
  Peak session creation rate: 50 sessions/second
  
TIME ZONE DISTRIBUTION:
  US Eastern: 40%
  US Central: 35%
  US Pacific: 20%
  International: 5%
  Peak simultaneous users: 1,500 (1pm ET)
```

### Enterprise Project (50000+ Users)

```
DAILY USERS & SESSIONS:
  Peak concurrent users (business hours): 15,000 users
  Average daily active users: 35,000 users
  Total registered users: 150,000 users (across multiple regions)
  
SESSION METRICS:
  Average session duration: 55 minutes
  Sessions per user per day: 3.2 sessions
  Total daily sessions: 112,000 sessions
  Peak session creation rate: 350 sessions/second
  
GLOBAL DISTRIBUTION:
  US Eastern: 35%
  US Central: 20%
  US Pacific: 20%
  Europe: 15%
  Asia-Pacific: 10%
  Peak simultaneous users: 15,000 (9am ET / 2pm UTC / 10pm SGT)
```

---

## Authentication & Directory Metrics

### Active Directory (AD) Calls

```
SMALL PROJECT (500 users):
  AD lookups per login: 2 calls
    - Verify user exists
    - Check group membership
  Peak login rate: 8 logins/second
  Daily AD calls: 2,000 (2 calls × 1,000 sessions)
  Monthly AD calls: 60,000
  
  AD call latency target:
    - Average: < 100 ms
    - 95th percentile: < 200 ms
    - Max: < 500 ms (error threshold)

MEDIUM PROJECT (5000 users):
  AD lookups per login: 3 calls
    - Verify user exists
    - Check group membership
    - Verify manager/delegation
  Peak login rate: 50 logins/second
  Daily AD calls: 33,600 (3 calls × 11,200 sessions)
  Monthly AD calls: 1,008,000
  
  AD call latency target:
    - Average: < 150 ms
    - 95th percentile: < 250 ms
    - Max: < 1000 ms

ENTERPRISE PROJECT (50000+ users):
  AD lookups per login: 4 calls
    - Verify user exists
    - Check group membership
    - Verify manager/delegation
    - Check application entitlements
  Peak login rate: 350 logins/second
  Daily AD calls: 448,000 (4 calls × 112,000 sessions)
  Monthly AD calls: 13,440,000
  
  AD call latency target:
    - Average: < 200 ms
    - 95th percentile: < 300 ms
    - Max: < 1500 ms
  
  Scaling requirement:
    - Multiple AD servers (minimum 2 in US, 1 in EMEA, 1 in APAC)
    - Load balancer across AD servers
    - AD cache layer (Redis/Memcached) for group lookups
```

### Multi-Factor Authentication (MFA) Calls

```
SMALL PROJECT:
  Users with MFA enabled: 80% (400 users)
  MFA challenge rate: 60% of logins (MFA not cached)
  MFA challenges per day: 1,000 × 0.6 = 600 challenges
  MFA provider calls: 600 calls/day
  Peak MFA rate: 5 challenges/second
  
  MFA latency target:
    - SMS delivery: < 10 seconds
    - TOTP validation: < 1 second
    - Push notification: < 5 seconds
    - Acceptable timeout: 60 seconds

MEDIUM PROJECT:
  Users with MFA enabled: 85% (8,500 users)
  MFA challenge rate: 50% of logins (MFA cached when possible)
  MFA challenges per day: 11,200 × 0.5 = 5,600 challenges
  MFA provider calls: 5,600 calls/day
  Peak MFA rate: 35 challenges/second
  
  MFA latency target:
    - Average: < 3 seconds
    - 95th percentile: < 10 seconds
    - Max acceptable: 60 seconds

ENTERPRISE PROJECT:
  Users with MFA enabled: 90% (135,000 users)
  MFA challenge rate: 40% of logins (aggressive caching)
  MFA challenges per day: 112,000 × 0.4 = 44,800 challenges
  MFA provider calls: 44,800 calls/day
  Peak MFA rate: 280 challenges/second
  
  MFA latency target:
    - Average: < 2 seconds
    - 95th percentile: < 5 seconds
    - Max acceptable: 30 seconds
  
  Scaling requirement:
    - Multiple MFA providers (redundancy)
    - MFA cache layer (previous 24 hours)
    - Fallback to backup MFA method
```

---

## Network & TLS Metrics

### TLS Session Metrics

```
SMALL PROJECT:
  Concurrent TLS sessions: 300 (2× peak users for redundancy)
  New TLS sessions per second: 10 sessions/sec (at peak)
  Session reuse rate: 60% (reduce handshake overhead)
  Session timeout: 8 hours
  
  TLS Performance Targets:
    - Handshake time: < 100 ms
    - Throughput per TLS session: 50 Mbps
    - Total TLS throughput capacity: 15 Gbps (300 sessions × 50 Mbps)
    - CPU utilization for TLS: < 30%
  
  Certificate:
    - Single certificate (SAN for subdomains)
    - Renewal: 60 days before expiration
    - Revocation: CRL check < 500 ms

MEDIUM PROJECT:
  Concurrent TLS sessions: 3,000 (2× peak users)
  New TLS sessions per second: 100 sessions/sec
  Session reuse rate: 70% (better caching)
  Session timeout: 8 hours
  
  TLS Performance Targets:
    - Handshake time: < 150 ms
    - Throughput per TLS session: 100 Mbps
    - Total TLS throughput capacity: 300 Gbps (3,000 × 100 Mbps)
    - CPU utilization for TLS: < 25%
    - Require TLS 1.2 minimum (1.3 preferred)
  
  Scaling:
    - Load balance TLS termination across 3-4 appliances
    - Session storage in Redis for failover

ENTERPRISE PROJECT:
  Concurrent TLS sessions: 30,000 (2× peak users)
  New TLS sessions per second: 700 sessions/sec
  Session reuse rate: 75% (maximum caching)
  Session timeout: 8 hours
  
  TLS Performance Targets:
    - Handshake time: < 100 ms
    - Throughput per TLS session: 200 Mbps
    - Total TLS throughput capacity: 6 Tbps (30,000 × 200 Mbps)
    - CPU utilization for TLS: < 20%
    - Require TLS 1.3
    - Support 0-RTT for resumption
  
  Scaling:
    - Multiple data centers (US, EMEA, APAC)
    - Each DC has 4-6 TLS termination appliances
    - Global load balancing for geographic failover
    - Session replication across DCs (sub-50ms replication lag)
```

---

## Throughput & Bandwidth Metrics

### Application Throughput

```
SMALL PROJECT (500 users):
  Average user data rate: 100 Kbps (web browsing, email)
  Peak concurrent throughput:
    - 150 peak users × 100 Kbps = 15 Mbps
  Average daily throughput: 10 Mbps
  Peak hourly throughput: 25 Mbps
  
  Network Sizing:
    - WAN circuit: 100 Mbps (5-10× peak for headroom)
    - LAN: 1 Gbps (minimum)
    - Database: 50 Mbps
    - File storage: 20 Mbps

MEDIUM PROJECT (5000 users):
  Average user data rate: 150 Kbps
  Peak concurrent throughput:
    - 1,500 peak users × 150 Kbps = 225 Mbps
  Average daily throughput: 150 Mbps
  Peak hourly throughput: 400 Mbps
  
  Network Sizing:
    - WAN circuit: 2 Gbps (5× peak for headroom + redundancy)
    - LAN: 10 Gbps (minimum for data center)
    - Database: 500 Mbps
    - File storage: 200 Mbps

ENTERPRISE PROJECT (50000+ users):
  Average user data rate: 200 Kbps
  Peak concurrent throughput:
    - 15,000 peak users × 200 Kbps = 3 Gbps
  Average daily throughput: 2 Gbps
  Peak hourly throughput: 5 Gbps
  
  Network Sizing:
    - WAN circuits: 10+ Gbps per site (5× peak for headroom)
    - LAN: 100 Gbps (minimum for data center)
    - Database: 5 Gbps
    - File storage: 2 Gbps
    - Inter-DC replication: 1 Gbps per link
```

### File Transfer Metrics

```
SMALL PROJECT:
  Average file transfer: 5 MB
  File transfers per day: 500
  Total daily file data: 2.5 GB
  Peak file transfer rate: 2 Mbps
  
MEDIUM PROJECT:
  Average file transfer: 10 MB
  File transfers per day: 5,000
  Total daily file data: 50 GB
  Peak file transfer rate: 20 Mbps
  
ENTERPRISE PROJECT:
  Average file transfer: 25 MB
  File transfers per day: 50,000
  Total daily file data: 1.25 TB
  Peak file transfer rate: 200 Mbps
  
  Storage Sizing:
    - On-prem storage: 10 TB
    - Cloud storage: 100 TB (archive/backup)
    - Daily backup: 50 GB
    - Replication: 20 Mbps continuous
```

---

## API Call Metrics

```
SMALL PROJECT:
  API calls per session: 50 calls
  Total daily API calls: 50,000
  Peak API call rate: 100 calls/second
  
  API Response Time Target:
    - Average: < 100 ms
    - 95th percentile: < 500 ms
    - Max: < 2 seconds
  
  API Availability Target: 99.5%

MEDIUM PROJECT:
  API calls per session: 100 calls
  Total daily API calls: 1,120,000
  Peak API call rate: 1,000 calls/second
  
  API Response Time Target:
    - Average: < 200 ms
    - 95th percentile: < 500 ms
    - Max: < 2 seconds
  
  API Availability Target: 99.9%
  
  Scaling:
    - API gateway load balancing
    - 3-5 API servers (horizontal scaling)

ENTERPRISE PROJECT:
  API calls per session: 150 calls
  Total daily API calls: 16,800,000
  Peak API call rate: 10,000 calls/second
  
  API Response Time Target:
    - Average: < 100 ms
    - 95th percentile: < 300 ms
    - Max: < 1 second
  
  API Availability Target: 99.95%
  
  Scaling:
    - Multi-region API gateways
    - 10-20 API servers per region
    - API caching layer (Redis)
    - Database query optimization
```

---

## Database Metrics

```
SMALL PROJECT:
  Database connections: 50
  Queries per second: 500 QPS
  Average query time: 10 ms
  Peak query time: 50 ms
  
  Database Size:
    - Current data: 10 GB
    - Growth rate: 100 MB/month
    - 2-year projection: 14.4 GB

MEDIUM PROJECT:
  Database connections: 500
  Queries per second: 5,000 QPS
  Average query time: 20 ms
  Peak query time: 100 ms
  
  Database Size:
    - Current data: 100 GB
    - Growth rate: 2 GB/month
    - 2-year projection: 148 GB
  
  Scaling:
    - Read replicas for load distribution
    - Master-slave replication
    - Query optimization and indexing

ENTERPRISE PROJECT:
  Database connections: 5,000
  Queries per second: 50,000 QPS
  Average query time: 15 ms
  Peak query time: 50 ms
  Target: 95th percentile < 100 ms
  
  Database Size:
    - Current data: 500 GB
    - Growth rate: 10 GB/month
    - 2-year projection: 740 GB
  
  Scaling:
    - Multiple database clusters per region
    - Read replicas (minimum 2 per cluster)
    - Write master with multi-master replication
    - Database sharding for horizontal scaling
    - Query optimization and caching
```

---

## Load Testing Scenarios

### Based on Performance Targets

```
SCENARIO 1: Normal Business Day
  Duration: 8 hours (9am-5pm peak)
  Concurrent users: Ramp from 0 to peak over 2 hours
  Peak users: Small=150, Medium=1,500, Enterprise=15,000
  Verification: All response times meet targets
  
SCENARIO 2: Peak Usage (Black Friday, End of Month)
  Duration: 4 hours
  Concurrent users: 1.5× normal peak
  Peak users: Small=225, Medium=2,250, Enterprise=22,500
  Verification: Performance degrades < 10%, availability maintained
  
SCENARIO 3: Database Failure (Slave Failover)
  Duration: 5 minutes
  Action: Fail primary database
  Recovery: Automatic failover to replica
  Verification: Failover < 30 seconds, zero data loss, queries resume
  
SCENARIO 4: Network Latency (High-Latency WAN Link)
  Duration: Sustained 10 minutes
  Network latency: Add 500 ms to all remote requests
  Verification: Application remains usable, response times acceptable
  
SCENARIO 5: Geographic Failover (US DC Down)
  Duration: Sustained outage
  Action: Fail primary US data center
  Recovery: Traffic routed to secondary DC (EMEA or APAC)
  Verification: Failover < 1 minute, users reconnected automatically
```

---

## Success Criteria Thresholds

```
PERFORMANCE TARGETS - ALL PROJECTS:

✅ PASS Criteria (Acceptable):
  - Response time 95th %ile: < Target × 1.2
  - Availability: > Target - 0.1%
  - API success rate: > 99%
  - Error rate: < 0.5%

🟡 WARNING Criteria (Monitor):
  - Response time 95th %ile: > Target × 1.2
  - Availability: 99.5% - 99.9% (depends on target)
  - API success rate: 98-99%
  - Error rate: 0.5-1%

🔴 FAIL Criteria (Reject):
  - Response time 95th %ile: > Target × 1.5
  - Availability: < Target - 0.5%
  - API success rate: < 98%
  - Error rate: > 1%
```

---

## Capacity Planning Worksheet

```
PROJECT: [Name]
DATE: [Date]

USER METRICS:
  Total registered users: ___________
  Peak concurrent users: ___________
  Daily active users: ___________
  Sessions per day: ___________

AUTHENTICATION:
  AD calls per day: ___________
  MFA calls per day: ___________
  Peak auth rate: __________ calls/sec

NETWORK:
  Peak concurrent throughput: __________ Mbps
  TLS sessions: ___________
  Peak TLS rate: __________ sessions/sec

DATABASE:
  Peak QPS: ___________
  Average query time: __________ ms
  Current database size: __________ GB

API:
  Peak API calls/sec: ___________
  Average API response: __________ ms

INFRASTRUCTURE SIZING:
  Web servers needed: ___________
  Database servers: ___________
  Load balancers: ___________
  Network capacity: __________ Gbps
  Storage capacity: __________ GB
```

---

---

## High Availability, Redundancy & Multi-Region Architecture

### Small Project (Single Data Center)

```
AVAILABILITY TARGET: 99.5% (43 minutes downtime/month)

INFRASTRUCTURE REDUNDANCY:
  Web Servers: 2 active servers (1 fails over to other)
  Database: Primary + Manual Failover Replica
  Load Balancer: Single (acceptable for small projects)
  Network: Single ISP circuit
  Power: Single UPS (8-hour backup power)

RECOVERY TIME OBJECTIVES (RTO):
  Web server failure: 5-10 minutes (manual intervention)
  Database failure: 15-30 minutes (manual promotion of replica)
  Network failure: Wait for ISP recovery (2-4 hours)
  
RECOVERY POINT OBJECTIVES (RPO):
  Data loss on failure: Up to 1 hour (nightly backups)
  Replication lag: 5-10 minutes

BACKUP STRATEGY:
  Nightly full backup: 10 PM
  Weekly off-site backup: Every Sunday
  Retention: 30 days on-site, 90 days off-site
  Backup test: Monthly restore test
  Estimated recovery time: 2-4 hours
```

### Medium Project (Primary + Disaster Recovery)

```
AVAILABILITY TARGET: 99.9% (8.6 minutes downtime/month)

PRIMARY DATA CENTER (US-EAST):
  Web Servers: 3 active (load balanced, 1 can fail)
  Database: Primary + 1 Read Replica (same DC)
  Load Balancer: Active-Active pair
  Network: Dual ISP circuits (10 Gbps each)
  Power: Dual UPS + Generator (24+ hour operation)
  Cooling: Redundant CRAC units

BACKUP/DISASTER RECOVERY (US-WEST):
  Web Servers: 2 on standby (can spin up in < 5 minutes)
  Database: Continuous replication from primary (< 5 second lag)
  Network: DirectConnect link (private, low-latency)
  RTO to switchover: 5 minutes
  RPO: < 5 seconds (continuous replication)
  Failover: Automatic DNS switch + load balancer redirect

RECOVERY OBJECTIVES:
  Web server failure (primary): 2-5 minutes
  Database failure (primary): 1-2 minutes (automatic failover to replica)
  Primary DC failure: 5-10 minutes (failover to backup DC)
  Network failure: Automatic failover to backup ISP (< 1 minute)

BACKUP STRATEGY:
  Continuous replication: Real-time to backup DC
  Hourly incremental backups: Primary DC local storage
  Daily full backup: Off-site cold storage (AWS S3)
  Monthly recovery drill: Full failover test
  Retention: 7 days on-site, 90 days off-site, 1 year archive
  Estimated recovery time: 5-30 minutes depending on scenario
```

### Enterprise Project (Multi-Region Active-Active)

```
AVAILABILITY TARGET: 99.95% (2.6 minutes downtime/month)
GOAL: Zero-downtime deployment and failover

REGION 1: US-EAST (Primary)
  Data Center: Multiple AZs (Availability Zones)
  Web Servers: 5-10 auto-scaling servers per AZ (2 AZs = 10-20 total)
  Database: Primary (3-node cluster) + 2 Read Replicas
  Load Balancer: Active-Active across AZs
  Network: Dual ISP circuits (100 Gbps each) + Direct Connect
  Power: Dual UPS + Generator (48+ hours)
  Cooling: Redundant systems
  Security: Firewalls, DDoS protection, IDS/IPS

REGION 2: US-WEST (Active-Active)
  Data Center: Multiple AZs (2 zones minimum)
  Web Servers: 5-10 auto-scaling servers per AZ
  Database: 3-node cluster (bi-directional replication with US-EAST)
  Load Balancer: Active-Active across AZs
  Network: Dual ISP circuits (100 Gbps) + Direct Connect
  Replication: < 50 ms latency requirement
  Conflict resolution: Last-write-wins + application logic

REGION 3: EUROPE (DR + Compliance)
  Data Center: Single region (Frankfurt, Dublin, or other)
  Web Servers: 2-3 servers (standby mode)
  Database: Continuous replication from both US regions
  Recovery: Can spin up full service in < 5 minutes
  Purpose: Compliance (GDPR data residency), geographic diversity

MULTI-REGION ARCHITECTURE:
  Global Load Balancer: Routes users to nearest region
    - US-EAST: 40% traffic (default)
    - US-WEST: 40% traffic (failover backup)
    - EUROPE: 20% traffic (local traffic + DR)
  
  Database Replication:
    - US-EAST ↔ US-WEST: Bi-directional (< 50 ms)
    - US-EAST → EUROPE: Uni-directional continuous backup
    - Database consistency: Strong (synchronous) for US regions
  
  Session Management:
    - Shared Redis cluster across all regions
    - Session replication: Real-time
    - Sticky sessions: Optional for performance

FAILURE SCENARIOS & RTO:

  Scenario 1: Single server failure
    Impact: Automatically replaced within seconds
    RTO: < 1 minute (auto-healing)
    Traffic impact: None (other servers absorb load)
  
  Scenario 2: Availability Zone down (multiple servers)
    Impact: Traffic rerouted to other AZs
    RTO: < 30 seconds (automatic routing change)
    Traffic impact: Increased load on remaining AZs (acceptable)
  
  Scenario 3: Database failure (read replica)
    Impact: Promote standby replica
    RTO: < 1 minute
    Data loss: 0 (continuous replication)
  
  Scenario 4: Primary US-EAST region fails
    Impact: Global load balancer routes all traffic to US-WEST
    RTO: 1-2 minutes (DNS propagation + connection migration)
    Data loss: 0 (bi-directional replication)
    Traffic impact: Increased latency for US-EAST users (shifted to US-WEST)
  
  Scenario 5: Both US regions fail
    Impact: Fail over to EUROPE region (manual + data consistency check)
    RTO: 5-10 minutes
    Data loss: 0 (continuous replication)
    Traffic impact: Global latency increase (all traffic routed to Europe)

MONITORING & ALERTING:
  Region health check: Every 5 seconds
  Database replication lag: Alert if > 100 ms
  Network latency: Alert if inter-region > 150 ms
  Automatic failover: When region unhealthy for > 30 seconds
  Manual override: Engineering team can force failover

BACKUP & DISASTER RECOVERY:
  Continuous replication: All 3 regions real-time
  Hourly snapshots: Persistent storage (AWS EBS snapshots)
  Daily incremental backups: Tape archive (off-site secure vault)
  Monthly recovery drill: Full region failover test
  Retention: 30 days snapshots, 1 year archives, 7 year compliance retention
  Estimated recovery time: 1-10 minutes depending on scenario

COMPLIANCE & DATA RESIDENCY:
  GDPR: European data must be in EUROPE region only
  SOC2: Replication must respect data boundaries
  HIPAA: Encryption in transit and at rest (all regions)
  Regional backup: Each region has 30-day local backup
```

---

## Multi-Zone & Multi-Cloud Availability Matrix

```
DEPLOYMENT MODEL: Choose based on project size and requirements

                    SMALL          MEDIUM              ENTERPRISE
                    
Data Centers:       1              2                   3+
                    (Primary)      (Primary + DR)      (US-East, US-West, EU, etc)

Availability:       99.5%          99.9%               99.95%
Downtime/month:     43 min         8.6 min             2.6 min

RTO:                5-30 min       5-10 min            < 5 min
RPO:                1 hour         5 min               < 5 seconds

Failover:           Manual         Semi-automatic      Fully automatic

Cost Impact:        1.0×           2.5-3.0×            4.0-6.0×
                    (baseline)     (baseline)          (baseline)

Cloud Regions:      1 (optional)   1-2 (hybrid)        2-3 (multi-cloud)
                                   (AWS, Azure)        (AWS, Azure, GCP)

Database:           Single primary Master-slave        Multi-master
                    + backup       with replica        active-active

Network:            Single ISP     Dual ISP +          Multiple ISPs +
                                   Direct Connect      Direct Connects
```

---

## Disaster Recovery Testing

```
MONTHLY RECOVERY TESTS:

DRILL 1: Failover to Replica (Database)
  Procedure: Promote read replica to primary
  Duration: 15 minutes
  Success Criteria:
    - Promotion completes < 1 minute
    - Zero data loss
    - Applications reconnect automatically
    - No manual intervention needed

DRILL 2: Regional Failover (DR Site)
  Procedure: Fail over all traffic to DR region
  Duration: 30 minutes
  Success Criteria:
    - Failover completes < 5 minutes
    - All services operational in DR region
    - DNS propagates within 60 seconds
    - Application functionality verified

DRILL 3: Complete Data Center Failure
  Procedure: Take primary DC offline, recover from cold backup
  Duration: 2-4 hours
  Success Criteria:
    - Service restored from backup < 2 hours
    - Data integrity verified
    - Zero data loss < 1 hour RPO

DRILL 4: Network Failure (ISP Down)
  Procedure: Fail over to backup ISP
  Duration: 10 minutes
  Success Criteria:
    - Automatic failover < 2 minutes
    - Applications remain available
    - No connection drops

ANNUAL COMPREHENSIVE DISASTER RECOVERY TEST:
  - Full regional failover
  - Multi-region switchover
  - Data restoration from archive
  - Application functionality verification
  - Performance under stress
  - Documentation update
```

---

## Related Documentation

- [Testing Milestones Framework](testing-milestones-framework.md) — Load testing based on these metrics
- [Critical Path Analysis](critical-path-analysis-draft.md) — Timeline adjusted for performance testing
- [Performance Testing](../guide/testing-milestones-framework.md#performance-testing) — Detailed performance test procedures
- [Interconnect Deployment](interconnect-deployment-skill.md) — Multi-region connectivity and failover
