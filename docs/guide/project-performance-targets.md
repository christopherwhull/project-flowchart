# Project Performance Targets & Metrics

Comprehensive framework for defining hard number project goals, capacity planning, and performance targets. Essential for infrastructure sizing, testing scenarios, and success criteria.

---

## User & Session Metrics

### Small Project (500-1000 Users)

```
DAILY USERS & SESSLIONS:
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

### API Caching Strategies & Cache Invalidation

```
CACHING LAYERS (Multi-Tier Approach):

Tier 1: Edge Cache (CDN)
  - Cache location: User's geographic region
  - Content: Static assets, public data, immutable endpoints
  - TTL: 1-24 hours (depends on freshness requirements)
  - Cache key: URL + accept-encoding headers
  - Tools: CloudFront, Cloudflare, Akamai
  
Tier 2: Application Cache (In-Memory)
  - Cache location: Application servers (Redis/Memcached)
  - Content: Session data, user preferences, computed results
  - TTL: 5-30 minutes (frequently accessed data)
  - Cache key: user_id:object_id:version
  - Invalidation: Time-based + event-based (user action triggers clear)
  - Hit rate target: > 80% for cache tier

Tier 3: Database Cache (Query Cache)
  - Cache location: Database layer
  - Content: Frequently queried result sets
  - TTL: 1-5 minutes (short-lived for data consistency)
  - Limitation: Invalidated on any table write
  - Use case: Read-heavy, low-concurrency queries only

CACHE INVALIDATION PATTERNS:

Pattern 1: Time-Based (TTL)
  - Simplest approach, automatic expiration
  - Risk: Stale data served after update
  - Best for: Non-critical data, public information
  - Example TTL: Product catalog (30 min), Weather (10 min)

Pattern 2: Event-Based (Reactive)
  - Invalidate on specific application event
  - Trigger: User updates profile → clear profile_cache:user_123
  - Latency: Immediate invalidation
  - Risk: Cache miss storms if many events fire simultaneously
  - Implementation: Pub/Sub (Redis PUBLISH/SUBSCRIBE, RabbitMQ)

Pattern 3: Versioned Keys (Cache Busting)
  - Append version to cache key: profile_cache:user_123:v2
  - On update, increment version → new cache slot
  - Old cached version becomes unreachable after TTL
  - Benefit: No explicit invalidation, automatic garbage collection
  - Best for: User data, frequently updated records

Pattern 4: Hierarchical Invalidation
  - Parent-child cache relationships
  - User updates → invalidate user cache + related dashboard cache
  - Grandparent invalidation: Team change → clear team + all users in team
  - Implementation: Store dependency graph in cache metadata

Pattern 5: Probabilistic (Probabilistic Early Expiration)
  - Start probabilistically invalidating before TTL expires
  - Reduces thundering herd on expiration
  - Example: Invalidate 50% chance after 80% of TTL
  - Benefit: Smoother cache refresh, fewer spikes

CACHE INVALIDATION BEST PRACTICE:
  ✓ Always use versioned keys for mutable data
  ✓ Combine Time-Based + Event-Based for balance
  ✓ Set maximum TTL (never infinite cache)
  ✓ Monitor cache hit/miss ratio (target: > 75%)
  ✓ Have manual cache clear procedure for emergencies
  ✓ Invalidate at all layers (don't miss CDN, app, DB)
```

### Request/Response Payload Optimization

```
PAYLOAD SIZE ESTIMATES:

Small Project:
  Average API request payload: 2-5 KB
    - User ID, filters, pagination params
  Average API response payload: 15-50 KB
    - User object + embedded relationships
  Compressed (gzip): 3-8 KB response (80% reduction)
  
Medium Project:
  Average API request payload: 5-15 KB
    - Complex search queries, batch operations
  Average API response payload: 50-200 KB
    - Full object graphs, paginated lists
  Compressed (gzip): 12-40 KB response (75% reduction)

Enterprise Project:
  Average API request payload: 10-50 KB
    - Complex queries, filters, nested search
  Average API response payload: 200-1000 KB
    - Large result sets, full data structures
  Compressed (gzip): 40-150 KB response (75% reduction)

PAYLOAD REDUCTION TECHNIQUES:

1. Field Selection (Sparse Fieldsets)
   Request: GET /users/123?fields=id,name,email
   Response: Only requested fields (reduces 40-60% of payload)
   Benefit: Clients get only needed data
   Standard: JSON:API, GraphQL uses this by default

2. Pagination (Cursor-Based)
   Request: GET /items?limit=25&cursor=abc123
   Response: 25 items + next_cursor, not 10,000 items
   Benefit: Constant response size regardless of dataset
   Recommendation: Page size 20-100 items

3. Response Compression
   Header: Accept-Encoding: gzip, deflate, br (brotli)
   Server: Automatically compress responses > 1 KB
   Reduction: 75-85% payload size
   CPU cost: Minimal (<5% server CPU)

4. Caching Headers
   Header: Cache-Control: max-age=300, public
   Browser cache: Avoid repeat payload transmission
   Saves: 100% of payload for cache hits

5. Data Structure Optimization
   Before: { user: { id: 123, name: "John", metadata: {...} } }
   After: { u: 123, n: "John" } (abbreviated keys)
   Reduction: 10-20% (not recommended for APIs - readability cost)

6. Batch Endpoints
   Single: 10 × GET /user/123, /user/124, etc (10 roundtrips)
   Batch: POST /users/batch {ids: [123, 124, ...]} (1 roundtrip)
   Benefit: Reduce overhead + latency

HEADER COMPRESSION TARGET:
  Typical API headers: 500 bytes - 2 KB
  Compression (HTTP/2): Headers compressed automatically
  Benefit: Transparent, no application code change needed
```

### Rate Limiting Thresholds Per Tier

```
RATE LIMITING STRATEGY (Multi-Level):

Level 1: Global Rate Limit (Per Application)
  Small:     100 requests/second (all users combined)
  Medium:    1,000 requests/second
  Enterprise: 10,000 requests/second
  
  Exceeded: 429 Too Many Requests, Retry-After: 60s
  Recovery: Automatic after window, exponential backoff by client

Level 2: Per-User Rate Limit (Authenticated)
  Small:     10 requests/second per user
  Medium:    50 requests/second per user
  Enterprise: 100+ requests/second per user (tiered by subscription)
  
  Tracking: Redis key = ratelimit:user_123
  Window: Rolling 1-minute window
  Burst: Allow 1.5× limit for 10 seconds (handle spikes)

Level 3: Per-IP Rate Limit (Unauthenticated)
  Small:     1-2 requests/second per IP
  Medium:    5 requests/second per IP
  Enterprise: 10 requests/second per IP
  
  Purpose: DDoS protection for public endpoints
  Whitelist: Internal IPs, trusted partners

Level 4: Per-Endpoint Rate Limit
  High-cost operations: 1-5 requests/second
    - Create user, batch import, complex search
  Normal operations: 10-50 requests/second
    - Read user, list items, basic search
  Low-cost operations: 100+ requests/second
    - Get single ID, health check, metadata

TIERED SUBSCRIPTION LIMITS:

Free Tier:
  - 1,000 requests/day (14 req/min average)
  - 10 requests/second burst
  - 1 concurrent connection

Pro Tier:
  - 100,000 requests/day (1,400 req/min average)
  - 100 requests/second burst
  - 10 concurrent connections

Enterprise Tier:
  - Unlimited (custom SLA)
  - 10,000+ requests/second
  - 100+ concurrent connections

RATE LIMIT HEADERS (Return With Every Response):
  X-RateLimit-Limit: 100
  X-RateLimit-Remaining: 95
  X-RateLimit-Reset: 1703001600 (Unix timestamp)

EXCEEDING LIMITS RESPONSE:
  HTTP 429 Too Many Requests
  Retry-After: 60
  X-RateLimit-Reset: 1703001600
  Body: { error: "rate_limit_exceeded", retry_after: 60 }

IMPLEMENTATION:
  - Use Redis for distributed rate limiting
  - Token bucket algorithm (smooths burst traffic)
  - 1-minute sliding window (balance accuracy vs performance)
  - Alert: 80% of limit reached
  - Block: 100% exceeded, exponential backoff
```

### Circuit Breaker Patterns & Fallback Strategies

```
CIRCUIT BREAKER STATE MACHINE:

State 1: CLOSED (Normal)
  - Requests pass through normally
  - Track error rate / response time
  - Thresholds: 50% error rate OR > 5sec p99 response
  - Action on breach: Transition to OPEN

State 2: OPEN (Failing)
  - Block all requests immediately (fail fast)
  - Return fallback response (cached data or default)
  - Duration: 30 seconds (backoff period)
  - After backoff: Transition to HALF_OPEN

State 3: HALF_OPEN (Testing)
  - Allow limited requests (1-5% of traffic)
  - Monitor success rate
  - If successful (> 80%): Transition to CLOSED
  - If failing (< 80%): Transition back to OPEN (longer backoff)

BACKOFF STRATEGY (Exponential):
  Attempt 1: 30 seconds
  Attempt 2: 60 seconds
  Attempt 3: 120 seconds
  Attempt 4: 240 seconds (4 minutes max)
  Max backoff cap: 5 minutes

FALLBACK STRATEGIES:

Strategy 1: Cached Response
  - Return last-known-good cached response
  - Add header: X-Cache-Age: 300s (cached 5 min ago)
  - Appropriate for: Read operations, non-critical data
  - Risk: User sees slightly stale data

Strategy 2: Default/Synthetic Response
  - Return empty list [] instead of error
  - Return default object { status: "unknown" }
  - Appropriate for: When nil/empty is acceptable
  - Example: Search returns no results instead of error

Strategy 3: Degraded Response
  - Return partial data with available fields only
  - Example: Return user { id, email } without detailed profile
  - Indicate degradation: X-Degraded-Response: true
  - Risk: Application must handle missing fields

Strategy 4: Queue & Retry (Async)
  - Accept request but process asynchronously
  - Return job ID immediately: { job_id: "abc123", status: "queued" }
  - Client polls status or uses webhook
  - Appropriate for: Heavy operations (batch import, report generation)

Strategy 5: Bulkhead Pattern (Isolation)
  - Separate thread pools for critical vs non-critical APIs
  - Database query thread pool: 20 threads (priority)
  - Third-party API thread pool: 5 threads (can fail without impact)
  - Benefit: One failing service doesn't exhaust all capacity

HEALTH CHECK CONFIGURATION:

API Health Endpoint (GET /health):
  Response time target: < 50 ms
  Check database connection: Yes
  Check cache layer: Yes
  Check external dependencies: Optional
  Response format:
    {
      "status": "healthy",
      "components": {
        "database": "healthy",
        "cache": "healthy",
        "queue": "degraded"
      }
    }

Monitoring Thresholds:
  OPEN → trigger: Error rate > 50% for 10 seconds
  HALF_OPEN → allow: 5 test requests
  CLOSED → restore: Error rate < 5% for 30 seconds

CIRCUIT BREAKER LIBRARIES:
  Java: Hystrix, Resilience4j
  Node.js: opossum, cockatoo
  Python: pybreaker
  .NET: Polly
```

### Query Parameter Optimization Tips

```
QUERY PARAMETER BEST PRACTICES:

1. Pagination Parameters (Essential)
   GET /items?offset=0&limit=20
   OR
   GET /items?page=1&per_page=20
   OR
   GET /items?cursor=eyJpZCI6IjEyMyJ9&limit=20
   
   Recommendation: Cursor-based (more efficient at scale)
   Limit bounds: Enforce min=1, max=1000
   Default: 20 items per page

2. Filtering Parameters (Use Type-Safe)
   GET /items?status=active&created_after=2023-01-01
   GET /items?tags=urgent,review&priority__gte=5
   
   Single value: ?status=active
   Multiple values: ?tags=a,b,c OR ?tags[]=a&tags[]=b
   Range: ?price__gte=10&price__lte=100 (or ?price=10..100)
   
   Avoid: ?filter=complex_json_string (URL-encode costs)

3. Sorting Parameters (Be Specific)
   GET /items?sort=created_at:desc,priority:asc
   OR
   GET /items?sort=-created_at,+priority
   
   Restriction: Only allow specified fields
   Default: Primary sort field + stable secondary sort
   Multiple sorts: Limit to 3 max (performance cost)

4. Field Selection (Sparse Fieldsets)
   GET /users/123?fields=id,name,email
   OR
   GET /users/123?fields[]=id&fields[]=name
   
   Benefit: Reduce response payload by 40-60%
   Performance: Requires query optimization on backend

5. Search Parameters (Use Carefully)
   GET /items?q=search+term&search_fields=name,description
   OR
   GET /items?search=laptop&search_in=title,description,tags
   
   Full-text search: Requires dedicated indexing (Elasticsearch)
   Simple substring: Use LIKE (avoid if large dataset)
   Pagination on results: Always combine with limit/offset

6. Date/Time Parameters (Standardize Format)
   GET /events?start=2023-01-01T00:00:00Z&end=2023-01-31T23:59:59Z
   Format: ISO 8601 (YYYY-MM-DDTHH:mm:ssZ)
   Timezone: Always use UTC
   Shorthand: ?date=2023-01-01 (server assumes start of day)

QUERY STRING ENCODING & OPTIMIZATION:

URL Length Limitation:
  Standard: 2,048 characters (most servers/browsers)
  Rule: Avoid query strings > 1,000 characters
  Alternative: Use POST body for complex filters

Parameter Encoding Cost:
  Plain: "John Smith" = 10 bytes
  Encoded: "John%20Smith" = 15 bytes (~40% overhead)
  Mitigation: Compress if many special characters

Caching Implications:
  Query strings are part of cache key
  ?sort=date_desc vs ?sort=date%5fdesc = different cache entries
  Normalize URLs: Canonicalize query string order
  Avoid: Tracking parameters (utm_source, session_id in URLs)

VALIDATION RULES:

Enforce on All Query Parameters:
  - Type validation (integer, date, enum)
  - Length limits (string max 100 chars)
  - Value whitelisting (only allow specific statuses)
  - SQL injection prevention (parameter binding)
  
Example validation:
  GET /items?limit=20&offset=0
  - limit: integer, 1-1000
  - offset: integer, >= 0
  - Both: Required type, enforced range

Error Response (Invalid Parameters):
  HTTP 400 Bad Request
  {
    "error": "invalid_query_parameters",
    "details": [
      { "field": "limit", "message": "Must be <= 1000" },
      { "field": "created_after", "message": "Invalid date format" }
    ]
  }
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

### Query Optimization Strategies

```
INDEXING STRATEGIES:

Index Type 1: Primary Key Index (Mandatory)
  - Clustered index on id column
  - Automatically created on PRIMARY KEY
  - Benefit: O(1) lookup on exact ID match
  - Example: WHERE id = 123 → instant retrieval

Index Type 2: B-Tree Index (Most Common)
  - Standard index for CRUD operations
  - Best for: Equality, range queries, sorting
  - Example: CREATE INDEX idx_users_email ON users(email)
  - Query: WHERE email = 'john@example.com' → efficient
  - Drawback: Slows writes (must update index on INSERT/UPDATE)

Index Type 3: Hash Index (In-Memory)
  - For exact match only, no range queries
  - Faster than B-Tree for equality
  - Example: Hash index on user_id for session lookups
  - Drawback: Can't use for ORDER BY, comparisons

Index Type 4: Composite Index (Multi-Column)
  - Combine multiple columns: idx_orders(user_id, created_at)
  - Benefit: One index for multiple query patterns
  - Column order matters: Most selective first
  - Limitation: Can only use if query filters by prefix
  - Query: WHERE user_id = 1 AND created_at > '2023-01-01' ✓
  - Query: WHERE created_at > '2023-01-01' (doesn't use index) ✗

Index Type 5: Full-Text Index (Search)
  - For text search: CREATE FULLTEXT INDEX idx_name ON products(name)
  - Query: SELECT * FROM products WHERE MATCH(name) AGAINST('laptop')
  - Much faster than LIKE '%term%'
  - Requires dedicated search engines at scale (Elasticsearch)

INDEXING RULES OF THUMB:

Columns to Index:
  ✓ Foreign key columns (JOIN operations)
  ✓ WHERE clause filters (WHERE status = 'active')
  ✓ ORDER BY columns (sort operations)
  ✓ GROUP BY columns (aggregations)
  ✓ DISTINCT columns (uniqueness checks)

Columns NOT to Index:
  ✗ Boolean columns (too many duplicates, full scan as fast)
  ✗ Low-cardinality columns (< 100 unique values)
  ✗ Columns rarely queried in WHERE
  ✗ Frequently updated columns (high write cost)

Index Size & Performance:
  Small:    10-15 indexes per table (typical)
  Medium:   20-30 indexes per table (larger schema)
  Large:    Reconsider design (too many indexes = slow writes)
  
  Index maintenance cost: Every INSERT/UPDATE/DELETE updates all indexes
  Rule: 1 index ≈ 10% write performance cost

QUERY OPTIMIZATION CHECKLIST:

☑ EXPLAIN/ANALYZE: Check query execution plan
  MySQL:    EXPLAIN SELECT ... or EXPLAIN FORMAT=JSON ...
  Postgres: EXPLAIN ANALYZE SELECT ...
  
  Look for:
    - Full table scan (Seq Scan) = missing index
    - Index scan cost (Index Cond) = good
    - Loops (loops > 1) = inefficient JOIN

☑ JOIN Optimization:
  - Index foreign key columns
  - Avoid many-to-many without indexed junction tables
  - Prefer INNER JOIN over LEFT JOIN (optimizer friendly)
  - SELECT only needed columns (not SELECT *)

☑ SUBQUERY Optimization:
  Avoid: SELECT * WHERE id IN (SELECT id FROM large_table)
  Prefer: Use JOIN instead
  When necessary: Subquery in FROM clause, not WHERE

☑ Aggregation Optimization:
  GROUP BY: Index group columns
  COUNT(*): Use materialized view or counter table
  SUM()/AVG(): Pre-compute during batch operations

PARTITIONING STRATEGIES (For Very Large Tables):

Partition Type 1: Range Partitioning (Time-Based)
  - Partition: By date range (Jan 2023, Feb 2023, etc)
  - Table size per partition: 1-10 GB
  - Benefit: Faster queries on recent data, easier archival
  - Example: Partition events table by month
  - Maintenance: Archive old partitions, purge after 2 years

Partition Type 2: Hash Partitioning (Distribute Load)
  - Partition: Hash(user_id) % 10 → 10 partitions
  - Benefit: Distribute load across partitions evenly
  - Use case: User-specific tables (orders, transactions)
  - Maintenance: Rebalancing when adding partitions

Partition Type 3: List Partitioning (Enum Values)
  - Partition: By status (active, archived, deleted)
  - Benefit: Separate active/inactive data
  - Example: Orders table by status
  - Maintenance: Few partitions, stable

SHARDING DECISION TREE (Horizontal Scaling):

Question 1: Total table size > 500 GB?
  NO  → Single database, use replication for read scaling
  YES → Consider sharding

Question 2: Most queries filter by specific column?
  NO  → Sharding won't help, need vertical scaling
  YES → That's your shard key

Question 3: Shard key column cardinality (unique values)?
  < 100 → Bad shard key (uneven distribution)
  100-1000 → Maybe acceptable
  > 1000 → Good (user_id, tenant_id typically)

Question 4: Can resharding cost be absorbed?
  NO  → Don't shard yet (too complex, too expensive)
  YES → Proceed with sharding strategy

SHARDING PATTERNS:

Pattern 1: User-Based Sharding (Most Common)
  Shard key: user_id
  Distribution: Hash(user_id) % num_shards
  Pros: User data co-located, easy to query user-specific
  Cons: Cross-user queries must hit all shards
  Example: Shard count = 16 (powers of 2)

Pattern 2: Time-Based Sharding
  Shard key: created_at (year/month)
  Pros: Old shards can be archived/deleted
  Cons: Uneven load (recent data has more activity)
  Example: 2024-01 shard gets 100× traffic of 2022-01

Pattern 3: Directory/Mapping Service
  Maintain mapping: user_id → shard_id
  Lookup: Query mapping service before data query
  Pros: Flexible re-sharding, non-uniform distribution possible
  Cons: Extra lookup latency, mapping service must be HA

SHARDING SCALING LIMITS:
  16 shards  → ~1 TB per shard = 16 TB total
  256 shards → 100 GB per shard = 25.6 TB total
  1000 shards → 25 GB per shard = 25 TB total (diminishing returns)
```

### Connection Pooling Recommendations

```
CONNECTION POOL SIZING:

Base Pool Size Calculation:
  Connections needed = Peak concurrent users × queries_per_user_per_sec × avg_query_duration
  
  Example (Medium Project):
    Peak users: 1,500
    Queries per user per second: 2
    Average query duration: 100 ms (0.1 sec)
    
    Calculation: 1,500 × 2 × 0.1 = 300 connections needed
    Recommended pool: 400-500 connections (25-30% headroom)

Small Project Pool Sizing:
  Minimum pool: 10 connections
  Maximum pool: 50-100 connections
  Idle timeout: 30 minutes
  Validation: Check connection validity every 60 seconds

Medium Project Pool Sizing:
  Minimum pool: 50 connections
  Maximum pool: 300-500 connections
  Idle timeout: 10 minutes
  Validation: Check connection validity every 60 seconds

Enterprise Project Pool Sizing:
  Minimum pool: 200 connections
  Maximum pool: 1000-2000 connections (per pool)
  Multiple pools: Separate read/write pools
  Idle timeout: 5 minutes
  Validation: Health check query every 30 seconds

CONNECTION POOL CONFIGURATION:

Parameter 1: Min Pool Size
  Definition: Minimum connections kept open
  Trade-off: Faster initial response vs memory/DB resources
  Recommendation: 10-20% of max pool size
  
Parameter 2: Max Pool Size
  Definition: Maximum connections allowed
  Hard limit: Don't exceed 1000 per application
  Rule of thumb: connections = (core_count × 2) + 10

Parameter 3: Queue Timeout
  Definition: How long to wait for available connection
  Too short (100ms): Connections refused during spike
  Too long (10s): Requests hang, cascade failures
  Recommendation: 5-30 seconds (depends on query duration)

Parameter 4: Idle Connection Timeout
  Definition: Close unused connections after X time
  Too short (1 min): Constant reconnect overhead
  Too long (1 hour): Connections go stale, fail on use
  Recommendation: 5-10 minutes

Parameter 5: Validation Query
  Definition: Test connection validity before use
  Example: SELECT 1 or similar lightweight query
  Cost: ~5ms per connection check
  Trade-off: Small latency cost prevents "broken pipe" errors
  Recommendation: Enable with 60-second interval

POOLING STRATEGY (Multi-Tier):

Tier 1: Application Connection Pool
  Location: Within application process
  Size: Calculated from peak load
  Language: Use library (HikariCP, pgBouncer, SQLAlchemy)

Tier 2: Middleware Connection Pooler (Optional)
  Location: Between app and database
  Tools: pgBouncer (Postgres), ProxySQL (MySQL)
  Benefit: Reuse connections across multiple app instances
  Example: 3 app instances × 100 conn each = pooler with 150-200 conn

Tier 3: Database Connection Limit (Hard Limit)
  Setting: max_connections in database config
  Calculate: Num_app_instances × (pool_size + 10%)
  Example: 5 apps × 100 connections = set DB max_connections to 600+

POOLING BEST PRACTICES:

✓ Use connection pooling library (not manual connections)
✓ Monitor pool utilization (should be 50-70% average)
✓ Set queue timeout with retry logic
✓ Validate connections before use (health checks)
✓ Close connections explicitly (use try-with-resources)
✓ Monitor pool exhaustion alerts (> 80% full)
✓ Implement graceful degradation if pool full

CONNECTION POOL MONITORING:

Metrics to Track:
  - Total connections in pool
  - Active connections (in use)
  - Idle connections (waiting)
  - Connections created/destroyed per minute
  - Queue wait time (how long for available connection)
  - Connection timeout errors (pool exhausted)
  - Invalid connection errors (failed health check)

Alerts:
  - Alert if: Active connections > 80% of max
  - Alert if: Queue wait time > 2 seconds
  - Alert if: Connection timeout errors > 1/minute
  - Alert if: Pool utilization not returning to baseline after spike

Example Alert Rules:
  YELLOW: Connections > 70% for > 5 min (investigate)
  RED: Connections > 90% or queue timeout errors > 10/min (page on-call)
```

### Slow Query Thresholds & Monitoring

```
SLOW QUERY THRESHOLDS (By Project Size):

Small Project:
  Slow query threshold: 1,000 ms (1 second)
  Very slow threshold: 5,000 ms (5 seconds)
  Logging: Enabled (all queries > 1 sec)
  
Medium Project:
  Slow query threshold: 500 ms
  Very slow threshold: 2,000 ms (2 seconds)
  Logging: Enabled (all queries > 500 ms)
  
Enterprise Project:
  Slow query threshold: 100 ms
  Very slow threshold: 500 ms
  Logging: Enabled (all queries > 100 ms)
  
  Note: Enterprise has tighter requirements for high-performance SLAs

SLOW QUERY LOG CONFIGURATION:

MySQL Configuration:
  Set slow query threshold: SET GLOBAL long_query_time=1;
  Enable logging: SET GLOBAL slow_query_log='ON';
  Log file location: /var/log/mysql/slow-query.log
  
Postgres Configuration:
  Threshold: log_min_duration_statement = 1000 (milliseconds)
  Log queries: auto_explain or postgresql.conf setting
  
Collecting Logs:
  Parse slow query logs regularly (every 1-5 minutes)
  Aggregate by: Query template, execution time, row count
  Tools: pt-query-digest (MySQL), pg_stat_statements (Postgres)

SLOW QUERY ANALYSIS:

Captured Metrics:
  - Query text (SQL statement)
  - Execution time (how long it took)
  - Rows examined (inefficiency indicator)
  - Rows returned (selectivity of query)
  - Lock time (waiting on locks)
  - Timestamp (when query ran)

Analysis Steps:
  1. EXPLAIN the query → identify missing indexes
  2. Check index usage → see if query uses expected index
  3. Check row count → examine logical if rows_examined >> rows_returned
  4. Look for full table scans → Seq Scan in EXPLAIN
  5. Check join order → verify joining on indexed columns

Slow Query Categories:

Category A: Missing Index Queries
  Indicator: Rows examined >> rows returned
  Example: WHERE status IN (...) without index on status
  Fix: Add index on filter column
  Time to fix: 5 minutes

Category B: Join Inefficiency
  Indicator: Multiple joins, high row count
  Example: SELECT * FROM orders o JOIN users u JOIN products p...
  Fix: Index foreign keys, verify join order
  Time to fix: 30 minutes

Category C: Aggregation Queries
  Indicator: GROUP BY, COUNT(*), expensive aggregations
  Example: SELECT user_id, COUNT(*) FROM events... without index
  Fix: Pre-compute in materialized view or counter table
  Time to fix: 2-4 hours (may need schema change)

Category D: Correlated Subqueries
  Indicator: Subquery in WHERE executed per row
  Example: WHERE id IN (SELECT id FROM large_table)
  Fix: Rewrite as JOIN or move to application layer
  Time to fix: 30-60 minutes

MONITORING DASHBOARD (Real-Time):

Display Metrics:
  - Slow query count (last 5 minutes)
  - Slowest 10 queries (avg execution time)
  - Query traffic (requests per second)
  - Lock contention (queries waiting on locks)
  - Database CPU usage
  - Memory utilization
  - Connection count

Alerting Rules:
  YELLOW: 10+ slow queries in 5 min window (investigate)
  RED: 50+ slow queries in 5 min window (page on-call)
  CRITICAL: 95th percentile query time > 2× baseline
  
  Auto-action: Disable non-essential queries if at resource limit

OPTIMIZATION WORKFLOW:

Week 1: Identify
  - Enable slow query logging
  - Identify top 20 slow queries
  - Categorize (missing index, joins, aggregations)

Week 2-3: Optimize
  - Add indexes for top 10 queries
  - Rewrite inefficient queries
  - Pre-compute materialized views

Week 4: Validate
  - Measure query time reduction
  - Monitor for regressions
  - Update alerting thresholds
```

### Backup & Recovery Time Estimates

```
BACKUP STRATEGY (Multi-Tier APPROACH):

Backup Type 1: Continuous Replication (Real-Time)
  What: Stream database changes to standby
  Latency: < 1 second lag
  RPO: < 5 seconds
  RTO: < 1 minute (automatic failover)
  Requires: High-speed network, same region
  Example: Master → Replica (synchronous)

Backup Type 2: Hourly Incremental Snapshots
  What: Capture database state every hour
  Storage: Block-level snapshots (AWS EBS snapshots)
  RPO: 1 hour (data loss limit)
  RTO: 10-30 minutes (restore from snapshot)
  Retention: 7 days on-site

Backup Type 3: Daily Full Backup (Cold Storage)
  What: Complete database dump to cloud/tape
  Frequency: Once per day (off-peak hours)
  Storage: AWS S3, Google Cloud Storage, or tape archive
  RPO: 24 hours (1 day data loss limit)
  RTO: 2-6 hours (restore and rebuild)
  Retention: 90 days on-site, 1 year archive

BACKUP SCHEDULE (By Project Size):

Small Project:
  Hourly: Incremental snapshots (last 24 hours, then delete)
  Daily: Full backup to off-site storage (keep 30 days)
  Weekly: Tape archive (keep 1 year for compliance)
  Recovery test: Monthly (restore from backup, verify)

Medium Project:
  Continuous: Real-time replication to standby
  Hourly: Incremental snapshots (keep 7 days)
  Daily: Full backup to cloud storage (keep 90 days)
  Weekly: Archive to tape (keep 1 year)
  Recovery test: Monthly (automated testing)

Enterprise Project:
  Continuous: Multi-region replication (bi-directional)
  Hourly: Incremental snapshots (keep 30 days)
  Daily: Full backup (multiple locations)
  Weekly: Archive (long-term compliance)
  Recovery test: Monthly + quarterly comprehensive test

RECOVERY TIME ESTIMATES:

Scenario A: Failover to Replica (Planned)
  Trigger: Maintenance, moving to new hardware
  Steps: Promote replica, verify consistency, test connections
  Time: 5-10 minutes
  Data loss: 0 (continuous replication)
  User impact: Connection drop (60-90 seconds to reconnect)

Scenario B: Failover to Replica (Unplanned)
  Trigger: Primary database failure
  Steps: Detect failure (30s), automatic promotion (1m), DNS update (1-2m)
  Time: 2-3 minutes
  Data loss: < 5 seconds
  User impact: Automatic reconnect, may see temporary errors

Scenario C: Restore from Hourly Snapshot
  Trigger: Data corruption, accidental delete
  Steps: Stop application, restore snapshot, verify, restart app
  Time: 10-30 minutes (depends on database size)
  Data loss: Up to 1 hour (since last snapshot)
  User impact: Downtime during restore (must restart app)

Scenario D: Restore from Daily Full Backup
  Trigger: Primary + replica both fail, need cold backup
  Steps: Retrieve backup, restore to new hardware, rebuild indexes, verify
  Time: 1-4 hours (depends on backup size)
  Data loss: Up to 24 hours
  User impact: Full downtime during restore

RECOVERY TIME MATH:

Time to Restore = Download Time + Restore Time + Verification Time

Small Database (10 GB):
  Download: 10 min (100 Mbps network)
  Restore: 20 min (index rebuilding)
  Verify: 5 min
  Total: 35 minutes

Medium Database (100 GB):
  Download: 100 min (100 Mbps network)
  Restore: 60 min (index rebuilding)
  Verify: 10 min
  Total: 2.5 hours

Large Database (500 GB):
  Download: 500 min (100 Mbps network, or use local tape)
  Restore: 120 min (index rebuilding)
  Verify: 30 min
  Total: 4+ hours

OPTIMIZATION TACTICS:

✓ Local backups: Restore 10× faster than remote storage
✓ Incremental backups: Only backup changed blocks (60-70% space saving)
✓ Parallel restore: Use multiple threads (can halve restore time)
✓ Pre-stage hardware: Have recovery server ready, not bare metal
✓ Test regularly: Monthly restore validates RTO/RPO is achievable
✓ Compressed backups: 70% space saving (but slower restore)
✓ Backup verification: Automatic restore to test environment weekly

BACKUP MONITORING:

Metrics to Track:
  - Backup duration (should be stable)
  - Backup size (catching growth rate)
  - Backup verification success rate
  - Time since last successful backup
  - Replication lag (for continuous replication)

Alerts:
  - Alert: Backup takes > 150% of expected time
  - Alert: Backup size increases > 10% week-over-week
  - Alert: Replication lag > 5 minutes (continuous backup)
  - Critical: No successful backup in 36+ hours
```

### Scaling Decision Trees (Replicas, Sharding, etc)

```
DECISION TREE 1: WHEN TO ADD READ REPLICAS

Question 1: Current read load high?
  Metric: Read queries > 70% of peak capacity
  NO  → Don't add replicas yet
  YES → Continue to Q2

Question 2: Primary database CPU > 60%?
  Metric: Average CPU > 60%, spikes to 80%+
  NO  → Problem is query efficiency (optimize first)
  YES → Add read replica

Question 3: Acceptable replication lag?
  Metric: Can tolerate 1-5 second stale data?
  NO  → Upgrade to larger instance instead
  YES → Proceed with replica

REPLICA ADDITION PROCESS:

Step 1: Provision New Server
  Time: 15-30 minutes (spin up instance)
  Size: Same size as primary (or larger)

Step 2: Initial Sync
  Time: Depends on database size
  10 GB: 5-10 minutes
  100 GB: 30-60 minutes
  1 TB: 2-6 hours

Step 3: Start Replication
  Time: Instant (continuous replication begins)
  Lag: Usually < 1 second

Step 4: Configure Application
  Time: 30 minutes (update connection strings)
  Strategy: Route SELECT queries to replica, INSERT/UPDATE to primary
  Library: Many ORMs support read/write split

REPLICA SCALING LIMITS:
  1 primary + 1 replica: Handle 2× read traffic
  1 primary + 3 replicas: Handle 4× read traffic
  1 primary + 10 replicas: Handle 11× read traffic (diminishing returns)
  Practical limit: 5-10 replicas per primary (replication lag increases)

---

DECISION TREE 2: WHEN TO IMPLEMENT DATABASE SHARDING

Question 1: Single database total size > 500 GB?
  NO  → Don't shard yet
  YES → Continue to Q2

Question 2: Peak QPS > 50,000 (single database limit)?
  NO  → Add more read replicas instead
  YES → Sharding required

Question 3: Most queries can filter by one column?
  NO  → Reconsider architecture
  YES → That's your shard key

SHARDING IMPLEMENTATION PLAN:

Phase 1: Preparation (2-4 weeks)
  - Design shard key strategy
  - Calculate number of shards (start with 16-64)
  - Design data migration plan
  - Set up monitoring

Phase 2: Testing (2-4 weeks)
  - Create test environment with same data
  - Implement application sharding logic
  - Load test against sharded database
  - Verify query performance improvements

Phase 3: Migration (1-2 months)
  - Run parallel systems (original + sharded)
  - Migrate data in batches (by shard_key range)
  - Validate data consistency
  - Point to sharded database (canary deployment)

Phase 4: Optimization (ongoing)
  - Monitor shard distribution (should be even)
  - Optimize cross-shard queries
  - Rebalance if distribution skewed

SHARDING COST:
  Development: 4-8 weeks (1-2 engineers)
  Infrastructure: 2-3× hardware cost (more servers)
  Operational: Higher complexity, more monitoring needed
  
  Recommendation: Only shard if single database cannot scale

---

DECISION TREE 3: WHEN TO UPGRADE DATABASE INSTANCE

Question 1: Single primary at >70% capacity?
  Metric: CPU > 70% average, memory > 80% used
  Options:
    A) Optimize queries (index, query rewrite)
    B) Add read replicas (if reads bottleneck)
    C) Upgrade to larger instance

Question 2: Upgrade cost vs alternative?
  Single instance 2× size: +50% cost, 2× capacity
  Add 1 read replica: +100% cost, ~2× read capacity
  Decision: Usually upgrade if only solving read bottleneck

VERTICAL SCALING LIMITS:
  Single server: Max ~1 TB RAM, 100+ CPU cores possible
  Practical limit: Most 8 TB databases need sharding for performance
  Rule: Upgrade to largest practical instance, then shard if needed

---

DECISION TREE 4: WHEN TO ADD DATABASE CONNECTIONS

Question 1: Connection pool utilization > 70%?
  Metric: Average pool usage > 70%, peaks to 90%+
  NO  → Problem is query duration (optimize slow queries)
  YES → Increase pool size

Question 2: Can database handle more connections?
  Check: SELECT current_setting('max_connections') -- PostgreSQL
  MySQL: SHOW VARIABLES LIKE 'max_connections'
  
  Current max: Num_app_instances × (current_pool_size + 10%)
  New requirement: Num_app_instances × (new_pool_size + 10%)

Question 3: Database memory sufficient?
  Rule: Each connection = ~1-5 MB memory overhead
  Increase by: 500 connections = 500-2500 MB = 0.5-2.5 GB
  
  If not: Either don't add connections or add RAM

---

SCALING CHECKPOINT: DECISION MATRIX

                      SMALL         MEDIUM          ENTERPRISE
                      
When to scale:        > 1,000 QPS   > 50,000 QPS    > 100,000 QPS

Scaling method:       Optimize →    Replicas →      Replicas +
                      Replicas      Sharding        Sharding

Effort to implement:  2-4 weeks     2-3 months      3-6 months

Downtime required:    5-30 min      0 min           0 min
                      (failover)    (zero-downtime) (zero-downtime)

Cost impact:          1.5-2×        2.5-3×          3-5×
                      baseline      baseline        baseline

Recommended by:       Database      Database        Database +
                      consultant    admin +         consulting firm
                                    architect       + team
```

---

## Load Testing Scenarios

### Scenario 1: Normal Business Day

**Objective:** Validate that the system handles typical workday traffic with all metrics within acceptable targets.

**Test Duration:** 8 hours (can be compressed to 2 hours in lab via time acceleration)

**Test Procedures:**

```
PRE-TEST (30 minutes before):
  1. Establish baseline metrics - run no-load baseline for 5 minutes
  2. Clear all caches (Redis, CDN, application-level)
     Command: redis-cli FLUSHALL
  3. Verify database is healthy (all replicas synced)
     Command: mysql -u admin -p -e "SHOW SLAVE STATUS\G"
  4. Confirm all servers are in rotation (no servers marked down)
  5. Reset monitoring dashboards and start data collection
  
RAMP UP PHASE (2 hours):
  Step 1 (0:00-0:15): 10% of peak concurrent users
    - Deploy load: 15 users (small), 150 users (medium), 1500 users (enterprise)
    - Ramp rate: 1 user/second
    - Verify: All response times < 150ms average
  
  Step 2 (0:15-0:45): 50% of peak concurrent users
    - Deploy load: 75 users (small), 750 users (medium), 7500 users (enterprise)
    - Ramp rate: 2 users/second
    - Verify: Response times stable, error rate < 0.1%
  
  Step 3 (0:45-2:00): 100% of peak concurrent users
    - Deploy load: 150 users (small), 1,500 users (medium), 15,000 users (enterprise)
    - Ramp rate: 2 users/second
    - Hold at peak for 1 hour 15 minutes
    - Verify: All metrics within target SLAs

SUSTAINED PEAK PHASE (5 hours):
  - Maintain peak concurrent users ± 5%
  - Inject realistic user behavior:
    • 30% read operations (fast, < 100ms)
    • 50% write operations (medium, < 500ms)
    • 15% complex reports (slow, < 2 seconds)
    • 5% background jobs (async, no timeout)
  - Randomly simulate:
    • Browser refresh (session reconnect)
    • Search operations (variable complexity)
    • File uploads (5-50 MB, randomly distributed)
  - Monitor for memory leaks or resource exhaustion
  
RAMP DOWN PHASE (1 hour):
  - Gradually reduce users by 20% every 10 minutes
  - Verify graceful session disconnect
  - Confirm no errors in final shutdown phase
```

**Metrics to Monitor:**

```
RESPONSE TIME METRICS:
  - API endpoint response time (average, 95th %ile, max)
    Target: Small < 100ms avg, Medium < 200ms avg, Enterprise < 100ms avg
  - Database query time (slow query log)
    Target: < 50ms (95th %ile)
  - Page load time (browser timing)
    Target: < 2 seconds for 95% of requests
  
THROUGHPUT METRICS:
  - Requests per second (RPS)
    Expected: Small = 100 RPS, Medium = 1,000 RPS, Enterprise = 10,000 RPS
  - API calls per second
    Expected: Small = 50 calls/sec, Medium = 500 calls/sec, Enterprise = 5,000 calls/sec
  - Database transactions per second (QPS)
    Expected: Small = 500 QPS, Medium = 5,000 QPS, Enterprise = 50,000 QPS

RESOURCE UTILIZATION:
  - CPU utilization: Target < 70% (headroom for spikes)
  - Memory usage: Target < 80% of available
  - Disk I/O: Target < 60% capacity
  - Network bandwidth: Target < 60% of provisioned capacity
  - Open file descriptors: Monitor for leaks

ERROR METRICS:
  - 5xx server errors: Target < 0.1%
  - 4xx client errors: Target < 0.5%
  - Timeout errors: Target < 0.05%
  - API error rate: Target < 0.1%
  - Database connection pool exhaustion: 0 events

AVAILABILITY METRICS:
  - Service availability: Target 99.9%+
  - Failover incidents: 0
  - Session loss: 0
  - Data consistency errors: 0
```

**Tools & Commands:**

```bash
# Apache JMeter - Load simulation
jmeter -n -t LoadTest_NormalDay.jmx -l results.jtl -e -o report/

# Locust - Python-based load testing (alternative)
locust -f locustfile.py -c 1500 -r 2 -t 8h

# Monitor response times in real-time
watch -n 5 'curl -w "@curl-format.txt" http://api.example.com/health'

# Monitor database performance
mysql> SET GLOBAL slow_query_log=ON;
mysql> SET GLOBAL long_query_time=0.5;
tail -f /var/log/mysql/slow.log

# System resource monitoring
# Terminal 1: CPU & Memory
top -b -d 2 > cpu_memory.log

# Terminal 2: Network I/O
iftop -n -s 60

# Terminal 3: Disk I/O
iostat -x 1 > disk_io.log

# Terminal 4: Application logs
tail -f /var/log/application/app.log | grep -E "ERROR|WARNING|RESPONSE_TIME"

# Prometheus metrics collection (if using Prometheus)
curl -s http://localhost:9090/api/v1/query?query=avg(rate(http_request_duration_seconds[5m]))

# Real-time dashboard (if using Grafana)
# Navigate to: http://grafana.example.com/d/dashboards

# Test database failover readiness
mysql -u admin -p -e "SHOW SLAVE STATUS\G" | grep -E "Seconds_Behind_Master|Last_Error"
```

**Expected Results - PASS Criteria:**

```
✅ Response Times:
   - Average: Within target ± 10%
   - 95th percentile: Within target × 1.2
   - Max: Within target × 1.5
   
✅ Error Rates:
   - 5xx errors: < 0.1%
   - 4xx errors: < 0.5%
   - Timeouts: < 0.05%
   
✅ Resource Utilization:
   - CPU: < 70%
   - Memory: < 80%
   - Disk: < 60%
   - Network: < 60%
   
✅ Availability:
   - Uptime: > 99.9%
   - Zero unplanned failovers
   - Zero data loss events
```

**Expected Results - FAIL Criteria:**

```
❌ Response Times:
   - Average > Target × 1.5
   - 95th percentile > Target × 2.0
   - Max > Target × 3.0
   
❌ Error Rates:
   - 5xx errors: > 0.5%
   - 4xx errors: > 1.0%
   - Timeouts: > 0.1%
   
❌ Resource Issues:
   - CPU > 85%
   - Memory > 90%
   - Disk > 80%
   - Network > 80%
   
❌ Availability:
   - Uptime < 99.5%
   - Any unplanned failovers
   - Any data loss
```

**Recovery Verification:**

```
POST-TEST VERIFICATION (30 minutes):
  1. Verify data consistency:
     Command: SELECT COUNT(*) FROM transactions WHERE created_at > SUBTIME(NOW(), '8:00:00');
             Cross-check against API logs and audit trail
  
  2. Check for connection pool leaks:
     Command: show processlist; (MySQL)
              Should return to baseline < 50 connections
  
  3. Verify cache consistency:
     Command: redis-cli INFO stats
              Check hit ratio > 80%, check for memory growth
  
  4. Database replication lag check:
     Command: SHOW SLAVE STATUS\G (should show 0 seconds behind)
  
  5. Review application error logs for warnings:
     Command: grep -c "ERROR" /var/log/application/app.log
              Should show < 10 errors during 8-hour load test
  
  6. Memory leak validation:
     - Compare process memory before and after load
     - Memory should return to baseline ± 10%
     - If memory grows > 20%, escalate for memory leak investigation
  
  7. File descriptor check:
     Command: lsof -p <pid> | wc -l
              Should return to baseline < 100 open files
  
  8. Session cookie validation:
     - Verify no stale sessions remain in session store
     - Confirm session cleanup ran properly
```

**Rollback Procedures:**

```
IF TEST FAILS - IMMEDIATE ACTIONS:

  1. STOP LOAD (Immediate):
     - Kill JMeter process: pkill -f jmeter
     - Confirm no load generators still running
     - Command: ps aux | grep -i jmeter
  
  2. ASSESS DAMAGE (5 minutes):
     - Check database integrity:
       mysql> CHECK TABLE *, REPAIR TABLE *;
     - Verify no corrupted transactions
     - Check if automatic failover was triggered
  
  3. RESTORE IF NEEDED (15 minutes):
     - If database is corrupted, restore from last backup:
       mysql -u admin -p < backup_latest.sql
     - Verify restoration: SELECT COUNT(*) FROM critical_tables;
  
  4. VALIDATE RECOVERY (10 minutes):
     - Run health check endpoint: curl http://api.example.com/health
     - Verify all services responding
     - Check database slave status
  
  5. INVESTIGATE (ongoing):
     - Collect logs for root cause analysis
     - Review monitoring dashboards for anomalies
     - Document findings in incident report
     - Plan corrective actions before retest
  
  6. RE-TEST AFTER FIX:
     - Fix identified issues (scaling, queries, connections)
     - Wait 24 hours for full system stabilization
     - Repeat test with reduced load (50% of peak) first
     - Increase to 100% only after 50% test passes
```

---

### Scenario 2: Peak Usage (Black Friday, End of Month)

**Objective:** Validate that the system can handle 1.5× normal peak load with graceful degradation and maintained availability.

**Test Duration:** 4 hours (can be compressed to 1 hour in lab)

**Test Procedures:**

```
PRE-TEST (30 minutes before):
  1. Run Normal Business Day baseline first (validate system is healthy)
  2. Scale infrastructure up:
     - Kubernetes: kubectl scale deployment app-api --replicas=20 (up from 10)
     - Database: Verify read replicas are synced
     - Load balancers: Confirm all healthy
  3. Enable all caching layers:
     - Redis: Increase cache TTL by 50%
     - CDN: Verify cache is fully warmed
     - Application cache: Set to max capacity
  4. Clear any bottleneck services:
     - Message queue: Drain any pending tasks
     - Background job queue: Verify empty
  5. Set monitoring thresholds to ALERT (not critical yet)

RAMP UP PHASE (1 hour):
  Step 1 (0:00-0:15): 1.0× peak (baseline from normal day)
    - Concurrent users: Small=150, Medium=1,500, Enterprise=15,000
    - Verify: All metrics nominal
  
  Step 2 (0:15-0:45): 1.25× peak
    - Concurrent users: Small=190, Medium=1,875, Enterprise=18,750
    - Ramp rate: 2 users/second
    - Monitor for alerts
  
  Step 3 (0:45-1:00): 1.5× peak (target)
    - Concurrent users: Small=225, Medium=2,250, Enterprise=22,500
    - Ramp rate: 1 user/second (careful ramp)
    - Hold for remainder of hour

SUSTAINED PEAK PHASE (3 hours):
  - Maintain 1.5× peak concurrent users ± 5%
  - Inject realistic high-volume behavior:
    • Shopping behavior: 50% product searches, 30% checkout operations, 20% reviews
    • API rate limits: Expect some requests to be rate-limited (should queue/retry)
    • Concurrent report generation: 10% of users running simultaneous reports
  - Randomly trigger failover scenarios (but monitor carefully):
    • Database replica failover (if highly available)
    • Single API server restart (1 per hour max)
  - Monitor for cascading failures or resource exhaustion

RAMP DOWN PHASE (45 minutes):
  - Step 1 (3:00-3:15): Reduce to 1.25× peak
  - Step 2 (3:15-3:45): Reduce to 0.75× peak
  - Step 3 (3:45-4:00): Reduce to baseline
```

**Metrics to Monitor:**

```
PRIMARY SLA METRICS:
  - API response time (95th %ile): Target < Target_SLA × 1.2
  - Database query time (95th %ile): Target < 100ms
  - Availability: Target > 99.5% (allow slight degradation)
  - Error rate: Target < 0.5% (10× normal, but acceptable)

DEGRADATION METRICS (track the actual degradation):
  - Response time increase: Should be < 10% vs normal peak
    If > 10%, mark as FAIL
  - Error rate increase: Should be < 5× vs normal peak
    If > 10×, mark as FAIL
  - Queue depth: Monitor request queue length
    Target: < 1000 queued requests at any time
  - Request drop rate: Target = 0% (never drop requests, only queue)

RESOURCE EXHAUSTION SIGNALS:
  - CPU utilization: Alert if > 85%, fail if > 95%
  - Memory: Alert if > 85%, fail if > 95%
  - Database connections: Alert if > 80% of pool, fail if exhausted
  - Network bandwidth: Alert if > 80%, fail if > 95%
  - Open file descriptors: Alert if > 80% of system limit

CAPACITY PLANNING SIGNALS:
  - If CPU reaches 80%+: Plan for horizontal scaling (more API servers)
  - If memory reaches 80%+: Increase cache TTL or reduce retained data
  - If disk reaches 80%+: Plan for archive/cleanup strategy
  - If network reaches 80%+: Upgrade network circuits
```

**Tools & Commands:**

```bash
# Apache JMeter with spike pattern
cat > spike_scenario.jmx << 'EOF'
<!-- JMeter test plan with spike pattern -->
<!-- Ramp to 1.5× peak, hold 3 hours, ramp down -->
<!-- See LoadTest_PeakUsage.jmx for full configuration -->
EOF

jmeter -n -t LoadTest_PeakUsage.jmx -l results_peak.jtl -e -o report_peak/

# Kubernetes monitoring during peak load
# Terminal 1: Monitor pod scaling
kubectl get pods -w | grep app-api

# Terminal 2: Monitor resource requests
watch -n 5 'kubectl top pods | grep app-api'

# Terminal 3: Monitor service latency (if using Istio/service mesh)
istioctl analyze -all-namespaces

# Check API queue depth (if using message queue)
# RabbitMQ example:
curl -u guest:guest http://localhost:15672/api/queues | jq '.[] | {name: .name, messages: .messages}'

# MySQL performance schema to track query execution
mysql> SELECT SUM(COUNT_STAR) as total_queries,
         ROUND(SUM(SUM_TIMER_WAIT)/1000000000000, 2) as total_time_sec,
         ROUND(AVG(AVG_TIMER_WAIT)/1000000000, 3) as avg_time_ms
       FROM performance_schema.events_statements_summary_global_by_event_name;

# Monitor for database lock contention
mysql> SHOW ENGINE INNODB STATUS\G | grep -A 5 "TRANSACTIONS"

# Request queue monitoring (if using load balancer with queue)
# Check HAProxy stats
curl -s http://localhost:8404/stats

# Real-time error rate monitoring
tail -f /var/log/application/app.log | \
  awk '/ERROR|TIMEOUT/ {errors++} /requests/ {total++} \
       END {if (total > 0) print "Error rate: " errors/total*100 "%"}'
```

**Expected Results - PASS Criteria:**

```
✅ Performance Degradation (acceptable):
   - Response time 95th %ile: < (Normal SLA × 1.2) + 50ms
   - Database query time: < 150ms (95th %ile)
   - Error rate increase: < 5× normal (e.g., 0.1% → 0.5%)
   
✅ Availability:
   - Uptime: > 99.5% (slight degradation OK)
   - No unplanned failovers
   - Queue depths normalize after spike

✅ Resource Behavior (capacity visible):
   - CPU: < 85%
   - Memory: < 85%
   - Database connections: < 80% of pool
   - Disk: < 80%
   - Network: < 80%
   
✅ Request Handling:
   - Zero requests dropped (all queued)
   - Queue resolves within 2 minutes of spike end
   - No cascade failures
```

**Expected Results - FAIL Criteria:**

```
❌ Performance Unacceptable:
   - Response time 95th %ile: > (Normal SLA × 1.5)
   - Error rate: > 10× normal (e.g., 0.1% → > 1%)
   - Requests being dropped (not queued)
   
❌ Resource Exhaustion:
   - CPU > 95%
   - Memory > 95%
   - Database connection pool exhausted
   - Requests timing out waiting for connections
   
❌ Cascading Failures:
   - Unplanned failovers occur
   - Some services stop responding
   - Queue grows unbounded (not resolving)
   - Memory leaks detected during sustained peak
```

**Recovery Verification:**

```
POST-PEAK RECOVERY VERIFICATION (30 minutes):
  1. Verify queue drained:
     Command: Check request queue length is < 10
              Should take < 5 minutes after spike ends
  
  2. Database replication catch-up:
     Command: SHOW SLAVE STATUS\G (should show 0 seconds behind)
              Must catch up within 5 minutes
  
  3. Memory restoration:
     - Compare memory usage to Normal Day baseline
     - Should return to baseline ± 15% (caching may keep more data)
  
  4. CPU return to normal:
     - CPU should drop to < 50% within 2 minutes of ramp-down
  
  5. Verify no data loss:
     Command: Audit transaction count matches expected
              Run data integrity checks
  
  6. Clear any error artifacts:
     - Check for orphaned transactions
     - Verify no stuck connections
     - Clean up temporary files from peak burst
  
  7. Scaling verification:
     - Confirm auto-scaling removed extra pods/instances
     - Kubernetes: kubectl get pods should show normal replicas
     - Confirm no "crashloop" or failed pods
```

**Rollback Procedures:**

```
IF PEAK LOAD TEST FAILS:

  1. IMMEDIATE STOP (< 1 minute):
     - Kill all load generators
     - Command: pkill -f jmeter; pkill -f locust
     - Verify: ps aux | grep -E "jmeter|locust"
  
  2. SCALE DOWN (< 2 minutes):
     - Kubernetes scale down:
       kubectl scale deployment app-api --replicas=5 (back to baseline)
     - Database: Verify no corruption from sudden drop
     - Cache layers: Clear if needed to free memory
  
  3. ASSESS WHAT FAILED (5 minutes):
     - Identify bottleneck: CPU? Memory? Disk? Network? Database?
     - Check monitoring dashboards for correlations
     - Review error logs for specific failure modes
     - Collect metrics for analysis (export Prometheus data, etc.)
  
  4. PRIORITIZED FIXES (team discussion):
     Rank by impact:
     a) DATA LOSS: Restore from backup immediately, highest priority
     b) CASCADE FAILURES: Fix architectural weak points
     c) RESOURCE EXHAUSTION: Optimize code or scale infrastructure
     d) PERFORMANCE: Optimize slow queries or caching
  
  5. REMEDIATION (1-2 days):
     Examples:
     - Add more database connections to pool
     - Optimize N+1 queries in hot paths
     - Increase cache TTL for read-heavy operations
     - Add more API server replicas
     - Upgrade network capacity
     - Implement request rate limiting per user
  
  6. RE-TEST PLAN:
     - Start with 1.25× peak (conservative)
     - Only advance to 1.5× after passing
     - If fails at 1.25×, need deeper investigation
     - Don't proceed to production without passing 1.5× peak test
```

---

### Scenario 3: Database Failure (Replica Failover)

**Objective:** Validate that database failover happens automatically, with minimal downtime and zero data loss.

**Test Duration:** 15 minutes (5 min failover + 10 min verification)

**Test Procedures:**

```
PRE-TEST (30 minutes before):
  1. Establish stable baseline:
     - Run Normal Business Day scenario (medium load, steady state)
     - Wait 10 minutes for system to stabilize
     - Verify: Replication lag = 0 seconds
  2. Confirm replica is fully synced:
     Command: SHOW SLAVE STATUS\G
     Verify:
       - Slave_IO_Running: Yes
       - Slave_SQL_Running: Yes
       - Seconds_Behind_Master: 0
  3. Set up monitoring:
     - Open real-time dashboard showing replication lag
     - Prepare command to monitor failover progress
     - Alert on any failed transactions
  4. Prepare rollback:
     - Take backup of current state
     - Document exact binary log position
  
FAILOVER PHASE (5 minutes):
  
  T+0:00 - INJECT FAILURE:
    Command: Kill primary database connection
    Option A (soft shutdown):
      mysql -u admin -p -e "SHUTDOWN;"
    
    Option B (network disconnect - more realistic):
      iptables -A OUTPUT -d <primary-db-ip> -j DROP
      iptables -A INPUT -s <primary-db-ip> -j DROP
    
    Option C (simulated slow query):
      # This is safer for learning - doesn't actually kill database
      # But doesn't test true failover - use for first test only
      mysql -u admin -p -e "SET GLOBAL max_connections=1;"
  
  T+0:05 - EXPECT FAILOVER TO START:
    - Application should detect connection failure
    - Failover health check should trigger
    - Replica promotion should begin
    - Command to monitor:
      watch -n 1 'mysql -u admin -p -h <replica-ip> \
                   -e "SHOW SLAVE STATUS\G" | grep -E "Exec_Master_Log_Pos|Seconds"'
  
  T+1:00 - EXPECT REPLICA PROMOTED:
    - Replica should be promoted to primary
    - New connections should route to replica (now primary)
    - Existing connections may show brief error then reconnect
    - Command to verify:
      mysql -u admin -p -h <replica-ip> -e "SHOW MASTER STATUS\G"
  
  T+5:00 - FAILOVER COMPLETE:
    - New primary fully operational
    - Applications reconnected
    - Ready for verification

VERIFICATION PHASE (10 minutes):
  
  T+5:00 to T+15:00 - VALIDATE STATE:
    1. Verify new primary is healthy:
       Command: mysql -u admin -p -h <replica-ip> \
                 -e "SELECT COUNT(*) FROM mysql.user; SHOW MASTER STATUS\G"
    
    2. Check data integrity:
       Command: SELECT COUNT(*) FROM <critical_table>;
               Compare with pre-failure count
    
    3. Verify zero transaction loss:
       Command: Select transaction count from logs
                mysql> SELECT SUM(COUNT_BYTES) FROM mysql.binary_log \
                       WHERE timestamp >= '<T+0:00>';
    
    4. Check for any pending transactions:
       Command: SELECT * FROM information_schema.PROCESSLIST \
                WHERE command != 'Sleep';
    
    5. Monitor application error logs:
       Command: tail -f /var/log/application/app.log | \
                grep -E "Database reconnect|Connection pool|FAIL"
               Should show brief reconnection, then resume normal operation
    
    6. Verify user sessions persisted:
       Command: Redis: redis-cli GET <session:user:123>
                Should show session data intact
```

**Metrics to Monitor:**

```
FAILOVER TIMING METRICS:
  - Time to detect failure: Target < 10 seconds (application health check)
  - Time to failover decision: Target < 5 seconds
  - Time to replica promotion: Target < 10 seconds
  - Total failover time: Target < 30 seconds
  - Application reconnection time: Target < 2 seconds

DATA CONSISTENCY METRICS:
  - Transactions lost: Target = 0
  - Data consistency issues: Target = 0
  - Replication lag (new primary to standby): Should re-establish < 5 sec
  - Binary log position match: Before and after should match

CONNECTION METRICS:
  - Dropped connections: Track number and duration
  - Connection pool state: Monitor for leaks during failover
  - Stale connections: Should clear < 5 seconds
  - Reconnection success rate: Target = 100%

ERROR METRICS:
  - Database connection errors: Monitor for spike
  - SQL query errors: Should be minimal (< 5 errors during failover)
  - Application errors (5xx): Should spike briefly < 1 second
  - User-visible errors: Target = 0 (application should handle gracefully)

PERFORMANCE METRICS DURING FAILOVER:
  - Query latency: May spike but should normalize < 2 seconds
  - Request error rate: May spike but should recover < 2 seconds
  - API availability: Target > 99% (1 request/100 may fail during 30-sec failover)
```

**Tools & Commands:**

```bash
# Monitor replication lag in real-time
watch -n 1 'mysql -u admin -p -h <primary-ip> \
  -e "SHOW SLAVE STATUS\G" | grep "Seconds_Behind_Master"'

# Detect database unavailability (simulates app health check)
# Runs every second, fails fast to trigger failover
while true; do
  if mysql -u app -p -h <db-host> -e "SELECT 1" 2>/dev/null; then
    echo "$(date): Database OK"
  else
    echo "$(date): DATABASE DOWN - INITIATING FAILOVER"
    # Trigger failover logic (DNS switch, connection pool reset, etc.)
  fi
  sleep 1
done

# Promote replica to primary (manual failover if auto-failover unavailable)
# MySQL (5.7+)
mysql -u admin -p -h <replica-ip> -e "STOP SLAVE; RESET SLAVE ALL;"

# MySQL 8.0+
mysql -u admin -p -h <replica-ip> -e "STOP SLAVE; RESET REPLICA ALL;"

# Verify new primary is operational
mysql -u admin -p -h <replica-ip> -e "SHOW MASTER STATUS\G"

# Monitor application error logs during failover
tail -f /var/log/application/app.log | \
  grep -E "Connection error|Failover|Reconnect" | \
  tee failover_app_log.txt

# Kubernetes: Monitor database pod failover (if using StatefulSet)
kubectl get events --sort-by='.lastTimestamp' | tail -20

# Network simulation: Inject network partition
# Create artificial network latency or disconnect (Linux only)
# CAUTION: Be ready to revert!

# Inject network packet loss to primary (simulate failure)
sudo tc qdisc add dev eth0 root netem loss 100%

# To revert:
sudo tc qdisc del dev eth0 root

# Kill primary database more forcefully
# WARNING: This is destructive - only on test environment
kill -9 $(pgrep mysqld)

# Monitor binary log to detect data loss
mysqlbinlog /var/log/mysql/mysql-bin.000001 | \
  tail -100 | \
  grep -E "BEGIN|COMMIT|INSERT|UPDATE|DELETE"

# Check transaction count before and after
mysql -u admin -p -e "SELECT COUNT(*) FROM mysql.transaction_log;"

# Prometheus: Query failover-related metrics (if instrumented)
curl -s 'http://localhost:9090/api/v1/query?query=mysql_failovers_total'
curl -s 'http://localhost:9090/api/v1/query?query=mysql_failover_duration_seconds'
```

**Expected Results - PASS Criteria:**

```
✅ Failover Timing:
   - Detection time: < 15 seconds
   - Failover completion: < 30 seconds
   - Application reconnection: < 5 seconds
   - Total user impact: < 1 minute

✅ Data Integrity:
   - Zero transaction loss
   - All data consistency checks pass
   - Binary log positions match (before/after)
   - No orphaned transactions
   
✅ Availability:
   - New primary fully operational
   - Replication chain re-established
   - All applications reconnected
   - User sessions intact
   
✅ Application Behavior:
   - Graceful error handling (no crashes)
   - Connection pool properly managed
   - Error logs show controlled failover
   - User-visible errors < 5 (brief spike during transition)
```

**Expected Results - FAIL Criteria:**

```
❌ Failover Issues:
   - Detection time > 60 seconds
   - Failover not complete within 5 minutes
   - Replica fails to promote (doesn't have required privileges)
   
❌ Data Loss:
   - Any transaction loss detected
   - Binary log positions don't match
   - Replication lag shows missed transactions
   - Data integrity checks fail
   
❌ Connection Problems:
   - Applications fail to reconnect (pool exhausted)
   - Stale connections never clear (memory leak)
   - Connection pool accumulates dead connections
   
❌ Cascading Failures:
   - Failover triggers other component failures
   - Application crashes (not graceful)
   - User data corruption
```

**Recovery Verification:**

```
POST-FAILOVER VERIFICATION (10 minutes):
  1. Verify new primary is accepting writes:
     Command: mysql -u admin -p -h <new-primary> \
              -e "INSERT INTO test_table VALUES (NOW()); SELECT COUNT(*) FROM test_table;"
  
  2. Check old primary can be recovered:
     - Was it shut down gracefully or crashed?
     - If graceful: Can start normally, may auto-recognize as replica
     - If crashed: May need recovery (mysql_upgrade, repair table, etc.)
  
  3. Re-establish replication chain:
     If original primary is recoverable:
     - Start old primary as new slave
     - Point to new master
     - Wait for replication lag to clear
     - Command: 
       CHANGE MASTER TO MASTER_HOST='<new-primary>', ...;
       START SLAVE;
       SHOW SLAVE STATUS\G (verify running)
  
  4. Verify standby re-sync:
     - New standby (old primary) should start replicating
     - Replication lag should clear within minutes
     - No replication errors should appear
  
  5. Stability check (5 more minutes of load):
     - Run light load (100 RPS) for 5 minutes
     - Verify no errors
     - Confirm replication still healthy
     - Monitor for any delayed failures
```

**Rollback Procedures:**

```
IF FAILOVER TEST FAILS:

  1. STOP TEST (Immediate):
     - Kill load generator
     - Command: pkill -f jmeter
  
  2. ASSESS FAILURE (5 minutes):
     - Did data get lost? (most critical)
     - Did failover not complete?
     - Did old primary crash?
     - Identify what broke
  
  3. RECOVERY OPTIONS:
  
     Option A: Data loss occurred
       - This is CRITICAL - indicates replication configuration problem
       - Restore from backup immediately
       - Investigate why data was lost (async replication? Too late detection?)
       - Increase backup frequency until root cause fixed
  
     Option B: Failover too slow (> 1 minute)
       - Application health check might be misconfigured
       - Failover decision logic needs faster detection
       - Consider reducing health check interval
       - Add manual failover testing to debug
  
     Option C: Failover didn't complete
       - Likely permission or configuration issue
       - Check if replica has replication privileges
       - Verify GTID sync (if using GTID replication)
       - Test manual promotion: STOP SLAVE; RESET SLAVE ALL;
  
     Option D: Applications didn't reconnect
       - Connection pool may not be resetting properly
       - Check application connection retry logic
       - Verify DNS failover (if using DNS switching)
       - Test app health check endpoint
  
  4. MANUAL RECOVERY:
     If failover didn't complete, manually promote:
     
     mysql -u admin -p -h <replica-ip> -e "
       STOP SLAVE;
       RESET SLAVE ALL;
       -- Verify no pending transactions
       SELECT * FROM INFORMATION_SCHEMA.PROCESSLIST WHERE COMMAND != 'Sleep';
     "
  
  5. RE-BASELINE:
     - Don't retest until root cause identified
     - Make configuration or code changes
     - Restart services
     - Verify replication health with simple test first
     - Then restart full failover test from beginning
  
  6. ESCALATE IF NEEDED:
     - If data loss: Critical issue, escalate to DBA
     - If repeated failures: Architecture review needed
     - If > 2 test cycles fail: May not be production-ready
```

---

### Scenario 4: Network Latency (High-Latency WAN Link)

**Objective:** Validate that application remains usable when WAN latency increases to 500ms+, simulating remote office or geographic challenges.

**Test Duration:** 10 minutes (sustained high latency)

**Test Procedures:**

```
PRE-TEST (30 minutes before):
  1. Establish baseline metrics with normal 50ms latency
     - Run for 5 minutes
     - Measure: Response times, error rates, user experience
  2. Identify network path to inject latency:
     - Is this WAN link to database? To API? To both?
     - If multi-tier: Inject latency at each tier separately
  3. Network latency injection setup (Linux):
     - Identify network interface: ip route | grep default
     - Prepare tc (traffic control) command
  4. Alert thresholds:
     - Set monitoring alert at 300ms latency
     - Set critical alert at 600ms latency

RAMP UP LATENCY PHASE (2 minutes):
  
  T+0:00 - Inject 100ms additional latency:
    Command: tc qdisc add dev eth0 root netem delay 100ms
    Verify: ping -c 5 <target> shows ~150ms round-trip (50ms baseline + 100ms added)
    Load: Light load (50 concurrent users)
    Verify: Application still responsive
  
  T+1:00 - Inject 300ms additional latency:
    Command: tc qdisc change dev eth0 root netem delay 300ms
    Total latency: ~350ms round-trip
    Verify: ping -c 5 <target> shows ~350ms
    Load: Increase to 50% peak (Small=75, Medium=750, Enterprise=7,500)
    Verify: Response times degraded but still usable

SUSTAINED HIGH LATENCY PHASE (5 minutes):
  
  T+2:00 - Inject 500ms additional latency (target scenario):
    Command: tc qdisc change dev eth0 root netem delay 500ms
    Total latency: ~550ms round-trip
    Load: Increase to 100% peak (Small=150, Medium=1,500, Enterprise=15,000)
    
    Behavior to test:
    - Long-running queries (should not timeout)
    - User session management (should not expire)
    - File uploads (should handle delays gracefully)
    - Form submissions (should validate before timeout)
    - Real-time features (WebSocket, polling) should still work
    - Database replication (may lag but should catch up)
  
  T+7:00 - Continue monitoring high latency
    - Check for cascading effects (is anything worse than 2× latency?)
    - Verify no timeout errors
    - Confirm users can still complete operations
    - Monitor for client-side errors (browser timeouts)

RECOVERY PHASE (3 minutes):
  
  T+10:00 - Remove latency injection:
    Command: tc qdisc del dev eth0 root
    Verify: Response times return to baseline
    Verify: No stuck connections or pending requests
    Load: Continue at 100% peak for 2 minutes to verify recovery
    
  T+12:00 - Return to normal, end test

OPTIONAL VARIATIONS (if first test passes):
  After passing basic test, repeat with:
  - Higher latency (750ms, 1000ms) to find breaking point
  - Latency jitter (delay varies 400-600ms randomly)
  - Packet loss combined with latency (500ms latency + 1% loss)
  - Latency asymmetric (request vs response latencies different)
```

**Metrics to Monitor:**

```
LATENCY METRICS:
  - Network round-trip time (RTT): 50ms (baseline) → 550ms (target)
  - Application response time: Monitor for degradation
    Target: Should increase proportionally but < 2× for simple operations
  - Database query time: May increase due to network latency
    Target: < 1500ms (should include 500ms WAN latency + database processing)
  - API response time: May approach client timeout threshold
    Target: Keep < 20 seconds (typical browser default)

USER EXPERIENCE METRICS:
  - Page load time: Track degradation
    Baseline: < 2 seconds
    Target with latency: < 5 seconds (acceptable for degraded WAN)
  - Form submission time: Should tolerate latency gracefully
    Target: User gets response within 10 seconds
  - File upload progress: Should show progress (not stall silently)
    Target: No timeout errors, smooth progress indication

ERROR METRICS:
  - Timeout errors: Target = 0 (should not timeout, just be slow)
  - Connection reset errors: Target = 0
  - Incomplete transfers: Target = 0
  - Browser-side errors: Target = 0

CONNECTION METRICS:
  - Open connections: Should not accumulate (eventual reuse)
  - Connection timeout threshold: Monitor for
  - Keep-alive functionality: Should maintain connections across latency
  - Connection pool state: Should handle slow connections gracefully

RESOURCE UTILIZATION:
  - Memory (pending requests): May increase due to slow processing
    Target: < 85% (more connections held longer)
  - CPU: Monitor for increased context switching
    Target: < 70%
  - Network buffers: May increase
    Target: < 80% utilization

DATABASE REPLICATION METRICS:
  - Replication lag: May increase
    Baseline: 0 seconds
    Target: < 5 seconds (latency adds to replication delay)
  - Slave I/O status: Should remain running
  - Slave SQL status: Should remain running
```

**Tools & Commands:**

```bash
# 1. NETWORK LATENCY INJECTION (Linux with tc/netem)

# Check current interface
ip route | grep default
# Example: dev eth0

# Add initial latency (100ms)
sudo tc qdisc add dev eth0 root netem delay 100ms

# Verify latency with ping
ping -c 5 <target-host>
# Should show increased RTT

# Update latency to higher value (500ms)
sudo tc qdisc change dev eth0 root netem delay 500ms

# Add jitter (optional - latency varies ±50ms)
sudo tc qdisc change dev eth0 root netem delay 500ms 50ms

# Add latency + packet loss (optional - more realistic WAN condition)
sudo tc qdisc change dev eth0 root netem delay 500ms loss 1%

# Remove latency injection
sudo tc qdisc del dev eth0 root

# 2. VERIFY LATENCY

# Real-time latency monitoring
watch -n 1 'ping -c 1 <target> | grep time='

# More detailed latency statistics
ping -c 100 <target> | tail -4
# Shows min/avg/max/stddev

# 3. LOAD GENERATION WITH LATENCY

# Start JMeter with latency scenario
jmeter -n -t LoadTest_HighLatency.jmx -l results_latency.jtl

# 4. MONITOR APPLICATION RESPONSE TIMES

# Real-time response time tracking
curl -w "@curl-format.txt" \
     -o /dev/null -s http://api.example.com/endpoint

# Monitor multiple requests
for i in {1..100}; do
  time curl -s http://api.example.com/health > /dev/null
  sleep 1
done

# 5. MONITOR DATABASE REPLICATION LAG

mysql -u admin -p -e "
  SHOW SLAVE STATUS\G | grep Seconds_Behind_Master
" | watch -n 2 'tail -1'

# 6. MONITOR CLIENT-SIDE ERRORS

tail -f /var/log/application/client.log | \
  grep -E "timeout|ERROR|failed"

# 7. SYSTEM RESOURCE MONITORING DURING LATENCY

# Terminal 1: CPU & Memory
top -b -d 2 | head -20

# Terminal 2: Network interface
iftop -n -s 60

# Terminal 3: Disk I/O
iostat -x 1

# Terminal 4: Open connections
watch -n 2 'netstat -an | grep ESTABLISHED | wc -l'

# 8. BROWSER-SIDE MONITORING (if testing web app)

# Check browser console for errors (would need Selenium or similar)
# Or use curl to simulate browser requests
curl -v http://app.example.com/page 2>&1 | grep -E "time|error|timeout"

# 9. DATABASE PERFORMANCE DURING LATENCY

mysql> SELECT
  COUNT_STAR,
  SUM_TIMER_WAIT/COUNT_STAR/1000000000 as avg_ms
FROM performance_schema.events_statements_summary_global_by_event_name
WHERE EVENT_NAME LIKE '%/%'
ORDER BY SUM_TIMER_WAIT DESC;

# 10. VISUALIZE LATENCY IMPACT

# Generate response time report during latency
jmeter -g results_latency.jtl -o report_latency/
# Open report_latency/index.html in browser

# Or parse JTL and show statistics
awk -F, '{
  if (NR > 1 && $2 == "true") {
    total += $5; count++; max = ($5 > max ? $5 : max)
  }
}
END {print "Avg:", total/count, "ms, Max:", max, "ms, Count:", count}' \
  results_latency.jtl
```

**Expected Results - PASS Criteria:**

```
✅ Application Usability:
   - No timeout errors (application handles delays gracefully)
   - File uploads/downloads complete successfully
   - Form submissions succeed (not abandoned due to slow response)
   - Real-time features degrade gracefully (not break)
   
✅ Response Time Degradation (acceptable):
   - API response time increase: < 2× normal
     Example: If normal = 200ms, latency test max should be < 400ms
   - Percentage of requests exceeding timeout: < 1%
   - No cascade failures (latency doesn't cause resource exhaustion)
   
✅ Connection Management:
   - No connection pooling exhaustion
   - Connections eventually reuse (not leak)
   - Keep-alive maintains connections across latency
   - No hanging connections
   
✅ Database Replication:
   - Replication continues despite latency
   - Slave lag increases but doesn't stall
   - Replication lag < 10 seconds
   - Slave I/O and SQL remain running
   
✅ User Experience:
   - Users see progress indicators (not frozen screen)
   - Application remains responsive to new requests
   - No browser timeout errors (< 1%)
   - Performance degrades gracefully (not suddenly)
```

**Expected Results - FAIL Criteria:**

```
❌ Timeout Issues:
   - Requests timeout before completing
   - Application or database timeouts triggered
   - Browser timeout errors > 5%
   
❌ Resource Exhaustion:
   - Memory grows unbounded (pending requests accumulate)
   - Connection pool exhausted
   - CPU spiking unexpectedly
   - File handles leak
   
❌ Cascading Failures:
   - Latency causes other components to fail
   - Database replication breaks (Slave lag > 30 seconds)
   - Automatic failover triggers inappropriately
   - Other services degraded beyond latency alone
   
❌ Data Issues:
   - Incomplete transactions
   - File uploads truncated
   - Database queries interrupted
   - Inconsistent state
```

**Recovery Verification:**

```
POST-LATENCY RECOVERY VERIFICATION (5 minutes):
  1. Remove network latency:
     Command: sudo tc qdisc del dev eth0 root
     Verify: ping shows normal latency (50ms round-trip)
  
  2. Verify system return to baseline:
     Command: Monitor response times for 2 minutes
              Should return to < 200ms within 30 seconds
  
  3. Check for accumulated issues:
     - Connection pool: Should normalize
     - Memory usage: Should decrease
     - Pending requests queue: Should be empty
     - Database replication: Lag should return to 0
  
  4. Verify data consistency:
     Command: Cross-check transaction count
              Verify no dropped requests during latency period
  
  5. Run health check:
     Command: curl http://api.example.com/health -v
              Should return 200 OK with healthy status
  
  6. Confirm no lingering errors:
     Command: tail -20 /var/log/application/app.log
              Should not show timeout or connection errors
```

**Rollback Procedures:**

```
IF HIGH LATENCY TEST FAILS:

  1. REMOVE LATENCY IMMEDIATELY:
     Command: sudo tc qdisc del dev eth0 root
     Verify: Response times return to normal within 1 minute
  
  2. ASSESS FAILURE (5 minutes):
     - What specifically broke?
       • Timeout errors? (need longer timeout)
       • Memory leak? (connection/request accumulation)
       • Cascading failure? (latency exposed other bug)
     - Is this a dealbreaker or minor issue?
  
  3. ANALYZE ROOT CAUSE:
     - Identify bottleneck: Which requests hang?
     - Are connection timeouts too short?
     - Is there unbounded queuing?
     - Any retry loops making it worse?
  
  4. PRIORITIZE FIXES:
     a) If timeout errors: Increase timeout threshold or optimize code
     b) If memory leak: Fix connection/request accumulation
     c) If cascade: Fix assumption of fast responses elsewhere
     d) If WAN-specific: May accept as expected (not a bug)
  
  5. VERIFY FIXES (1-2 days):
     - Fix identified issues
     - Re-test with 300ms latency first (conservative)
     - Increase to 500ms only after passing
     - Consider re-testing at 750ms (worst case)
  
  6. ACCEPT RESULTS:
     - Some latency impact is expected/acceptable
     - Don't demand 0ms latency impact (impossible with WAN)
     - Focus on graceful degradation, not elimination
     - Ensure no data loss or cascade failures
```

---

### Scenario 5: Geographic Failover (US DC Down)

**Objective:** Validate that traffic successfully fails over from primary US data center to secondary DC (EMEA or APAC), with automatic user redirection and minimal downtime.

**Test Duration:** 30 minutes (5 min failover + 20 min recovery + 5 min verification)

**Test Procedures:**

```
PRE-TEST (45 minutes before):
  1. Verify both data centers are healthy:
     - Primary US-EAST: Healthy, handling traffic
     - Secondary DC (US-WEST or EMEA): Warmed up, ready
     - Database replication: Bi-directional sync, 0 lag
     - Cross-DC latency: < 50ms (measure with ping)
  
  2. Confirm global load balancer is configured:
     - Primary weight: 70% traffic → US-EAST
     - Secondary weight: 30% traffic → US-WEST (or other)
     - Or: Both 50/50 if active-active
     - Verify: DNS resolves to load balancer IP
  
  3. Distribute load across both DCs:
     - US-EAST: 70% of users (or 50% if active-active)
     - US-WEST: 30% of users
     - Total load: 1,500 concurrent users (medium project size)
     - Run for 10 minutes to establish steady state
  
  4. Set up monitoring dashboards:
     - US-EAST health metrics
     - US-WEST health metrics
     - Global load balancer status
     - User requests by DC
     - Failover timing
  
  5. Prepare failover trigger:
     - Script to disable US-EAST DC
     - Script to verify failover occurred
     - Rollback script to restore US-EAST

STEADY STATE PHASE (10 minutes):
  - Run normal load on both DCs
  - Verify traffic distribution
    - US-EAST: ~1,050 users (70%)
    - US-WEST: ~450 users (30%)
  - Confirm replication is synced
  - Establish baseline metrics:
    - Response time
    - Error rate
    - Database consistency

DC FAILURE INJECTION (5 minutes):
  
  T+0:00 - Simulate US-EAST DC failure:
    
    Option 1: Graceful shutdown (simulates planned failure)
      - Drain connections: Set weight to 0% on load balancer
      - Wait 60 seconds for in-flight requests to complete
      - Shut down load balancer: service lb stop
      - Shut down web servers: docker-compose down (or similar)
    
    Option 2: Network isolation (simulates network partition)
      - Better test of detection time
      - Block all traffic from monitoring system:
        iptables -A INPUT -s <monitoring-system> -j DROP
      - Block all outbound traffic from DC:
        iptables -A OUTPUT -o eth0 -j DROP
    
    Option 3: Chaos engineering tool (automated)
      - Using Gremlin or similar:
        gremlin unleash failure --target us-east-dc \
                                --impact complete-outage \
                                --duration 5m
  
  T+0:30 - Expect failover to begin:
    - Load balancer should detect DC is unhealthy (health check fails)
    - Global routing should redirect traffic to US-WEST
    - Database replication should be promoted (US-WEST becomes primary)
    - DNS may update (depending on TTL)
    - Commands to monitor failover:
      
      # Monitor load balancer status
      curl -s http://lb-admin:8080/api/health | jq '.datacenters[]'
      
      # Monitor DNS changes (if using Route 53 or similar)
      watch -n 2 'dig @<dns-server> api.example.com +short'
      
      # Monitor database replication
      mysql -u admin -p -h <us-west-db> -e "SHOW MASTER STATUS\G"
      
      # Monitor user connection distribution
      tcpdump -i eth0 'dst port 443' | wc -l
  
  T+1:00 - Expect complete failover:
    - All traffic should be routing to US-WEST
    - US-WEST should be primary database
    - Users should be reconnected
    - Commands to verify:
      
      # Verify no traffic to US-EAST
      curl -f http://us-east-lb.example.com/health (should fail or timeout)
      
      # Verify US-WEST is handling all traffic
      tcpdump -i eth0-west 'dst port 443' | wc -l (should show traffic)
      
      # Verify database replication chain
      mysql -u admin -p -h <us-west-db> -e "SHOW MASTER STATUS\G"
      
      # Verify user sessions still valid
      redis-cli GET session:user:123 (should still return session data)

RECOVERY PHASE (10 minutes):
  
  T+15:00 - Continue monitoring US-WEST handling full load:
    - Verify no capacity issues
    - Verify data consistency
    - Verify real-time features working
    - Commands:
      - Monitor US-WEST CPU/Memory: top
      - Monitor US-WEST response times: JMeter dashboard
      - Monitor database: SHOW PROCESSLIST;
  
  T+25:00 - Re-enable US-EAST (if safe):
    - Start services in US-EAST
    - Verify it comes up as slave (not primary)
    - Wait for replication to catch up
    - Gradually shift traffic back to US-EAST
    - Commands:
      
      # Start services in US-EAST
      docker-compose up
      
      # Wait for health checks to pass
      watch 'curl -f http://us-east-lb.example.com/health'
      
      # Set up replication to US-WEST (now primary)
      mysql -u admin -p -h <us-east-db> -e "
        CHANGE MASTER TO
          MASTER_HOST='<us-west-db>',
          MASTER_PORT=3306,
          MASTER_USER='repl',
          MASTER_PASSWORD='password',
          MASTER_AUTO_POSITION=1;
        START SLAVE;
        SHOW SLAVE STATUS\G
      "
      
      # Gradually re-enable traffic
      # Set load balancer: US-WEST 100% → 70%, US-EAST 0% → 30%
      
  T+30:00 - Verify system returned to normal:
    - Traffic distribution back to 70/30 or 50/50
    - Both DCs healthy
    - Replication synced
    - No errors during transition

VERIFICATION PHASE (5 minutes):
  - Final health checks (see verification section below)
```

**Metrics to Monitor:**

```
FAILOVER TIMING METRICS (Primary measure of success):
  - Failure detection time: Time until system detects DC is down
    Target: < 30 seconds (health check interval)
    Measured: T_first_failed_health_check
  
  - Failover decision time: Time from detection to routing change
    Target: < 10 seconds
    Measured: T_first_traffic_to_secondary - T_detection
  
  - User redirect time: Time for users to reconnect to secondary DC
    Target: < 2 minutes (includes DNS TTL timeout)
    Measured: T_user_reconnected - T_primary_failed
  
  - Total failover time: T+0 to users fully on secondary DC
    Target: < 5 minutes
    Measured: T_all_users_on_secondary - T_primary_failed
  
  - Business impact window: Time users see errors/slowness
    Target: < 1 minute
    Measured: Duration of increased error rates

TRAFFIC DISTRIBUTION METRICS:
  - Percentage traffic to US-EAST (before failure): 70%
  - Percentage traffic to US-EAST (after failure): 0%
  - Percentage traffic to US-WEST (before failure): 30%
  - Percentage traffic to US-WEST (after failure): 100%
  
  - Time to reach 100% secondary: Target < 5 minutes
  - Smooth transition: No abrupt spikes (gradual if possible)

DATA CONSISTENCY METRICS:
  - Replication lag (US-WEST as new primary): Should re-establish < 5 sec
  - Transaction loss: 0 (critical)
  - User data loss: 0
  - Session loss: Target < 1% (some disconnect expected)
  
  - Binary log consistency: Before/after should match

CONNECTION METRICS:
  - Active connections during failover:
    - Dropped connections: Some expected (brief)
    - Reconnected connections: > 99% of dropped should reconnect
    - New connections refused: Should be 0 (don't reject, queue)
  
  - Connection to US-EAST: Should drop to 0
  - Connection to US-WEST: Should increase by ~70% of previous US-EAST traffic

ERROR METRICS:
  - 5xx errors during failover: Expected to spike briefly
    Target: < 1% error rate spike (temporary)
  - Timeout errors: Some expected during transition
    Target: < 2% of requests during failover window
  - 503 Service Unavailable: Should be minimal
    Target: < 0.1% of requests
  
  - After recovery: Error rate should return to baseline

USER EXPERIENCE METRICS:
  - Page load times during failover: May increase
    Target: Still < 10 seconds (acceptable degradation)
  - User-visible errors: Some may see one error
    Target: < 5% of users see errors
  - Service availability: Should stay > 95% during failover
    Target: 95%+ (1 request/20 may fail during 5-min failover)

DATABASE REPLICATION METRICS:
  - Replication from US-EAST to US-WEST: Maintained during failure
  - Replication from US-WEST (new master): Established < 2 min
  - Slave lag: Returns to < 2 seconds
  - Replication errors: 0 (critical)

PERFORMANCE METRICS (US-WEST handling 100% load):
  - Response time: May increase slightly (more load)
    Baseline (30% traffic): 150ms avg
    Peak (100% traffic): Target < 300ms avg (2× acceptable)
  - Database QPS: Should handle 100% peak
    Capacity planning: US-WEST sized for 100% peak alone
  - CPU/Memory: Monitor headroom
    Target: < 85% utilization
```

**Tools & Commands:**

```bash
# 1. GLOBAL LOAD BALANCER MANAGEMENT

# Check current load balancer status
curl -s http://lb-admin:8080/api/health | jq '.datacenters'
# Output: "us-east": healthy, "us-west": healthy, "emea": healthy

# Monitor load balancer metrics
watch -n 5 'curl -s http://lb-admin:8080/api/metrics | jq "{
  us_east_requests: .us_east.requests_per_sec,
  us_west_requests: .us_west.requests_per_sec,
  failovers: .failovers_total
}"'

# 2. FAIL OVER US-EAST DC

# Option A: Using Terraform/IaC (graceful shutdown)
terraform destroy -target=aws_instance.us-east-lb -auto-approve

# Option B: Using Docker Compose
cd /data/us-east-dc
docker-compose down

# Option C: Network isolation (simulates network partition - most realistic)
# From monitoring system, block US-EAST
sudo iptables -A OUTPUT -d <us-east-lb-ip> -j DROP
sudo iptables -A INPUT -s <us-east-lb-ip> -j DROP

# Option D: Chaos engineering (Gremlin)
gremlin unleash failure \
  --target instance/<us-east-dc-id> \
  --impact complete-outage \
  --duration 300s

# 3. VERIFY FAILOVER IN PROGRESS

# Monitor health check status
watch -n 2 'curl -f http://us-east-lb.example.com/health 2>&1 | head -5'
# Should eventually show: Connection refused or timeout

# Monitor DNS failover (if using Route 53, Cloudflare, etc.)
watch -n 2 'dig api.example.com +short'
# Should change from us-east IP to us-west IP

# Monitor application logs for failover events
tail -f /var/log/application/*.log | grep -i "failover\|migration\|redirect"

# Monitor user connection changes
# Terminal 1: Watch traffic to primary DC
watch -n 1 'netstat -an | grep <us-east-ip> | grep ESTABLISHED | wc -l'
# Should drop to 0

# Terminal 2: Watch traffic to secondary DC
watch -n 1 'netstat -an | grep <us-west-ip> | grep ESTABLISHED | wc -l'
# Should increase from ~450 to ~1500

# 4. VERIFY DATABASE FAILOVER

# Check which DC is now primary
mysql -u admin -p -h <us-west-db> -e "SHOW MASTER STATUS\G"
# Should show binlog file and position (signs of being master)

mysql -u admin -p -h <us-east-db> -e "SHOW SLAVE STATUS\G"
# Should show us-west as MASTER_HOST (once us-east restarts)

# Monitor replication chain
mysql -u admin -p -e "
  SELECT
    Server_id,
    Host,
    Port,
    Master_id
  FROM replication_heartbeat.servers;
"

# 5. VALIDATE USER SESSIONS

# Check session migration (Redis example)
redis-cli --rdb /tmp/session_dump.rdb  # Extract session dump
redis-cli --pipe < /tmp/session_dump.rdb  # Verify on secondary DC

# Or check session count
redis-cli -h <us-west-redis> INFO stats | grep total_connections_received

# 6. MONITOR RESPONSE TIMES DURING FAILOVER

# Continuous latency test
for i in {1..30}; do
  echo "$(date): $(curl -w '%{time_total}\n' -o /dev/null -s http://api.example.com/health)"
  sleep 1
done > failover_latency.log

# Monitor with jmeter (if running load)
jmeter -n -t LoadTest_GeoFailover.jmx -l results_geo.jtl -e -o report_geo/

# 7. REAL-TIME DASHBOARD

# If using Prometheus + Grafana
curl -s 'http://prometheus:9090/api/v1/query?query=up{job="us-east"}' | jq '.data.result'
# Value should change from 1 to 0

# If using CloudWatch (AWS)
aws cloudwatch get-metric-statistics \
  --namespace AWS/ApplicationELB \
  --metric-name TargetResponseTime \
  --dimensions Name=TargetGroup,Value=us-east-tg \
  --start-time $(date -u -d '-10 minutes' +%Y-%m-%dT%H:%M:%S) \
  --end-time $(date -u +%Y-%m-%dT%H:%M:%S) \
  --period 60 \
  --statistics Average

# 8. VERIFY FAILOVER CHAIN

# 1. Check US-EAST is unreachable
timeout 2 curl -f http://us-east-lb.example.com/health || echo "UNREACHABLE (expected)"

# 2. Check US-WEST is responding
curl -f http://us-west-lb.example.com/health && echo "US-WEST PRIMARY (expected)"

# 3. Check traffic distribution
curl -s http://lb-admin:8080/api/metrics | jq '.traffic_distribution'
# Should show: us-east: 0%, us-west: 100%, emea: 0%

# 4. Check database primary
mysql -u admin -p -h <us-west-db> -e "SHOW MASTER STATUS\G" | grep -E "File|Position"

# 5. Check no data loss
mysql -u admin -p -h <us-west-db> -e "SELECT COUNT(*) as transaction_count FROM audit_log;"

# 9. RESTORE US-EAST (after verification)

# Remove network blocks
sudo iptables -D OUTPUT -d <us-east-lb-ip> -j DROP
sudo iptables -D INPUT -s <us-east-lb-ip> -j DROP

# Or restart services
cd /data/us-east-dc
docker-compose up

# Wait for health check to pass
until curl -f http://us-east-lb.example.com/health; do
  echo "Waiting for US-EAST to become healthy..."
  sleep 5
done

# Set up replication
mysql -u admin -p -h <us-east-db> -e "
  CHANGE MASTER TO
    MASTER_HOST='<us-west-db>',
    MASTER_PORT=3306,
    MASTER_USER='repl',
    MASTER_PASSWORD='password',
    MASTER_AUTO_POSITION=1;
  START SLAVE;
  SHOW SLAVE STATUS\G
"

# Gradually shift traffic back (if manual)
# curl -X POST http://lb-admin:8080/api/weights \
#   -d '{"us-east": 0.5, "us-west": 0.5}'

# 10. VERIFY REPLICATION CATCH-UP

# Monitor replication lag
watch -n 2 'mysql -u admin -p -h <us-east-db> \
  -e "SHOW SLAVE STATUS\G" | grep "Seconds_Behind_Master"'
# Should reach 0 within 5-10 minutes
```

**Expected Results - PASS Criteria:**

```
✅ Failover Speed:
   - Detection time: < 30 seconds
   - Traffic shift to secondary: < 2 minutes
   - All users on secondary: < 5 minutes total
   - Automatic (no manual intervention needed)

✅ Data Integrity:
   - Zero data loss
   - Zero transaction loss
   - Database consistency verified
   - Replication chain intact
   
✅ Service Continuity:
   - Availability: > 95% during failover
   - User sessions: > 99% persist (< 1% lost is acceptable)
   - New requests accepted (not dropped)
   - Secondary DC handles full load
   
✅ Recovery:
   - Primary DC recovers as slave
   - Replication catches up < 10 minutes
   - Traffic gradually shifts back (optional gradual)
   - System returns to normal state
   
✅ No Cascading Failures:
   - Only expected impact (failover)
   - No other services degraded
   - No resource exhaustion
   - Clean failover chain
```

**Expected Results - FAIL Criteria:**

```
❌ Failover Issues:
   - Detection time > 2 minutes (too slow)
   - Traffic not fully shifted after 5 minutes
   - Users still connecting to failed DC
   - Manual intervention required (should be automatic)
   
❌ Data Problems:
   - Any transaction loss detected
   - Replication doesn't catch up
   - Users see data inconsistency
   - Database corruption in secondary
   
❌ Service Degradation:
   - Service availability < 95% during failover
   - User sessions lost en masse (> 10%)
   - New requests rejected/dropped
   - Secondary DC can't handle full load
   
❌ Cascading Failures:
   - Failover triggers other component failures
   - Memory leaks during transition
   - Connection pool exhaustion
   - Application crashes
```

**Recovery Verification:**

```
POST-FAILOVER VERIFICATION (10 minutes):
  1. Verify traffic fully on US-WEST:
     Command: curl -s http://lb-admin:8080/api/metrics | jq '.traffic_distribution'
              Expected: us-west: 100%, us-east: 0%
  
  2. Verify US-WEST database is primary:
     Command: mysql -u admin -p -h <us-west-db> -e "SHOW MASTER STATUS\G"
              Expected: See binlog file and position (signs of being master)
  
  3. Check data consistency:
     Command: SELECT COUNT(*) FROM transactions;
              Run on both us-east (before restart) and us-west
              Expected: Same count (no loss)
  
  4. Verify no errors in logs:
     Command: grep -c "ERROR\|FAIL" /var/log/application/*.log
              Check if error count spiked (expected) but then normalized
  
  5. Restore US-EAST:
     Command: docker-compose up (or start services)
              Wait for health check to pass
  
  6. Set up replication:
     Command: CHANGE MASTER TO ...; START SLAVE;
              Monitor SHOW SLAVE STATUS until synced
  
  7. Gradually shift traffic back:
     Command: Gradually increase weight for US-EAST
              Monitor for smooth transition (no errors)
  
  8. Final validation:
     Command: Run Normal Business Day scenario
              Verify system works normally with both DCs
```

**Rollback Procedures:**

```
IF GEOGRAPHIC FAILOVER TEST FAILS:

  1. RESTORE US-EAST IMMEDIATELY:
     - Remove network blocks: sudo iptables -D ... (if used)
     - Or restart services: docker-compose up
     - Verify health check passes
  
  2. REDIRECT TRAFFIC BACK:
     - Set load balancer weights: us-east 100%, us-west 0%
     - Command: curl -X POST http://lb-admin:8080/api/weights \
       -d '{"us-east": 1.0, "us-west": 0.0}'
     - Verify traffic returns
  
  3. ASSESS FAILURE (5-10 minutes):
     - Did failover not detect?
       → Increase health check frequency or sensitivity
     - Did traffic not shift?
       → Check load balancer configuration, DNS TTL
     - Did data get corrupted?
       → Check database replication setup (async vs sync?)
     - Did secondary DC can't handle load?
       → US-WEST undersized for full traffic
  
  4. ROOT CAUSE ANALYSIS (1-2 hours):
     - Failure mode 1: Detection timeout
       → Solution: Increase health check frequency (every 10s instead of 30s)
       → Or reduce timeout threshold
     - Failure mode 2: DNS not updating fast enough
       → Solution: Use connection redirect (not DNS failover)
       → Or reduce DNS TTL
     - Failure mode 3: Secondary DC undersized
       → Solution: Upgrade US-WEST capacity to handle 100% peak
       → Or change to active-active (share load normally)
     - Failure mode 4: Replication setup broken
       → Solution: Review and fix CHANGE MASTER configuration
       → Test replication manually before full failover test
  
  5. FIX AND RE-TEST:
     - Fix identified issues
     - Don't retest immediately (wait 24 hours for stability)
     - Start with simplified scenario (just database failover)
     - Then test full DC failover
     - Don't proceed to production without passing test
  
  6. ESCALATE IF NEEDED:
     - If repeated failures: Architecture review needed
     - If can't fix within 1 week: May need external consultant
     - If production impact: Implement temporary band-aid, fix long-term
```

---

## Load Testing Execution Checklist

```
Before Each Scenario:
  ☐ Verify baseline system health (no existing issues)
  ☐ Clear all caches (Redis, CDN, app caches)
  ☐ Verify database replication synced (0 seconds lag)
  ☐ Confirm all servers in rotation (none marked down)
  ☐ Set up monitoring dashboards and start recording
  ☐ Brief the team on what to expect
  ☐ Establish escalation path if something goes wrong

During Test:
  ☐ Monitor key metrics in real-time
  ☐ Take note of any anomalies (unexpected spikes, errors)
  ☐ Don't auto-correct issues (let test proceed to find real behavior)
  ☐ Continue monitoring for 2-3 minutes after load ends
  ☐ Collect logs and metrics for analysis

After Test:
  ☐ Gather monitoring data and generate report
  ☐ Analyze: What happened? As expected?
  ☐ Check for resource leaks (memory, connections, files)
  ☐ Verify data consistency and integrity
  ☐ Document findings and pass/fail status
  ☐ If failed: Identify fix and schedule retest
  ☐ If passed: Move to next scenario or increase load
  ☐ Archive test results for future reference
```

---

## Detailed Scenario Walkthroughs

### Scenario A: Peak Usage Walkthrough — Black Friday Event (Medium Tier)

**Context:** Friday after Thanksgiving, 1 PM ET. E-commerce platform at peak traffic. 1.5× normal concurrent users shopping simultaneously.

**Expected Load Profile (Medium Tier Project):**
```
Normal Peak:    1,500 concurrent users
Black Friday:   2,250 concurrent users (1.5× peak)
Peak Rate:      75 sessions/sec (normal 50 → elevated)
API Rate:       1,500 calls/sec (normal 1,000 → elevated)
Throughput:     337 Mbps (normal 225 → elevated)
```

#### T+12:50 PM — Pre-Peak Baseline (10 minutes before peak)

**System State:**
```
Concurrent Users:        1,200 (building up)
Sessions/second:         40
API calls/second:        750
Database Connections:    320/500 (64% utilization)
Database QPS:           4,000/5,000
API Response Time (p95): 180 ms
Cache Hit Rate:         82%
CPU Utilization:        45%
Memory Usage:           62% of 64 GB
Network Throughput:     180 Mbps
```

**Monitoring Checklist:**
- ✅ All caches warmed (Redis, CDN, application)
- ✅ Read replicas synced (replication lag = 0)
- ✅ Load balancers healthy (all 4 servers in rotation)
- ✅ Auto-scaling ready (Kubernetes scale set to 20 replicas)
- ✅ Alert thresholds set to WARNING (not critical yet)

---

#### T+1:00 PM — Peak Arrival (Expected to last 90 minutes)

**Minute 0-5: Ramp-Up Phase**

```
Timeline Events:

T+1:00:00 - Load increases 10%
  Users ramping:          1,300 → 1,350
  Sessions/sec:          42 → 46
  API calls/sec:         850 → 950
  Database Connections:  340 → 380
  Database QPS:          4,100 → 4,500
  API Response Time:     185 → 220 ms (expected, within tolerance)
  
  Decision Point: Monitor for cascading load increases
  Action: If ramp > 20%/min, enable pre-scaling

T+1:02:00 - Load increases 25% (customers + flash sales)
  Users ramping:          1,350 → 1,600
  Sessions/sec:          46 → 58
  API calls/sec:         950 → 1,350
  Database Connections:  380 → 450
  Database QPS:          4,500 → 5,200 ⚠️ EXCEEDING TARGET (5,000)
  
  BOTTLENECK DETECTED: Database QPS > 5,000 target
  
  Mitigation Actions (Execute Immediately):
  1. Enable read-only query caching (increase TTL from 5 → 15 min)
  2. Route read queries to replicas (enable read-write split)
  3. Clear application-level caches (force refresh for heavy hitters)
  4. Disable non-critical background jobs (cron tasks)
  
  API Response Time:     220 → 280 ms (degradation expected)
  Cache Hit Rate:        82% → 76% (new traffic bypasses cache)

T+1:03:30 - Load plateaus at 1.4× peak
  Users:                1,650 (target 1,500 + 150 holdover)
  Sessions/sec:         60
  API calls/sec:        1,400 ⚠️ EXCEEDING TARGET (1,000)
  Database Connections: 460/500 (92% utilization) 🔴 CRITICAL
  Database QPS:         5,100 (still over target)
  
  SECOND BOTTLENECK: Database connections near exhaustion
  
  Mitigation Actions (Execute Immediately):
  2. Add database read replica connection pool (10 additional connections)
  3. Increase application connection pool timeout from 5s → 10s
  4. Queue expensive operations (reports, batch processes)
  5. Reduce session timeout from 30 min → 15 min (reclaim connections)
  
  API Response Time:    280 → 350 ms
  Error Rate:          0.1% → 0.3% (some requests timeout)
  
  Decision Point: Can system stabilize, or escalate to emergency mode?
  - If stabilizes within 2 min: Continue monitoring
  - If continues degrading: Trigger emergency scaling

T+1:04:45 - Peak reached (fully loaded)
  Users:               1,750 (attempt to reach 1.5× = 2,250 fails here)
  Sessions/sec:        62
  API calls/sec:       1,420 (rate-limited, some queued)
  Database Connections: 485/500 (97% utilization) 🔴 CRITICAL
  Database QPS:        5,050 (sustained over target)
  
  SYSTEM OPERATING AT CAPACITY - Graceful Degradation Mode Activated:
  
  - Request Queue Depth: 85 pending requests (max 500)
  - Average Wait in Queue: 2.3 seconds
  - API Response Time (p95): 420 ms (users experiencing slowdown but not error)
  - Error Rate: 0.5% (timeout errors from queue overflow)
  - User Impact: Most users see 2-3x slower responses, but shopping continues
  - Cache Hit Rate: 71% (further degraded, more database hits)
  
  Real-Time Metrics Display (What Ops Team Sees):
  ```
  🔴 Database Connections: 485/500 (97%) ⚠️
  🟡 Database QPS: 5,050/5,000 (101%) ⚠️
  🟡 API Queue Depth: 85/500 (17%)
  🟢 CPU: 68% (headroom available)
  🟢 Memory: 74% (headroom available)
  🟢 Network: 285 Mbps / 400 Mbps (71%)
  
  Next 5 Minutes of Actions:
  [ ] Monitor if queue drains (indicates traffic normalizing)
  [ ] Check if any servers are unhealthy (auto-restart if needed)
  [ ] Verify replication lag (should stay < 1 second despite load)
  [ ] Scan error logs for new patterns (not just timeouts)
  [ ] Prepare emergency scaling if doesn't improve in 3 min
  ```
  
  Customer Experience at This Point:
  - Browse products: ✅ Working (mostly cached)
  - Search: 🟡 Slow (5-7 seconds, database-heavy)
  - Add to cart: ✅ Working (session stored in Redis)
  - Checkout: 🟡 Very slow (20-30 seconds, multiple database writes)
  - Payment processing: ✅ Working (async, doesn't block UI)
```

**Minute 5-30: Sustained Peak**

```
T+1:05:00 to T+1:30:00 - System finds equilibrium

User behavior stabilizes at 1,500 concurrent (couldn't exceed 2,250 target):
  - 60% browsing (read-heavy, cached)
  - 25% searching (database queries, slow)
  - 12% in checkout (write-heavy, slow)
  - 3% abandoned sessions

Metrics stabilize:
  Users:               1,500 (stable)
  Sessions/sec:        50
  API calls/sec:       1,000 (queued + rate-limited)
  Database Connections: 475/500 (95% steady state)
  Database QPS:        4,950 (back to target after queue absorption)
  API Response Time (p95): 350 ms (acceptable for degraded mode)
  Error Rate:         0.4% (steady, no escalation)
  Request Queue Depth: 40-60 (steady, manageable)
  
  Mitigation actions working:
  ✅ Read-only caching: 72% hit rate (fewer database queries)
  ✅ Read replicas: Carrying 50% of select queries
  ✅ Background job queue: 180 jobs queued, processing slowly
  ✅ Connection pool: Reusing connections efficiently

Real User Impact at Minute 15 (Sustained):
  - Checkout completion time: 28 seconds (vs normal 8 seconds, 3.5× slower)
  - Abandoned cart rate: 12% (vs normal 5%)
  - Customer support tickets: +40% (users confused by delays)
  - Revenue: Tracking at 95% of expected (some customers gave up)
  
  Positive Signals:
  - Zero data corruption
  - Zero unplanned failovers
  - Replication lag maintained < 500ms
  - No application crashes
  - System responds to load appropriately
```

**Minute 30-45: Sustained Peak Continues**

```
T+1:30:00 - Minute 30 of peak (halfway through expected 90-min peak)

Metrics remain stable:
  Users:               1,490 (slight natural variation)
  API Response Time (p95): 340 ms
  Error Rate:         0.35% (slight improvement as users abandon slowness)
  Database QPS:        4,920 (normal)
  CPU:                67% (stable)
  Memory:             73% (stable, no leak detected)
  Replication Lag:    240ms (normal)
  
  Request Queue Processing:
  - Rate of queue drain: 2.5 seconds average wait
  - Customers completing checkout despite delay
  - Some retry behavior (users click twice, adds to queue)
  
  Auto-scaling decisions:
  - Kubernetes: 20/20 replicas active (already at max)
  - Database: No horizontal scaling available yet (single primary)
  - Caching: Redis at 68% capacity
  - Load balancers: 95% of capacity
  
  Decision Point: Can we sustain until peak ends?
  ✅ YES - metrics stable, no escalation, customers being served
```

**Minute 45-90: Peak Decline Phase**

```
T+1:45:00 - Peak starting to decline (customers East Coast finish shopping)

Traffic naturally drops 10%:
  Users:               1,350
  API calls/sec:       920
  Database QPS:        4,500
  API Response Time (p95): 220 ms
  Error Rate:         0.2%
  Request Queue:      5-10 requests (normalized)
  Database Connections: 410/500 (82%)
  
  Mitigation Actions - Begin Reverting:
  1. Resume background jobs (non-urgent tasks)
  2. Reduce cache TTL back to normal (5 min from 15 min)
  3. Disable read-only query caching (cost savings)
  4. Monitor for smooth transition

T+2:00:00 (1 hour into peak) - Further decline

  Users:               1,100
  API calls/sec:       680
  Database QPS:        3,800
  API Response Time (p95): 150 ms
  Error Rate:         0.05%
  
  System back to green status:
  🟢 All metrics within normal targets
  🟢 Queue empty
  🟢 Connections healthy
  🟢 No errors
  
  Mitigation Actions - Complete Reversal:
  ✅ All caches reverted to normal
  ✅ Background jobs fully resumed
  ✅ Read-only caching disabled
  ✅ Read replicas returned to failover duty

T+2:30:00 - Peak concluded (90 minutes total)

Normal business hours resume:
  Users:               150-800 (depending on time of day)
  API calls/sec:       500-700
  Database QPS:        2,500-3,500
  API Response Time (p95): 110-150 ms
  Error Rate:         0.05%
  
  Post-Peak Analysis Begins:
  - Success metrics collected
  - Customer feedback reviewed (checkout delays)
  - Performance data exported for analysis
  - Database replication verified (zero inconsistencies)
  - Cache consistency verified
```

**Post-Peak: Outcomes**

```
Peak Event Summary:
├─ Total Peak Duration: 90 minutes
├─ Max Concurrent Users: 1,750 (vs target 2,250)
├─ Revenue Processed: $2.3M (tracking to successful sale)
├─ Transactions Completed: 85,000
├─ Transaction Success Rate: 98.7%
├─ Avg Checkout Time (peak): 28 sec (vs normal 8 sec)
├─ Abandoned Carts: 12% (vs normal 5%)
├─ System Errors: 0 (critical, all were timeouts)
├─ Data Loss: 0
├─ Unplanned Failovers: 0
└─ Customer Impact: Tolerable (slow but functional)

Bottleneck Analysis:
1. PRIMARY BOTTLENECK: Database connection pool hit 97% capacity
   - Root cause: Peak concurrent users exceeded read replica capacity
   - Mitigation used: Increased TTL + connection timeout
   - Improvement needed: Add additional read replica before next event
   
2. SECONDARY BOTTLENECK: Database QPS exceeded 5,000 target
   - Root cause: Write-heavy checkout operations + inventory checks
   - Mitigation used: Request queuing + cache strategy
   - Improvement needed: Optimize checkout queries, add indexes
   
3. TERTIARY BOTTLENECK: API rate limiting kicked in
   - Root cause: Queue depth exceeded limits
   - Mitigation used: Graceful degradation strategy
   - Improvement needed: Increase rate limit burst window

Lessons Learned & Action Items:
□ Add 1 more database read replica (current: 1 → new: 2)
□ Optimize checkout query performance (200ms avg → 50ms target)
□ Increase connection pool from 500 → 750 for future peaks
□ Implement predictive auto-scaling (pre-scale before peak)
□ Add caching layer for inventory checks (currently uncached)
□ Improve customer communication (show queue depth to users)
```

---

### Scenario B: Database Failover — Primary Failure During Business Hours

**Context:** Wednesday, 2 PM ET. Primary database suffers hardware failure. Need to failover to replica with zero data loss.

#### T+0:00 — Failure Occurs

```
BEFORE FAILURE (Healthy State):
  Primary DB:        192.168.1.100 (US-EAST-1)
  Replica DB:        192.168.1.101 (US-EAST-2, same region)
  Replication Lag:   0 seconds
  Active Sessions:   1,200 concurrent users
  API Rate:          1,000 calls/second
  Database QPS:      4,500
  Business Status:   Normal Wednesday afternoon

FAILURE EVENT - T+0:00:
  Hardware Event: Primary database storage controller fails
  
  Initial Symptoms (Ops Team Detection):
  - Application monitoring: "Database connection timeout"
  - Error spike: 5xx errors increase from 0.1% → 15%
  - Database monitoring: Connection attempts failing
  - User experience: "Website is slow" / "Error 500"

Automatic Health Check Response (Application Layer):
  - Each app server polls primary every 5 seconds
  - T+0:05 - First poll fails (connection refused)
  - T+0:10 - Second poll fails
  - T+0:15 - Third poll fails → Trigger failover logic
  
  Failover Detection Logic:
  if (consecutive_failures >= 3 AND failure_duration > 10 seconds) {
    return TRIGGER_FAILOVER()
  }
```

#### T+0:15 to T+2:00 — Failover Sequence

```
T+0:15 - FAILOVER INITIATED (by application health check)

Stage 1: Failure Confirmation (0:15 - 0:20, 5 seconds)
  Actions:
  - Verify primary is unreachable: ✅ CONFIRMED
  - Check replica replication status: ✅ SYNCED
  - Verify replica has all data: ✅ Binary log position matches primary
  - Ready to promote: ✅ YES
  
  Replica Status Before Promotion:
  ```
  Slave_IO_Running: Yes
  Slave_SQL_Running: Yes
  Seconds_Behind_Master: 0
  Exec_Master_Log_Pos: 125,432,105
  Read_Master_Log_Pos: 125,432,105
  Slave_Heartbeat_Period: 1 second
  ```
  
  Data Integrity Check:
  - All transactions replicated successfully
  - No replication lag detected
  - Binary logs consistent
  - Ready for ZERO-DATA-LOSS promotion ✅

T+0:20 - REPLICA PROMOTION (0:20 - 0:40, 20 seconds)

Stage 2: Promote Replica to Primary
  
  Promotion Commands Execute:
  ```
  mysql -h 192.168.1.101 -e "
    -- Stop replication
    STOP SLAVE;
    
    -- Verify no pending transactions
    SET SESSION TRANSACTION ISOLATION LEVEL SERIALIZABLE;
    BEGIN;
      SELECT COUNT(*) FROM information_schema.PROCESSLIST 
      WHERE command NOT IN ('Sleep', 'Binlog Dump');
    COMMIT;
    
    -- Clear slave status (now independent)
    RESET SLAVE ALL;
    
    -- Verify new primary status
    SHOW MASTER STATUS\G
  "
  ```
  
  Promotion Timeline:
  T+0:20 - Command sent to replica
  T+0:22 - STOP SLAVE completes (flush logs)
  T+0:24 - Replication verification passes
  T+0:26 - RESET SLAVE completes
  T+0:30 - New MASTER STATUS confirmed
  
  New Primary Status:
  ```
  File: mysql-bin.000042
  Position: 125,432,105  ← Same position as old primary!
  Binlog_Do_DB: 
  Binlog_Ignore_DB:
  Executed_Gtid_Set: (all GTIDs replicated)
  ```
  
  ZERO DATA LOSS CONFIRMED ✅

T+0:40 - DNS UPDATE / CONNECTION RESET (0:40 - 1:00, 20 seconds)

Stage 3: Route Traffic to New Primary
  
  Option A: DNS Update (10-15 seconds)
  ```
  BEFORE: db.internal.company.com → 192.168.1.100 (failed)
  AFTER:  db.internal.company.com → 192.168.1.101 (new primary)
  ```
  
  Option B: Application Connection Pool Reset (5 seconds)
  ```
  connection_pool.close_all()           # Closed: 320 connections
  connection_pool.reset()
  connection_pool.connect_to_new_primary(192.168.1.101)
  connection_pool.acquire() until min_pool_size = 10 ✅
  ```
  
  Timing of Connection Pool Recovery:
  T+0:40 - Failover decision made, DNS updated
  T+0:45 - 50% of app servers switched to new primary
  T+0:50 - 90% of app servers switched
  T+1:00 - 100% of app servers switched ✅

T+1:00 - APPLICATION RECOVERY (1:00 - 1:30, 30 seconds)

Stage 4: Applications Resume Operations
  
  Error Recovery Timeline:
  T+0:40 - 5xx errors spike to 50% (while DNS propagates)
  T+0:50 - 5xx errors drop to 15% (mixed connections, some to new primary)
  T+1:00 - 5xx errors drop to 2% (most apps connected to new primary)
  T+1:15 - 5xx errors drop to 0.3% (lagging clients reconnect)
  T+1:30 - 5xx errors < 0.05% (normal baseline)
  
  User Sessions Impact:
  - Active sessions at T+0:00: 1,200
  - Sessions disconnected at T+0:40: 950 (79%)
  - Sessions automatically reconnected: 920 (97% of disconnected)
  - Sessions forced to re-authenticate: 30 (3%, expired during outage)
  - New sessions created: 150 (users refreshed browser)
  
  Customer Experience During Failover (1:00 total):
  "Website went down for about 1 minute"
  → T+0:00 to T+0:40: Slow/Error responses (40 seconds)
  → T+0:40 to T+1:00: Some requests succeed on retry (20 seconds)
  → T+1:00 onwards: Back to normal

T+1:30 - VERIFICATION PHASE (1:30 - 2:00, 30 seconds)

Stage 5: Confirm New Primary Health
  
  Data Integrity Verification:
  ```
  New Primary:
  ├─ Transaction count last 2 hours: 8,450,000 ✅
  ├─ No corrupted tables: ✅
  ├─ All indexes healthy: ✅
  ├─ Primary key constraints: ✅
  └─ Foreign key constraints: ✅
  
  Comparison with Backups:
  ├─ Backup from 2 hours ago: 8,420,000 transactions
  ├─ Transactions since backup: 30,000
  ├─ Current transactions: 8,450,000
  ├─ Difference: 0 (matches expected) ✅
  ```
  
  Replication Chain Re-establishment:
  
  Scenario: Set old primary as new replica
  
  ```
  OLD PRIMARY (192.168.1.100 - now recovering from hardware failure)
  ├─ Hardware replaced: 10 minutes
  ├─ MySQL started: 2 minutes
  ├─ Ready to replicate: ✅ T+2:00
  
  Commands to restore replication:
  mysql -h 192.168.1.100 -e "
    CHANGE MASTER TO
    MASTER_HOST='192.168.1.101',
    MASTER_PORT=3306,
    MASTER_USER='replication',
    MASTER_PASSWORD='xxxxx';
    
    START SLAVE;
    SHOW SLAVE STATUS\G
  "
  
  Result:
  Slave_IO_Running: Yes
  Slave_SQL_Running: Yes
  Seconds_Behind_Master: 45 (catching up from 2:00 PM)
  → Replication lag will clear within minutes
  ```

T+2:00 - FAILOVER COMPLETE

Summary of Failover Sequence:
```
T+0:00  - Primary hardware failure
T+0:15  - Failover detected by health checks
T+0:20  - Replica promotion begins
T+0:40  - Replica promoted, DNS updated
T+1:00  - Applications fully reconnected
T+1:30  - Data integrity verified
T+2:00  - Failover complete, replication chain restored

Total Failover Duration: 2 minutes
User Impact Duration: 1 minute 40 seconds (slow/errors)
Data Loss: 0 bytes
Transactions Lost: 0
Session Loss: 30 out of 1,200 (2.5%, auto-recovered)
Availability: 97% during failover hour (SLA target: 99.9%, acceptable)
```
```

#### Failover Outcome Analysis

```
PASS CRITERIA RESULTS:
✅ Detection time: 15 seconds (target: < 10 sec, acceptable)
✅ Failover time: 40 seconds (target: < 30 sec, slightly over but acceptable)
✅ Total user impact: 1 min 40 sec (target: < 5 min, excellent)
✅ Data loss: 0 (target: 0, PASSED)
✅ Application reconnection: Automated (target: auto, PASSED)
✅ Replication re-established: Yes, within 2 minutes (PASSED)

ISSUES IDENTIFIED:
⚠️ Failover took 40 seconds (target 30). Root cause: DNS propagation slow
  → Action: Reduce DNS TTL from 300 to 60 seconds
  → Action: Add fast-failover at application level (bypass DNS)

⚠️ 30 sessions forced to re-authenticate (< 3%, acceptable)
  → Session store (Redis) stayed healthy throughout
  → Users only affected if cookie expired during failover window

IMPROVEMENTS FOR NEXT TIME:
1. Add manual failover button (don't wait for health check)
2. Implement connection retry logic at app level
3. Add heartbeat monitoring (faster detection)
4. Test annual failover drill (maintain team knowledge)
```

---

### Scenario C: Regional Failover — US-East Data Center Down

**Context:** Major storm affecting US-EAST region. Primary data center loses power and network connectivity. Fail over to US-WEST backup region.

#### T+0:00 — Region Failure Detected

```
MULTI-REGION ARCHITECTURE (Before Failure):

US-EAST (Primary, 60% traffic):
  ├─ Data Center: 3 AZs (Availability Zones)
  ├─ Web Servers: 12 active servers
  ├─ Primary Database: 3-node cluster (us-east-1)
  ├─ Read Replicas: 2 (us-east-2, us-east-3)
  ├─ Load Balancer: Active across 3 AZs
  ├─ Users: 900 concurrent (60% of 1,500 peak)
  └─ Traffic: 180 Mbps

US-WEST (Backup, 30% traffic - normally):
  ├─ Data Center: 2 AZs (Availability Zones)
  ├─ Web Servers: 6 standby servers (can scale to 12)
  ├─ Database: 3-node cluster (us-west-1, bi-directional replication)
  ├─ Read Replicas: 1 (us-west-2)
  ├─ Load Balancer: Active, low traffic
  ├─ Users: 450 concurrent (30% of 1,500 peak)
  └─ Traffic: 90 Mbps

EUROPE (DR, 10% traffic - normally):
  ├─ Data Center: 1 region (standby only)
  ├─ Web Servers: 2 standby servers
  ├─ Database: Read-only replica (us-east, async replication)
  ├─ Users: 150 concurrent (10% of 1,500 peak)
  └─ Traffic: 30 Mbps

FAILURE EVENT - T+0:00:

Trigger Event: Storm causes total power loss in US-EAST region
├─ Power supply failure at primary data center
├─ UPS batteries deplete (30 minutes)
├─ Generator fails to start (maintenance issue)
├─ All servers in region shut down
└─ Network connectivity lost (ISP down)

Automatic Detection (Real-time Monitoring):
  T+0:02 - Health checks from US-WEST fail to reach US-EAST primary
  T+0:04 - Multiple component health checks start failing:
    ├─ Primary database: UNREACHABLE ❌
    ├─ Web servers (3 AZs): UNREACHABLE ❌
    ├─ Load balancer: UNREACHABLE ❌
    └─ Replication link: TIMEOUT ❌
  
  T+0:05 - Alert Triggered:
    "CRITICAL: US-EAST region unavailable - multiple components down"
    └─ Incident commander paged
    └─ Engineering team auto-assembled
    └─ Failover decision required within 60 seconds
```

#### T+0:05 to T+5:00 — Failover Sequence

```
T+0:05 - FAILOVER DECISION MADE

Automatic Checks:
  Is US-EAST primary reachable from any angle? NO ❌
  Is replication link healthy? NO ❌
  Can any US-EAST systems respond? NO ❌
  Should failover to US-WEST? YES ✅
  
  Failover Approval: AUTOMATIC (no human intervention required)

T+0:10 - STAGE 1: DETECT REPLICATION LAG

Before failover, verify data consistency:
  
  US-EAST Primary (attempted connection): UNREACHABLE
  US-WEST Replica status:
  ```
  Master: us-east (unreachable)
  Slave_IO_Running: No (master unavailable)
  Slave_SQL_Running: Yes
  Seconds_Behind_Master: 0.5 seconds (last known)
  Last_Applied_Event: Transaction ID 999,850,000
  Exec_Master_Log_Pos: 125,500,200
  ```
  
  Data Loss Assessment:
  - Last transaction replicated: T-0.5 seconds
  - Transaction count lost: ~ 500 transactions (0.5 sec at 1,000 QPS)
  - Acceptable RPO? YES (< 5 seconds for backup region)

T+0:15 - STAGE 2: PROMOTE US-WEST TO PRIMARY

Promotion Commands Execute on US-WEST Cluster:
  
  ```
  For each node in us-west cluster:
    STOP SLAVE;
    SET GLOBAL read_only = OFF;  # Was read-only replica
    RESET SLAVE ALL;
  ```
  
  US-WEST Primary Promotion Timeline:
  T+0:15 - Command sent to all 3 nodes
  T+0:17 - Replication stopped on all nodes
  T+0:19 - Slave status cleared
  T+0:20 - New cluster ready to accept writes
  
  Result: US-WEST is now PRIMARY region ✅

T+0:20 - STAGE 3: ACTIVATE AUTO-SCALING IN US-WEST

US-WEST needs to absorb ALL traffic (100%, previously only 30%)
  
  Current State:
  ```
  US-WEST Web Servers: 6 active
  Required for 1,500 users: 15-18 servers
  Auto-scaling action: Scale from 6 → 18 servers
  ```
  
  Kubernetes Scaling:
  ```
  kubectl scale deployment app-web --replicas=18 --namespace=production
  ```
  
  Scaling Timeline:
  T+0:20 - Command sent
  T+0:30 - 50% of new pods up (9 total)
  T+0:40 - 90% of new pods up (17 total)
  T+0:50 - 100% of new pods up (18 total) ✅
  
  Pod Startup Checklist per server:
  ├─ Instance spawned: 10 seconds
  ├─ Container image pulled: 15 seconds
  ├─ Application startup: 10 seconds
  ├─ Health checks pass: 5 seconds
  └─ Total per pod: ~40 seconds

T+0:35 - STAGE 4: UPDATE GLOBAL LOAD BALANCER

Reroute all traffic from US-EAST to US-WEST
  
  Global Load Balancer Configuration (Before):
  ```
  Route traffic based on user geography:
  ├─ Users in US-EAST zone (900): → us-east-lb
  ├─ Users in US-WEST zone (450): → us-west-lb
  ├─ Users in EU zone (150): → europe-lb
  ```
  
  Global Load Balancer Configuration (After - Failover):
  ```
  TEMPORARY Configuration:
  ├─ All US traffic (900 + 450 = 1,350): → us-west-lb
  ├─ EU traffic (150): → europe-lb (temporarily degraded, read-only)
  
  Impact on Latency:
  ├─ US-EAST users now hitting US-WEST: +50ms latency
  │  (normal 20ms US-EAST → 70ms via US-WEST)
  │  (acceptable for emergency)
  ├─ US-WEST users: No change (0ms latency)
  └─ EU users: Downgraded to read-only replica (high latency)
  
  Update Timeline:
  T+0:35 - Load balancer rules updated
  T+0:36 - DNS TTL reduction (60 seconds to minimize cache time)
  T+0:40 - 50% of old US-EAST users reconnected to US-WEST
  T+0:50 - 90% of users reconnected
  T+1:00 - 100% of users successfully rerouted ✅
  ```

T+1:00 - STAGE 5: US-WEST ABSORBS FULL LOAD

Impact of All Users Hitting US-WEST:
  
  Load Increase:
  ```
  BEFORE Failover:
  ├─ US-WEST Users: 450
  ├─ US-WEST API calls/sec: 300
  ├─ US-WEST Database QPS: 2,500
  ├─ US-WEST CPU: 35%
  
  AFTER Failover (all traffic shifted):
  ├─ US-WEST Users: 1,350 (3× increase)
  ├─ US-WEST API calls/sec: 900 (3× increase)
  ├─ US-WEST Database QPS: 7,500 (3× increase) ⚠️ EXCEEDS 5,000 target
  ├─ US-WEST CPU: 85% (high, but acceptable)
  ```
  
  Performance Degradation During Load Shift:
  ```
  T+0:50 - 50% of US-EAST users switched to US-WEST
    └─ API response time (p95): 180 → 250 ms
    └─ Database query time: 20 → 40 ms
    └─ Error rate: 0.1% → 0.4%
  
  T+1:00 - 100% of US-EAST users switched to US-WEST
    └─ API response time (p95): 250 → 420 ms ⚠️
    └─ Database query time: 40 → 60 ms
    └─ Error rate: 0.4% → 1.2% (rate limiting kicks in)
  
  Mitigations Automatically Applied:
  ├─ Request rate limiting: Activated (priority queuing)
  ├─ Cache TTL: Increased (reduce database hits)
  ├─ Read replicas: Fully utilized
  └─ Graceful degradation: Activate (slow but functional)
  ```

T+2:00 - STAGE 6: EUROPE REGION RECOVERY

Europe users (150 concurrent) are now read-only:
  
  Explanation:
  ```
  EU Database: Read-only replica of US-EAST (now down)
  EU Web Servers: Connected to EU database (read-only)
  EU Users: Can browse (read ops), cannot transact (write ops)
  
  Write Attempts → Automatic failover to US-WEST
  ├─ User adds item to cart (write): Redirected to US-WEST
  ├─ Latency: 150ms + 300ms (network) = 450ms
  ├─ Impact: Slow but functional
  ```
  
  EU-to-US-WEST Failover Chain:
  ```
  T+1:30 - EU web servers detect EU database read-only status
  T+1:35 - EU database monitors detect US-EAST unreachable
  T+1:40 - EU automatically failover write operations to US-WEST
  T+2:00 - EU read operations continue from EU replica (fast)
           EU write operations route to US-WEST (slow but working)
  ```

T+3:00 to T+5:00 - SYSTEM STABILIZATION

Multi-Region Status at T+3:00:
  ```
  Region Status         Load      CPU    Errors   User Impact
  ───────────────────────────────────────────────────────────
  US-EAST              DOWN      N/A     N/A     Failover complete
  US-WEST              800/900   75%     0.8%    Degraded (slow)
  EUROPE               Hybrid    40%     1.5%    Partial (read-only)
  ```
  
  Performance Steadies:
  T+2:00 - API response time (p95): 420 ms
  T+2:30 - API response time (p95): 350 ms (improved as queue drains)
  T+3:00 - API response time (p95): 280 ms (approaching acceptable)
  T+4:00 - API response time (p95): 250 ms (nearly normal)
  T+5:00 - API response time (p95): 200 ms (normal) ✅
  
  Customer Communications (Auto-sent):
  ```
  T+0:10 - "We're experiencing elevated latency. Our team is investigating."
  T+1:00 - "We've migrated your session to our backup region. Performance improving."
  T+3:00 - "Services restored. Performance returning to normal."
  T+5:00 - "Full service restored. Thank you for your patience."
  ```
```

#### T+5:00 to T+24:00 — Recovery and Data Validation

```
T+5:00 - FAILOVER COMPLETE, BEGIN VALIDATION

Data Integrity Verification:
  
  Transactions Processed During Failover (T+0 to T+5):
  ```
  Transactions at T+0:00 (US-EAST primary): 50,000,000
  Transactions at T+5:00 (US-WEST now primary): 50,120,000
  
  Lost in transition: 500 transactions (0.5 seconds lag)
  Recovered post-failover: 120,000 transactions (new writes after failover)
  ```
  
  Data Consistency Check:
  ├─ Primary key counts: Matching ✅
  ├─ Foreign key integrity: Verified ✅
  ├─ Replication consistency: Verified ✅
  ├─ Transaction count: 50,120,000 ✅
  └─ No data corruption detected ✅

T+6:00 - PLAN RECOVERY OF US-EAST

What Caused the Failure:
  ```
  Initial: Storm → Power loss at US-EAST data center
  
  Sequence:
  ├─ T+0:00 - Main power failed
  ├─ T+0:30 - UPS battery depleted (manual discharge, not auto-backup)
  ├─ T+1:00 - Generator auto-start failed (maintenance mode flag not reset)
  ├─ T+2:00 - Manual intervention: Generator started manually
  ├─ T+3:00 - Power restored to servers
  ├─ T+4:00 - Servers beginning to boot up
  ├─ T+5:00 - First servers online, MySQL starting
  └─ T+6:00+ - Servers come online, begin replication catchup
  ```
  
  US-EAST Recovery Timeline (Parallel with Failover):
  ```
  T+0:00 - Power loss
  T+2:00 - Manual generator start (Ops traveled to DC)
  T+3:00 - Power restored to equipment
  T+5:00 - Servers booting up
  T+6:00 - MySQL recovering from crash (InnoDB recovery)
  T+8:00 - MySQL online, database accessible
  T+10:00 - Begin catching up on replication (5 hours of transactions)
  
  Replication Catchup:
  ├─ Transactions to replicate: 120,000 (from T+5 to T+10)
  ├─ Replication lag: 5 hours
  ├─ Catchup rate: 24,000 transactions/hour (normal network speed)
  ├─ Time to catch up: 5 hours
  └─ Total recovery time: 10 hours (from power loss)
  ```

T+8:00 - US-EAST PRIMARY COMES BACK ONLINE

Initial Status:
  ```
  US-EAST Database: Online but behind (5 hours of lag)
  Current Replication Status:
  └─ Master: US-WEST (new primary)
  └─ Slave: US-EAST (catching up from 120,000 transactions)
  ```
  
  Decision: Keep US-WEST as primary until US-EAST catches up
  
  Rationale:
  ├─ US-EAST just recovered from power loss
  ├─ Hardware reliability unknown (might fail again)
  ├─ US-WEST proven stable during failover
  ├─ Users are on US-WEST (avoid switching back)

T+13:00 - US-EAST FULLY SYNCED

Replication Lag Timeline:
  ```
  T+8:00  - US-EAST comes online: 5 hours behind
  T+9:00  - Catching up: 4 hours behind
  T+10:00 - Catching up: 3 hours behind
  T+11:00 - Catching up: 2 hours behind
  T+12:00 - Catching up: 1 hour behind
  T+13:00 - Fully synced: 0 seconds behind ✅
  
  MySQL Replication Statistics:
  ```
  
  Transactions Applied: 120,000
  Time to Replicate: 5 hours
  Rate: 24,000 trans/hour
  Network Bandwidth: 10 Mbps continuous
  ```

T+14:00 - GRADUAL TRAFFIC SHIFT BACK TO US-EAST

Decision: Migrate users back to US-EAST for latency improvement
  
  Current State:
  ```
  Users in US-EAST: 900 currently on US-WEST (50ms extra latency)
  Opportunity: Shift back for better experience
  Risk: US-EAST just recovered, monitor carefully
  ```
  
  Gradual Failback Strategy (Canary Deployment):
  ```
  T+14:00 - Shift 10% of US-EAST users back (90 users)
            Monitor for 30 minutes
  T+14:30 - No issues detected, shift 50% (450 users)
            Monitor for 30 minutes
  T+15:00 - Continuing stable, shift 100% (900 users)
            Complete failback of US-EAST users
  
  Monitoring During Failback:
  ├─ Error rates: Watching for spikes ✓
  ├─ Latency: Confirm improvement ✓
  ├─ Database: Monitor for issues ✓
  └─ Replication: Verify still healthy ✓
  ```

T+15:00 - SYSTEM FULLY RECOVERED

Final State (Back to Normal):
  ```
  US-EAST (Primary):    900 users, 60% traffic ✅
  US-WEST (Secondary):  450 users, 30% traffic ✅
  EUROPE (Read-Only):   150 users, 10% traffic ✅
  
  Multi-Region Status:
  ├─ US-EAST → US-WEST: Replication lag = 0 ✅
  ├─ US-WEST → EUROPE: Replication lag = 50ms ✅
  ├─ All databases synced ✅
  ├─ All users on primary region ✅
  └─ System back to pre-failure state ✅
  ```

T+24:00 - POST-INCIDENT REVIEW

Incident Summary:
  ```
  Duration:         24 hours (power loss to full recovery)
  User Impact:      5 hours (T+0 to T+5) of degraded service
  Data Loss:        500 transactions (~50 USD revenue)
  Lessons Learned:
  
  Root Causes:
  1. Single-point-of-failure: Generator maintenance mode (human error)
  2. Regional dependency: Both power and ISP in same DC
  3. Recovery procedures: Not tested annually
  
  Improvements Implemented:
  ☐ Add secondary power provider (different ISP)
  ☐ Automate generator weekly test (not manual)
  ☐ Implement quarterly DR drill (annual is insufficient)
  ☐ Increase battery capacity (UPS runtime 30 min → 2 hours)
  ☐ Add manual failover button (don't wait for auto-detection)
  ☐ Improve user communication (better status page)
  
  Prevention for Next Time:
  → Redundant power feeds (dual ISP, different carrier)
  → Active-active across regions (not primary-backup)
  → Faster failback procedures (reduce manual steps)
  → Automated weekly disaster recovery test (keep team sharp)
  ```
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

### Blank Template (Copy-Paste Ready)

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

## Filled-Out Examples by Project Tier

### TIER 1: SMALL PROJECT (500-1000 Users) — Example

**PROJECT:** Customer Support Portal (SaaS)  
**DATE:** 2024-Q4  
**BUSINESS CONTEXT:** Internal customer support system, business hours usage (9am-5pm ET), no 24/7 requirement  

#### User Metrics

```
USER METRICS:
  Total registered users: 1,000
  Peak concurrent users: 150
  Daily active users: 400
  Sessions per day: 1,000
  
CALCULATION NOTES:
  • 400 daily active users ÷ 1,000 total users = 40% engagement (typical for internal tool)
  • 1,000 sessions/day ÷ 400 active users = 2.5 sessions per user
  • Peak concurrent occurs at 2 PM ET (lunch coverage + afternoon work)
  • 150 peak users represents 37.5% of daily actives (expected for 8-hour window)
```

#### Authentication Metrics

```
AUTHENTICATION:
  AD calls per day: 2,000 (2 calls × 1,000 sessions)
  MFA calls per day: 600 (1,000 × 0.6 challenge rate = 600)
  Peak auth rate: 8 calls/sec
  Peak MFA rate: 5 challenges/sec
  
CALCULATION NOTES:
  • Sessions per day: 1,000 × 2 AD lookups per session = 2,000 AD calls
  • MFA enabled for 80% of users (400 users)
  • MFA challenge on 60% of logins (less aggressive caching at this scale)
  • Peak: 1,000 sessions/day ÷ 32,400 seconds (9 hours business) = 0.03 sessions/sec × ~2.5 = 8 calls/sec
  • Expected response time: Average < 100 ms, 95th %ile < 200 ms
```

#### Network Metrics

```
NETWORK:
  Peak concurrent throughput: 15 Mbps
  TLS sessions: 300 (2× peak users for redundancy)
  Peak TLS rate: 10 sessions/sec
  
CALCULATION NOTES:
  • 150 peak users × 100 Kbps per user = 15 Mbps
  • TLS sessions: 150 × 2 = 300 sessions (2× factor for security/redundancy)
  • Session creation rate: 1,000 sessions/day ÷ 32,400 sec = 0.03 sessions/sec = ~1 session per 30 seconds
  • Peak rate occurs during 2-3 PM window: 10 sessions/sec at peak minute
```

#### Database Metrics

```
DATABASE:
  Peak QPS: 500 queries/second
  Average query time: 10 ms
  95th percentile query time: 50 ms
  Current database size: 10 GB
  Growth rate: 100 MB/month
  Projected 2-year size: ~14.4 GB
  
CALCULATION NOTES:
  • Sessions/day (1,000) × API calls per session (50) = 50,000 API calls
  • API calls to queries: Assuming ~10 queries per API call = ~500 QPS at peak
  • Average query time 10ms = 100 queries can run per second on single connection
  • With 50 connection pool, can handle: 50 × 100 = 5,000 QPS theoretically
  • Current usage: 10 GB (data + indexes)
  • Growth: 100 MB/month × 24 months = 2.4 GB → 12.4 GB (acceptable headroom)
```

#### API Metrics

```
API:
  Peak API calls/sec: 100 calls/second
  Average API response: 100 ms
  Total daily API calls: 50,000
  API availability target: 99.5%
  
CALCULATION NOTES:
  • 1,000 sessions × 50 API calls per session = 50,000 API calls per day
  • Peak minute: 50,000 ÷ 1,440 minutes = 35 calls/min = 0.58 calls/sec (baseline)
  • Peak hour (2-3 PM) handles 20% of daily traffic = 10,000 calls/hour = 2.8 calls/sec
  • Peak spike minute (peak minute in peak hour) = 100 calls/sec
  • Response time 100ms = 10 concurrent requests can process per second
  • At peak 100 calls/sec, need 10 concurrent processors
```

#### Infrastructure Sizing & Recommendations

```
INFRASTRUCTURE SIZING:

Web/Application Servers:
  Recommended: 2-3 servers (2 active + 1 spare)
  Hardware: Standard VM (2 CPU, 4 GB RAM) OR Dedicated 1U server
  Rationale:
    • 150 peak concurrent users ÷ 100 users per server = 1.5 servers needed
    • Add 1 spare for maintenance/failover = 2-3 total
    • Each server should handle ~100 concurrent users at < 100ms response
    • Memory per server: ~1.5 GB for app + 2.5 GB buffer
    • 2 CPU cores sufficient (1 for app, 1 for overhead)

Load Balancer:
  Recommended: 1 device (can be virtual)
  Options:
    • Physical: F5 LTM 1200d or equivalent (~$5,000-8,000)
    • Virtual: AWS NLB, Azure LB (~$32-50/month)
    • Open-source: HAProxy on VM (minimal cost)
  Rationale: Single point for routing, SSL termination, health checks

Database Servers:
  Primary DB: 1 high-performance server
  Backup Replica: 1 server (manual failover)
  Hardware specs:
    • vCPU: 4 cores (handle 500 QPS)
    • RAM: 16-32 GB (database + cache buffer = 10 GB data + 6 GB buffer)
    • Storage: 500 GB SSD (10 GB data + 400 GB transaction logs/backups)
    • IOPS: 1,000-3,000 IOPS adequate
  Rationale:
    • 500 QPS requires higher CPU than web servers
    • Index data needs fast memory access

Network:
  WAN circuit: 100 Mbps
  LAN: 1 Gbps (minimum)
  Rationale:
    • Peak throughput 15 Mbps
    • 100 Mbps = 6.7× peak (adequate headroom for growth + spikes)
    • 1 Gbps LAN for internal communication (web-to-DB)

Storage:
  Primary storage: 500 GB SSD
  Backup storage: 500 GB (off-site, cloud bucket)
  Retention: 30 days on-site, 90 days off-site
```

#### Cost Estimates (Annual)

```
COST BREAKDOWN - SMALL PROJECT:

Hardware/Cloud Infrastructure:
  3× Application servers @ $1,500/server/year:        $4,500
  1× Primary database server @ $3,000/year:           $3,000
  1× Backup database server @ $3,000/year:           $3,000
  Load balancer (virtual, included in cloud):        $600
  Network (100 Mbps circuit) @ $500/month:           $6,000
  Subtotal (Compute & Network):                      $17,100

Storage & Backup:
  SSD storage (1 TB) @ $200/year:                    $200
  Off-site backup (100 GB, cloud) @ $20/month:      $240
  Backup software/licensing:                         $500
  Subtotal (Storage):                                $940

Licensing & Services:
  Database licenses (if commercial):                 $2,000
  Monitoring & alerting tool:                        $1,200
  Security & compliance tools:                       $800
  Subtotal (Licensing):                              $4,000

Personnel (1 FTE dedicated Infrastructure engineer):
  Salary & benefits (fully loaded):                  $120,000
  Overhead (20%):                                    $24,000
  Subtotal (Personnel):                              $144,000

TOTAL ANNUAL COST: ~$166,240
Cost per user: $166.24/user/year
Cost per concurrent user (peak): $1,108.27

Contingency (20%): +$33,248
REALISTIC TOTAL: ~$199,488/year
```

#### Infrastructure Decision Tree

```
SMALL PROJECT - DECISION TREE

START: Planning a 500-1000 user project
│
├─→ Do you have 24/7 usage requirement?
│   ├─→ YES: Upgrade to MEDIUM tier (this small tier is 9-5 only)
│   └─→ NO: Continue with Small tier
│
├─→ Single data center or multi-DC?
│   ├─→ Single DC: Use 2-3 servers (this plan)
│   │   └─→ Maintenance window acceptable? YES → Proceed
│   │   └─→ Maintenance downtime NOT acceptable? → Need 2 DCs (move to Medium)
│   └─→ Multiple DCs: Move to MEDIUM tier (adds complexity & cost)
│
├─→ Database performance sufficient?
│   ├─→ Current response times < 100ms? YES → 1 primary + 1 replica
│   ├─→ Response times 100-200ms? YELLOW → Increase RAM, add indexes
│   └─→ Response times > 200ms? RED → Upgrade hardware or query optimization
│
├─→ Authentication (AD) response time acceptable?
│   ├─→ Average < 100ms? YES → Proceed
│   ├─→ Average 100-200ms? YELLOW → Consider local AD cache
│   └─→ Average > 200ms? RED → Network issue OR AD server overload
│
├─→ Cost acceptable?
│   ├─→ YES → Proceed to deployment
│   ├─→ NO → Optimize:
│   │   ├─→ Reduce to 2 app servers (lose redundancy)
│   │   ├─→ Downsize database hardware (monitor performance)
│   │   ├─→ Use open-source database (MySQL vs commercial)
│   │   └─→ Move to public cloud (reduce hardware costs)
│   └─→ Still NO? → Re-evaluate project scope
│
├─→ Growth expectation next 12 months?
│   ├─→ < 50% growth: Stay Small tier
│   ├─→ 50-100% growth: Plan Medium tier upgrade (Q2 2025)
│   └─→ > 100% growth: Plan Medium tier NOW (avoid crisis later)
│
└─→ DECISION: Proceed with 2-3 app servers + 1 primary DB + 1 replica DB setup
    Deploy on: [Cloud provider? Private datacenter? Hybrid?]
    Timeline: [6-8 weeks for infrastructure + application deployment]
    Monitoring: [Set up dashboards before go-live]
```

---

### TIER 2: MEDIUM PROJECT (5000-10000 Users) — Example

**PROJECT:** Enterprise HR System (Multi-Location)  
**DATE:** 2024-Q4  
**BUSINESS CONTEXT:** Global company, 24/5 business usage (some APAC coverage), multi-region requirement  

#### User Metrics

```
USER METRICS:
  Total registered users: 10,000
  Peak concurrent users: 1,500
  Daily active users: 4,000
  Sessions per day: 11,200
  Geographic distribution:
    - US Eastern (40%): 600 peak concurrent users, 1 PM ET
    - US Central (35%): 525 peak users, 12 PM CT
    - US Pacific (20%): 300 peak users, 11 AM PT
    - International (5%): 75 peak users (spread across time zones)
  
CALCULATION NOTES:
  • 4,000 daily active ÷ 10,000 total = 40% engagement (expected for HR system)
  • 11,200 sessions/day ÷ 4,000 users = 2.8 sessions per user (lunch + multiple logins)
  • Peak occurs at 1 PM ET (US-East region, overlaps Central and partial Pacific)
  • Concurrent distribution: 40% US-East + 35% US-Central = 75% peak at 1 PM ET
  • This model assumes: 60% of users during "day" vs 40% spread across overlapping hours
```

#### Authentication Metrics

```
AUTHENTICATION:
  AD calls per day: 33,600 (3 calls × 11,200 sessions)
  MFA calls per day: 5,600 (11,200 × 0.5 challenge rate)
  Peak auth rate: 50 calls/sec
  Peak MFA rate: 35 challenges/sec
  
CALCULATION NOTES:
  • Sessions per day: 11,200 × 3 AD lookups per session = 33,600 AD calls
  • Monthly AD calls: 33,600 × 30 = 1,008,000 (important for AD licensing)
  • MFA enabled for 85% of users (8,500 users)
  • MFA challenge on 50% of logins (more aggressive caching at Medium scale)
  • Peak calculation: 11,200 sessions/day ÷ 32,400 sec (9-hour business window) = 0.345 sessions/sec
    • ~0.345 × 150 (scaling peak minute) = ~50 AD calls/sec
  • MFA peak: 11,200 × 0.5 × (1/32,400) × 150 = ~35 challenges/sec
  • Expected AD response time: Average < 150 ms, 95th %ile < 250 ms
```

#### Network Metrics

```
NETWORK:
  Peak concurrent throughput: 225 Mbps
  TLS sessions: 3,000 (2× peak concurrent)
  Peak TLS rate: 100 sessions/sec
  
CALCULATION NOTES:
  • 1,500 peak users × 150 Kbps per user = 225 Mbps
  • TLS sessions: 1,500 × 2 = 3,000 sessions
  • Session creation peak: 11,200 sessions/day ÷ 32,400 sec × peak spike factor (~150) = ~50 sess/sec
    • At peak minute: ~100 sessions/sec
  • TLS session reuse: 70% (better caching at Medium scale)
  • Expected TLS handshake time: < 150 ms
```

#### Database Metrics

```
DATABASE:
  Peak QPS: 5,000 queries/second
  Average query time: 20 ms
  95th percentile query time: 100 ms
  Current database size: 100 GB
  Growth rate: 2 GB/month
  Projected 2-year size: ~148 GB (acceptable within 500 GB primary storage)
  Connection pool: 500 connections
  
CALCULATION NOTES:
  • Sessions (11,200) × API calls per session (100) = 1,120,000 API calls
  • API calls to DB queries: ~5 queries per API call = ~5,600 QPS estimated
  • Peak spike: 5,000 QPS (conservative, with caching)
  • Average query time 20ms on optimized indexes
  • 95th %ile 100ms indicates some slower queries (need monitoring)
  • Current 100 GB: User data (~40 GB) + Transactions (~30 GB) + Indexes (~25 GB) + Logs (~5 GB)
  • Growth 2 GB/month: Needs quarterly index maintenance
  • 2-year projection: 100 + (24 × 2) = 148 GB (fits in 500 GB allocated)
```

#### API Metrics

```
API:
  Peak API calls/sec: 1,000 calls/second
  Average API response: 200 ms
  Total daily API calls: 1,120,000
  API availability target: 99.9%
  
CALCULATION NOTES:
  • 11,200 sessions × 100 API calls per session = 1,120,000 calls/day
  • Peak hour (1-2 PM ET) handles 25% of daily traffic = 280,000 calls
  • Peak minute (peak minute in peak hour) = 280,000 ÷ 60 = 4,667 calls/min = 78 calls/sec
  • Peak spike minute: 1,000 calls/sec (conservative, with traffic spikes)
  • Response time 200ms = 5 concurrent requests can process per server per second
  • At peak 1,000 calls/sec, need: 1,000 ÷ 5 = 200 concurrent processors (across cluster)
```

#### Infrastructure Sizing & Recommendations

```
INFRASTRUCTURE SIZING:

Web/Application Servers:
  Primary Data Center (US-East): 5-6 servers
  Backup/DR Data Center (US-West): 2-3 servers
  Hardware per server: Medium VM (4 CPU, 8 GB RAM) OR 2U server
  Rationale:
    • 1,500 peak concurrent ÷ 300 users per server = 5 servers needed
    • Add 1 spare for maintenance = 6 total in primary
    • Backup DC: 2-3 servers (can spin up full service < 5 min)
    • Each server: 4 CPU (2 app threads, 2 for I/O + overhead)
    • Memory: ~1.5 GB for app + ~1.5 GB for local cache + 5 GB buffer = 8 GB

Load Balancers:
  Primary Data Center: 2 load balancers (active-active)
  Backup Data Center: 1 load balancer (standby)
  Hardware/Software:
    • Physical: F5 LTM 2200 (~$12,000 each × 2 = $24,000 primary)
    • Virtual: AWS ALB (~$1,000/month × 3 = $36,000/year)
    • Open-source: HAProxy on 2 VMs (redundant)
  Rationale:
    • Load balancer failure should not cause outage
    • SSL termination at LB level (encrypts web-to-app)
    • Health checks every 5 seconds

Database Servers:
  Primary DB (US-East): 1 high-performance server
  Read Replica 1 (same DC): 1 server for read-heavy queries
  Backup DB (US-West): 1 server with continuous replication
  Hardware specs:
    • vCPU: 8 cores (handle 5,000 QPS)
    • RAM: 64 GB (100 GB data + 1× working set + cache layer)
    • Storage: 1 TB SSD + 500 GB transaction logs
    • IOPS: 5,000-10,000 IOPS (high performance)
    • Replication: Lag target < 5 seconds
  Rationale:
    • 5,000 QPS requires significant CPU capacity
    • Read replica: Distribute read-heavy queries (reporting, dashboards)
    • Continuous replication to backup: Real-time DR
    • 64 GB RAM: Entire working set in memory + cache

Cache Layer (Redis/Memcached):
  Cluster: 2-3 cache servers (replicated)
  Hardware: 2 CPU, 32 GB RAM
  Rationale:
    • 100 GB database + caching 20% hot data = 20 GB cache needed
    • 2-3 servers: 32 GB × 2 = 64 GB total (supports failover)
    • Reduces database load significantly
    • Caches: Session data, user preferences, frequently accessed reports

Network:
  Primary DC WAN: 2 Gbps dual ISP circuits (1 Gbps each)
  Backup DC WAN: 1 Gbps circuit (can handle failover traffic)
  Direct Connect (private link): 10 Gbps for inter-DC replication
  LAN: 10 Gbps (minimum) for data center internal communication
  Rationale:
    • Peak throughput 225 Mbps
    • 2 Gbps = 9× peak (ample headroom + failover capacity)
    • Dual ISP: Protects against single ISP failure
    • Direct Connect: Low-latency replication between DCs

Storage & Backup:
  Primary storage: 2 TB SSD (database + logs)
  Backup storage: 1 TB local (hourly snapshots)
  Off-site backup: Cloud storage (AWS S3, Azure)
  Retention: 7 days on-site, 90 days off-site, 1 year archive
```

#### Cost Estimates (Annual)

```
COST BREAKDOWN - MEDIUM PROJECT:

Compute Infrastructure:
  Primary DC - 6 app servers @ $2,000/server/year:    $12,000
  Backup DC - 2 app servers @ $2,000/server/year:     $4,000
  Primary DB server @ $5,000/year:                    $5,000
  Read replica DB @ $5,000/year:                      $5,000
  Backup DB (US-West) @ $5,000/year:                  $5,000
  2× Load balancers (F5) @ $8,000/year (depreciation)$8,000
    OR 3× Virtual LBs @ $12,000/year (cloud):         $12,000
  2-3 Cache servers @ $2,000/server/year:            $6,000
  Subtotal (Compute):                                 $45,000

Network & Connectivity:
  Primary DC WAN (2 Gbps dual ISP) @ $2,500/month:   $30,000
  Backup DC WAN (1 Gbps) @ $1,000/month:             $12,000
  Direct Connect (10 Gbps) @ $500/month:             $6,000
  LAN infrastructure (10 Gbps switches):             $4,000
  Subtotal (Network):                                $52,000

Storage & Backup:
  SSD storage (3 TB) @ $400/year:                    $1,200
  Off-site cloud storage (500 GB archive) @ $5/GB:   $2,500
  Backup software & tools:                           $1,500
  Subtotal (Storage):                                $5,200

Licensing & Services:
  Database licenses (if commercial):                 $5,000
  Monitoring & observability tools:                  $3,600
  Security scanning & compliance:                    $2,000
  Logging & analytics platform:                      $3,000
  Subtotal (Licensing):                              $13,600

Personnel (1.5 FTE - Infrastructure Lead + Engineer):
  Infrastructure Lead ($140K) + benefits:            $168,000
  Infrastructure Engineer ($110K) + benefits:        $132,000
  Overhead (25%):                                    $75,000
  Subtotal (Personnel):                              $375,000

Disaster Recovery & Testing:
  Quarterly DR testing (labor + tools):              $5,000
  Annual comprehensive DR exercise:                  $10,000
  Subtotal (DR):                                     $15,000

TOTAL ANNUAL COST: ~$505,800
Cost per user: $50.58/user/year
Cost per concurrent user (peak): $337.20

Contingency (20%): +$101,160
REALISTIC TOTAL: ~$606,960/year
```

#### Infrastructure Decision Tree

```
MEDIUM PROJECT - DECISION TREE

START: Planning a 5000-10000 user project with multi-region requirements
│
├─→ Do you require < 1 minute RTO (Recovery Time Objective)?
│   ├─→ YES: Implement active-active dual-region (this plan)
│   └─→ NO: Consider primary + warm standby instead (saves ~20% cost)
│
├─→ What's your availability requirement?
│   ├─→ 99.5% (43 min downtime/month): Single DC + manual failover (Small tier)
│   ├─→ 99.9% (8.6 min downtime/month): Primary + DR (this plan - Medium)
│   └─→ 99.95%+ (< 2.6 min): Multi-active regions (upgrade to Enterprise)
│
├─→ Database replication topology?
│   ├─→ Primary + Read Replica (same DC):
│   │   • Faster reads, queries distribute
│   │   • Single-DC failure = complete outage
│   ├─→ Primary (US-East) + Replica (US-West):
│   │   • Geo-redundancy, low-latency failover
│   │   • Small replication lag (< 5 sec acceptable)
│   └─→ Multi-master (bi-directional):
│   │   • Requires conflict resolution logic
│   │   • More complex, only if write distribution needed
│   └─→ RECOMMENDATION: Primary + same-DC replica + backup-DC replica (this plan)
│
├─→ Single or dual ISP?
│   ├─→ Single ISP: Risk of ISP failure = complete outage (not recommended)
│   ├─→ Dual ISP (1 Gbps + 1 Gbps): Recommended for Medium tier
│   │   • Primary ISP handles normal traffic
│   │   • Automatic failover to backup ISP if primary down
│   │   • Realistic cost: ~$3,000/month per ISP
│   └─→ Multi-ISP (3+) + Direct Connect: Move to Enterprise tier
│
├─→ Cache layer needed?
│   ├─→ Current DB response < 50ms? Consider cache optional
│   ├─→ Current DB response 50-200ms? YES - add Redis/Memcached cache
│   │   • Reduces DB load by 70-80%
│   │   • Improves user experience by 2-3×
│   └─→ Current DB response > 200ms? RED FLAG
│       • Requires query optimization OR hardware upgrade first
│       • Cache helps but doesn't solve root cause
│
├─→ Monitoring & alerting?
│   ├─→ Basic (email alerts on downtime): ~$600/year
│   ├─→ Standard (dashboards + 5-min check intervals): ~$3,600/year (this plan)
│   └─→ Advanced (real-time APM, error tracking): ~$12,000/year
│
├─→ Disaster Recovery testing frequency?
│   ├─→ Annual only: Risk of untested failover
│   ├─→ Quarterly + annual: Recommended (this plan)
│   │   • Quarterly: Targeted tests (1-2 hours each)
│   │   • Annual: Full 24-hour recovery exercise
│   └─→ Monthly: Overkill for this scale, reserve for Enterprise
│
├─→ Cost acceptable?
│   ├─→ YES: Proceed to deployment
│   ├─→ NO - Optimize to save 15-20%:
│   │   ├─→ Reduce app servers (5 → 4, adds risk)
│   │   ├─→ Merge backup DC into primary (manual failover only)
│   │   ├─→ Use cloud provider (may be cheaper than on-prem)
│   │   ├─→ Extend maintenance window (more downtime acceptable)
│   │   └─→ Single ISP (not recommended, but saves $12k/year)
│   └─→ Still NO? → Review project scope or move to cloud provider
│
├─→ Growth expectation next 24 months?
│   ├─→ < 25% growth: Stay Medium tier
│   ├─→ 25-50% growth: Plan Enterprise upgrade (Q2 2025)
│   ├─→ 50-100% growth: Implement Enterprise tier features NOW
│   └─→ > 100% growth: Enterprise tier mandatory, plan for multi-region NOW
│
└─→ DECISION: Implement Medium tier with dual-DC active-standby
    Primary DC location: [Choose based on user concentration]
    Backup DC location: [Choose different geographic region]
    Cloud or on-premise?: [Cost vs. control analysis]
    Timeline: [12-14 weeks for full implementation + testing]
    Go-live validation: [2-week shadow period before full cutover]
```

---

### TIER 3: ENTERPRISE PROJECT (50000+ Users) — Example

**PROJECT:** Global Financial Services Platform  
**DATE:** 2024-Q4  
**BUSINESS CONTEXT:** 24/7 global operations, mission-critical, compliance-heavy (GDPR, HIPAA, SOC2)  

#### User Metrics

```
USER METRICS:
  Total registered users: 150,000
  Peak concurrent users: 15,000
  Daily active users: 35,000
  Sessions per day: 112,000
  Geographic distribution (by peak concurrent):
    - US Eastern (35%): 5,250 peak users, 9 AM ET
    - US Central (20%): 3,000 peak users, 8 AM CT
    - US Pacific (20%): 3,000 peak users, 6 AM PT
    - Europe / EMEA (15%): 2,250 peak users, 2 PM UTC / 9 AM UK
    - Asia-Pacific (10%): 1,500 peak users, 10 PM SGT
  
CALCULATION NOTES:
  • 35,000 daily active ÷ 150,000 total = 23% engagement (financial platform, not all daily users needed)
  • 112,000 sessions/day ÷ 35,000 users = 3.2 sessions per user (traders/active users more sessions)
  • Peak distribution: Staggered across time zones, true global 24/7 load
  • During overlap periods (7-9 AM ET): Multiple regions peak simultaneously
    • US-East + partial US-Central + partial Europe = potential spike
  • Trading/market hours may show non-standard peaks (e.g., market open 9:30 AM ET)
```

#### Authentication Metrics

```
AUTHENTICATION:
  AD calls per day: 448,000 (4 calls × 112,000 sessions)
  MFA calls per day: 44,800 (112,000 × 0.4 challenge rate, aggressive caching)
  Peak auth rate: 350 calls/sec
  Peak MFA rate: 280 challenges/sec
  Monthly AD calls: 13,440,000 (critical for AD licensing & performance)
  
CALCULATION NOTES:
  • Sessions per day: 112,000 × 4 AD lookups per session = 448,000 AD calls
  • MFA enabled for 90% of users (135,000 users)
  • MFA challenge on 40% of logins (highly aggressive caching at Enterprise scale)
  • Peak calculation: 112,000 sessions/day ÷ 32,400 sec × spike factor (~150) = ~350 AD calls/sec
  • MFA peak: 112,000 × 0.4 × (1/32,400) × spike factor = ~280 challenges/sec
  • Expected AD response time: Average < 200 ms, 95th %ile < 300 ms, max < 1500 ms
  • AD infrastructure requirement:
    • Minimum 2 AD servers in US, 1 in EMEA, 1 in APAC
    • Load balancer across AD servers
    • AD cache layer (Redis) for group lookups (reduces latency 90%)
  • Monthly 13.4M calls: Equivalent to ~450K calls/day × 30 days
    - AD licensing: May need enterprise license (affects cost)
    - Consider AD federation or sync to local cache
```

#### Network Metrics

```
NETWORK:
  Peak concurrent throughput: 3 Gbps
  TLS sessions: 30,000 (2× peak concurrent)
  Peak TLS rate: 700 sessions/sec
  Session reuse rate: 75% (maximum caching at Enterprise scale)
  
CALCULATION NOTES:
  • 15,000 peak users × 200 Kbps per user = 3,000 Mbps = 3 Gbps
  • TLS sessions: 15,000 × 2 = 30,000 concurrent sessions
  • Session creation peak: 112,000 sessions/day ÷ 32,400 sec × spike factor (~250) = ~700 sessions/sec
  • TLS session reuse 75%: Reduces handshake overhead
  • Expected TLS handshake time: < 100 ms (must be very optimized)
  • TLS 1.3 requirement: Faster handshakes, better security
  • 0-RTT (zero round-trip time) support: Resume sessions instantly
```

#### Database Metrics

```
DATABASE:
  Peak QPS: 50,000 queries/second
  Average query time: 15 ms
  95th percentile query time: 50 ms
  99th percentile query time: 150 ms (under peak load)
  Current database size: 500 GB
  Growth rate: 10 GB/month
  Projected 2-year size: ~740 GB
  Connection pool: 5,000 connections
  
CALCULATION NOTES:
  • Sessions (112,000) × API calls per session (150) = 16,800,000 API calls
  • API calls to DB queries: ~3 queries per API call (heavy caching) = ~50,400 QPS estimated
  • Peak spike: 50,000 QPS (conservative, with caching + read replicas)
  • Average query time 15ms on highly optimized indexes + cache
  • 95th %ile 50ms, 99th %ile 150ms: Indicates some slow queries under peak (expected)
  • Current 500 GB: User data (~150 GB) + Transactions/logs (~150 GB) + Indexes (~150 GB) + Backups (~50 GB)
  • Growth 10 GB/month: Requires monthly capacity review
  • 2-year projection: 500 + (24 × 10) = 740 GB
  • 5,000 connection pool: Handles high concurrency, allows connection pooling by region
  • Database scaling strategy:
    • Sharding: By geographic region (US shard, EU shard, APAC shard)
    • Read replicas: 2+ per shard for load distribution
    • Multi-master for some use cases (requires conflict resolution)
```

#### API Metrics

```
API:
  Peak API calls/sec: 10,000 calls/second
  Average API response: 100 ms
  95th percentile response: 300 ms
  Total daily API calls: 16,800,000
  API availability target: 99.95%
  Downtime budget: 2.6 minutes per month
  
CALCULATION NOTES:
  • 112,000 sessions × 150 API calls per session = 16,800,000 calls/day
  • Peak hour (9-10 AM ET) handles 20% of daily traffic = 3,360,000 calls
  • Peak minute (peak minute in peak hour) = 3,360,000 ÷ 60 = 56,000 calls/min = ~930 calls/sec
  • Peak spike minute (concurrent peak regions): 10,000 calls/sec
  • Response time 100ms average = 10 concurrent requests can process per server per second
  • At peak 10,000 calls/sec, need: 10,000 ÷ 10 = 1,000 concurrent API server capacity
  • API gateway requirement:
    • Multi-region gateways (US, EMEA, APAC)
    • Each gateway handles ~3,000-4,000 calls/sec
    • Load balancing between gateways
  • Rate limiting strategy:
    • Global: 10,000 req/sec
    • Per-user: 100+ req/sec (tiered by subscription)
    • Per-IP: 10 req/sec (unauthenticated)
    • Per-endpoint: 1-100 req/sec (depends on operation cost)
```

#### Infrastructure Sizing & Recommendations

```
INFRASTRUCTURE SIZING:

REGION 1: US-EAST (Primary Data Center)
  
  Web/Application Servers:
    Deployment: 10-15 servers across 2-3 availability zones
    Hardware per server: Large VM (8+ CPU, 16-32 GB RAM) OR 1U server
    Rationale:
      • 5,250 peak users (US-East) ÷ 400 users per server = ~13 servers
      • Add fault tolerance (1-2 AZ failure) = 15 servers total
      • Each server: 8 CPU (4 app threads, 4 for I/O + TLS), 32 GB RAM
      • Auto-scaling: 10-15 min ramp up/down during peak hours
  
  Load Balancers:
    Active-Active pair (HA): 2 load balancers
    Hardware/Software:
      • Physical: F5 LTM 5050 or equivalent (~$50,000 each)
      • Virtual: AWS ALB (10M+ requests/month = $1,000+/month)
      • Multiple NLBs: For extreme scale (100k+ concurrent connections)
    Rationale:
      • SSL/TLS termination (CPU intensive at this scale)
      • 30,000 concurrent sessions require high-performance LB
      • Session affinity: Optional (depends on stateless design)
  
  Database Cluster:
    Primary DB (3-node cluster for HA):
      • Hardware: Enterprise database server
      • vCPU: 16+ cores (handle 50,000 QPS per node)
      • RAM: 128 GB+ (working set + buffer pool + cache)
      • Storage: 1+ TB SSD + 2 TB transaction logs/backups
      • IOPS: 20,000+ IOPS (NVMe SSDs recommended)
    
    Read Replicas (2-3 per cluster):
      • Separate analytics replicas (non-critical reads)
      • 8 CPU, 64 GB RAM (smaller than primary)
      • Dedicated for dashboards, reports, search indexing
    
    Backup DB (continuous replication):
      • Identical spec to primary
      • Real-time replication (< 50ms lag)
      • Warm standby (can promote < 1 min)
  
  Cache Layer (Redis Cluster):
    Cluster: 3-6 cache nodes
    Hardware: 4 CPU, 64-128 GB RAM per node
    Data: 100+ GB hot data (20% of 500 GB DB)
    Rationale:
      • Reduces DB load by 80-90%
      • Session store: Shared across regions (via replication)
      • Caching: User preferences, frequently accessed data
      • Rate limiting: Distributed counters
  
  Search Index (Elasticsearch/OpenSearch):
    Cluster: 3-5 nodes
    Hardware: 4 CPU, 32 GB RAM
    Data size: 100-200 GB (indexes for financial data)
    Rationale:
      • Full-text search over large datasets
      • Real-time index updates (< 1 second latency)
      • Distributed across replicas for HA

REGION 2: US-WEST (Active-Active Failover)
  
  Web/Application Servers: 10-15 servers (mirror US-East)
  Load Balancers: 2 (active-active)
  Database Cluster: 3-node (bi-directional replication with US-East)
  Cache Layer: 3-6 nodes (replicated with US-East)
  Search Cluster: 3-5 nodes (continuous sync)
  
  Replication Lag Target: < 50 ms
  Conflict Resolution: Last-write-wins + application logic
  Cross-DC Network: 10+ Gbps Direct Connect or Dedicated fiber

REGION 3: EUROPE (DR + Compliance)
  
  Web/Application Servers: 2-3 servers (standby mode)
  Database Cluster: 1 server (continuous replication from both US)
  Purpose:
    • GDPR compliance: European data residency
    • DR site: Can spin up full service < 5 minutes
    • Legal: Localized data storage for EU customers
  
  Replication: One-way from US-East, automatic promotion if both US regions fail

Network Infrastructure:
  
  WAN Circuits:
    Per Site: 10+ Gbps (5× peak for headroom)
    US-East WAN: 2× 10 Gbps ISPs (20 Gbps total)
    US-West WAN: 2× 10 Gbps ISPs (20 Gbps total)
    Europe WAN: 1× 10 Gbps ISP (10 Gbps minimum)
  
  Inter-DC Connectivity:
    US-East ↔ US-West: 10 Gbps Direct Connect (sub-50ms latency)
    US-East → Europe: 10 Gbps transatlantic link (100-200ms latency acceptable)
  
  LAN: 100 Gbps data center fabric (minimum)
  
  CDN: Content delivery for static assets, geographic caching

Storage & Backup:
  
  Primary Storage: 2+ TB SSD per site
  Transaction Logs: 2+ TB SSD (continuous replication)
  Snapshots: Hourly persistent storage (AWS EBS snapshots, etc.)
  Off-site Backups: Multiple cloud providers (AWS, Azure)
  Retention: 30 days snapshots, 1 year archives, 7 year compliance retention
  
  Recovery Capability:
    Point-in-time recovery: 30 days
    Disaster recovery: 7 years of archive data
    Backup test: Monthly restore validation
```

#### Cost Estimates (Annual)

```
COST BREAKDOWN - ENTERPRISE PROJECT:

Compute Infrastructure (3 regions):

US-East Data Center:
  15 app servers @ $3,500/server/year:                 $52,500
  Primary DB (3-node cluster) @ $20,000/year:          $20,000
  Read replicas (2×) @ $12,000/year each:              $24,000
  2× Load balancers (F5 or cloud) @ $12,000/year:      $12,000
  3-6 Cache servers @ $3,000/year each:                $15,000
  3-5 Search/index servers @ $3,500/year each:         $17,500
  Subtotal US-East:                                    $141,000

US-West Data Center:
  15 app servers @ $3,500/server/year:                 $52,500
  DB cluster (3-node bi-directional) @ $20,000/year:   $20,000
  Read replicas (2×) @ $12,000/year each:              $24,000
  2× Load balancers @ $12,000/year:                    $12,000
  3-6 Cache servers @ $3,000/year each:                $15,000
  3-5 Search servers @ $3,500/year each:               $17,500
  Subtotal US-West:                                    $141,000

Europe Data Center:
  3 app servers @ $3,500/year:                         $10,500
  Backup DB (1 server) @ $15,000/year:                 $15,000
  Cache servers (1-2) @ $3,000/year:                   $3,000
  Search replica (1-2) @ $3,500/year:                  $3,500
  Subtotal Europe:                                     $32,000

Subtotal Compute:                                      $314,000

Network & Connectivity:

WAN Circuits:
  US-East (2× 10 Gbps ISPs) @ $5,000/month each:      $120,000
  US-West (2× 10 Gbps ISPs) @ $5,000/month each:      $120,000
  Europe (1× 10 Gbps ISP) @ $3,000/month:              $36,000
  Subtotal WAN:                                        $276,000

Inter-DC Links:
  US-East ↔ US-West (10 Gbps Direct Connect):         $12,000
  US-East → Europe (Transatlantic link):               $24,000
  Subtotal Inter-DC:                                   $36,000

Network Management:
  MPLS/SD-WAN management:                              $6,000
  Network monitoring tools:                            $4,800
  Subtotal Network Management:                         $10,800

Subtotal Network:                                      $322,800

Storage & Backup:

Primary Storage (3 DCs): 6+ TB SSD @ $600/year:       $3,600
Transaction Logs: 6+ TB SSD @ $600/year:              $3,600
Off-site Cloud Storage:
  AWS S3 storage (500 TB archive) @ $11.52/TB:        $5,760
  Multi-region replication surcharge:                 $2,000
Backup Software:
  Enterprise backup solution:                         $5,000
  Disaster recovery as a service:                     $8,000
Subtotal Storage:                                      $27,960

Licensing & Services:

Database Licenses:
  Enterprise DB software @ $25,000/year:               $25,000
  High-availability modules:                          $8,000

Monitoring & Observability:
  Datadog / New Relic / Similar @ $12,000/year:       $12,000
  Log aggregation (ELK / Splunk) @ $6,000/year:       $6,000
  APM tools:                                          $4,000

Security:
  SIEM (Security Incident & Event Management):        $12,000
  Security scanning / compliance scanning:            $5,000
  Encryption key management (HSM):                    $6,000
  DDoS protection service:                            $12,000

Compliance & Testing:
  Compliance audit tools (SOC2, HIPAA, GDPR):         $5,000
  Penetration testing (annual):                       $10,000
  Vulnerability assessments (quarterly):             $6,000

Subtotal Licensing:                                    $111,000

Personnel (5-7 FTE):

Infrastructure Director @ $180K + benefits:           $234,000
Senior Infrastructure Lead @ $150K + benefits:        $195,000
Senior Database DBA @ $140K + benefits:               $182,000
Infrastructure Engineer (2×) @ $120K + benefits:      $312,000
DevOps/SRE Engineer @ $125K + benefits:               $162,500
Junior SRE @ $95K + benefits:                         $123,500
Overhead (25%):                                       $400,000

Subtotal Personnel:                                   $1,609,000

Disaster Recovery & Business Continuity:

Quarterly DR testing (labor + tools):                 $20,000
Annual comprehensive DR exercise (72 hours):          $30,000
DR documentation & runbook maintenance:               $8,000
Insurance (cyber liability + business interruption):  $45,000

Subtotal DR/BC:                                       $103,000

Professional Services:

Performance optimization consulting:                  $15,000
Architecture review (annual):                         $10,000
Training & certification:                             $8,000

Subtotal Professional Services:                       $33,000

TOTAL ANNUAL COST: ~$2,520,760
Cost per user: $16.81/user/year
Cost per concurrent user (peak): $168.05

Contingency (20%): +$504,152
REALISTIC TOTAL: ~$3,024,912/year

NOTES:
  • If using public cloud (AWS/Azure) instead of on-premise: May be $3.5-5M/year
  • Operational complexity significantly higher at this scale
  • Security & compliance becomes 15-20% of total cost
  • Personnel is largest cost component (53% of total)
```

#### Infrastructure Decision Tree

```
ENTERPRISE PROJECT - DECISION TREE

START: Planning a 50000+ user global platform with mission-critical requirements
│
├─→ What is your availability requirement?
│   ├─→ 99.9% (8.6 min downtime/month): Not adequate for Enterprise
│   ├─→ 99.95% (2.6 min downtime/month): This plan - minimum for Enterprise
│   └─→ 99.99% (< 10 seconds downtime/month): Ultra-high availability
│       └─→ Requires 3+ active regions, requires expertise beyond this guide
│
├─→ Single region, dual-region, or multi-region?
│   ├─→ Single region: NOT ACCEPTABLE for Enterprise
│   │   └─→ Single failure = complete outage (no redundancy)
│   ├─→ Dual-region (US-East + US-West): MINIMUM - this plan
│   │   • Active-active design
│   │   • RTO < 5 minutes
│   │   • RPO < 5 seconds
│   └─→ Tri-region (US + EU + APAC): RECOMMENDED
│       • Compliance requirements often demand this
│       • Better global performance
│       • Highest redundancy (any 1 region can fail)
│
├─→ Compliance requirements?
│   ├─→ GDPR (EU customers): MANDATORY - EU data must stay in EU
│   │   └─→ Requires Europe region with local backup
│   ├─→ HIPAA (Healthcare data): MANDATORY - Encryption + audit logging
│   │   └─→ Dedicated region isolation + encryption key management
│   ├─→ PCI-DSS (Payment cards): MANDATORY - Tokenization + isolation
│   │   └─→ Separate PCI-compliant infrastructure
│   ├─→ SOC2: MANDATORY - Audit controls + change management
│   │   └─→ Requires documented procedures + quarterly testing
│   └─→ CCPA (California): Consider - Customer data rights tracking
│
├─→ Database replication strategy?
│   ├─→ Primary + read replicas (same DC): Single DC failure = outage
│   │   └─→ NOT ACCEPTABLE for Enterprise
│   ├─→ Primary (US-East) + replicas (US-West): This plan - recommended
│   │   • Bi-directional replication (< 50ms lag)
│   │   • Either DC can serve traffic (active-active)
│   │   • Conflict resolution via application logic
│   └─→ Database sharding (by geography):
│       • US shard + EU shard + APAC shard
│       • Independent write capacity per shard
│       • Complex federation logic (avoid unless necessary)
│
├─→ Public cloud vs. on-premise?
│   ├─→ Public Cloud (AWS/Azure/GCP):
│   │   PROS: Auto-scaling, managed services, built-in DR
│   │   CONS: Less control, potentially higher cost at this scale
│   │   Cost estimate: $3.5-5M/year
│   ├─→ On-Premise:
│   │   PROS: Full control, lower per-unit cost at scale, compliance easier
│   │   CONS: Capital expenditure, operational complexity
│   │   Cost estimate: $2.5-3M/year (this plan)
│   └─→ RECOMMENDATION: Hybrid approach
│       • Primary workloads on-premise
│       • Cloud for bursting + backup + DR
│
├─→ Cache layer strategy?
│   ├─→ Optional: If DB response time < 50ms (not typical at this scale)
│   ├─→ RECOMMENDED: Redis/Memcached cluster (this plan)
│   │   • Reduces DB load by 80-90%
│   │   • Session store (shared across regions)
│   │   • Distributed rate limiting
│   └─→ Mandatory: If DB response time > 100ms
│       • Indicates query optimization needed first
│       • Add cache AFTER query optimization
│
├─→ API Gateway architecture?
│   ├─→ Single gateway: NOT ACCEPTABLE (single point of failure)
│   ├─→ Multi-region gateways (this plan): RECOMMENDED
│   │   • Each region handles local traffic
│   │   • Failover to backup region if primary down
│   │   • Rate limiting at gateway level
│   └─→ Global API gateway + regional edge caches:
│       • More complex, provides better latency
│       • Use if global user base with distributed load
│
├─→ Disaster recovery strategy?
│   ├─→ Manual failover (not acceptable): Humans make mistakes under pressure
│   ├─→ Semi-automatic failover (database replication to DR):
│   │   • Manual health check + decision to failover
│   │   • Slower (5-30 min typical)
│   ├─→ Fully automatic failover (this plan): RECOMMENDED
│   │   • Monitors detect failure, trigger failover
│   │   • No human intervention needed (< 1 min RTO)
│   │   • Requires extensive testing (quarterly minimum)
│   └─→ Zero-downtime deployment: REQUIRED
│       • Blue-green or canary deployments
│       • No maintenance windows needed
│
├─→ Testing frequency?
│   ├─→ Annual DR testing: Minimum acceptable
│   │   └─→ Risk: If failover never tested, it may fail when needed
│   ├─→ Quarterly DR testing (this plan): RECOMMENDED
│   │   • Targeted tests: 1-2 hours each
│   │   • Builds confidence in procedures
│   │   • Keeps team trained
│   └─→ Monthly failover drills: Overkill but acceptable for critical systems
│
├─→ Performance targets?
│   ├─→ API response time 95th %ile:
│   │   ├─→ < 100 ms: Excellent (requires heavy optimization)
│   │   ├─→ 100-300 ms: Good (this plan)
│   │   └─→ > 300 ms: Consider optimization
│   ├─→ Database query time 95th %ile:
│   │   ├─→ < 50 ms: Excellent
│   │   ├─→ 50-100 ms: Good (this plan)
│   │   └─→ > 100 ms: Requires optimization
│   └─→ TLS handshake time < 100 ms: Use TLS 1.3 + 0-RTT
│
├─→ Security posture?
│   ├─→ Basic: Firewalls + SSL/TLS only
│   │   └─→ NOT ACCEPTABLE for Enterprise
│   ├─→ Standard (this plan): 
│   │   • SIEM + threat monitoring
│   │   • Penetration testing (annual)
│   │   • DDoS protection
│   │   • Key management (HSM)
│   └─→ Advanced: 
│   │   • Red team exercises (quarterly)
│   │   • Zero-trust architecture
│   │   • Continuous security monitoring
│
├─→ Monitoring & observability?
│   ├─→ Basic (email alerts): NOT ACCEPTABLE
│   ├─→ Standard (this plan):
│   │   • Dashboards updated every minute
│   │   • Alert thresholds for critical metrics
│   │   • 24/7 on-call rotation
│   │   • Incident response procedures
│   └─→ Advanced: 
│   │   • Real-time APM (Application Performance Monitoring)
│   │   • ML-based anomaly detection
│   │   • SLO tracking + SLI monitoring
│       • Budget-based alerting (cost anomalies)
│
├─→ Cost acceptable?
│   ├─→ YES - proceed to implementation
│   ├─→ NO - Optimization options (save 15-30%):
│   │   ├─→ Reduce to dual-region only (remove Europe)
│   │   ├─→ Use public cloud (may be cheaper at this scale)
│   │   ├─→ Extend maintenance windows (limits zero-downtime requirement)
│   │   ├─→ Reduce monitoring frequency (increases risk)
│   │   ├─→ Annual DR testing only (increases risk)
│   │   └─→ Reduce redundancy (consolidate servers)
│   └─→ Still NO? → Re-evaluate business requirements
│       └─→ Cost may exceed revenue (time to pivot or fold)
│
├─→ Growth expectation next 24-36 months?
│   ├─→ < 25% growth: Maintain current tier
│   ├─→ 25-50% growth: Plan capacity additions (additional regions)
│   ├─→ 50-100% growth: Begin design for ultra-high availability (99.99%+)
│   └─→ > 100% growth: Consider federation or multi-tenancy model
│
└─→ DECISION: Implement Enterprise tier with dual-region active-active
    Primary regions: [US-East + US-West]
    DR/Compliance region: [Europe]
    Cloud provider: [AWS / Azure / On-premise / Hybrid]
    Implementation timeline: [18-24 months for full rollout]
    Phased approach:
      Phase 1 (Months 1-6): US-East infrastructure + monitoring
      Phase 2 (Months 6-12): US-West active-active + DR failover
      Phase 3 (Months 12-18): Europe region + compliance setup
      Phase 4 (Months 18-24): Zero-downtime deployment + optimization
    Go-live validation: [1-month shadow period + DR drills]
    Risk acceptance: [Board approval required due to cost]
```

---

## Summary: Choosing Your Tier

| Metric | Small | Medium | Enterprise |
|--------|-------|--------|------------|
| **Users** | 500-1K | 5K-10K | 50K+ |
| **Peak Concurrent** | 150 | 1,500 | 15,000 |
| **Peak API Calls/sec** | 100 | 1,000 | 10,000 |
| **App Servers Needed** | 2-3 | 5-6 | 15-50 |
| **Data Centers** | 1 | 2 | 3+ |
| **Availability Target** | 99.5% | 99.9% | 99.95% |
| **RTO** | 15-30 min | 5-10 min | < 5 min |
| **RPO** | 1 hour | 5 seconds | < 5 seconds |
| **Annual Cost** | ~$200K | ~$600K | ~$3M |
| **Failover** | Manual | Semi-auto | Full auto |
| **Compliance** | Optional | SOC2 | GDPR/HIPAA/PCI |

---

**Key Takeaway:** Use these filled-in examples as templates for your project. Copy the entire section for your tier, replace project name/metrics, and adjust infrastructure/costs based on your specific requirements. The decision trees help you determine if you've chosen the right tier or if adjustments are needed.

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

### TESTING TEMPLATES & CHECKLISTS

#### PRE-TEST CHECKLIST (Execute 48 hours before)

```
TEMPLATE: Pre-Test Checklist
PROJECT: ________________  DATE: ________________  DRILL #: ____
CONDUCTED BY: ________________  APPROVED BY: ________________

BACKUPS & DATA VERIFICATION:
  ☐ Latest full backup verified (timestamp: ________________)
  ☐ Incremental backup chain verified (last 7 days intact)
  ☐ Backup restoration tested on sandbox (date: ________________)
  ☐ Backup storage accessible & readable
  ☐ Replication lag monitored (current: ______ seconds)
  ☐ Database consistency check passed
  ☐ Transaction logs archived & available
  
NOTIFICATIONS & STAKEHOLDERS:
  ☐ Stakeholders notified (email sent: ________________)
  ☐ Customers informed (incident channel posted)
  ☐ Internal teams briefed (Slack posted)
  ☐ Emergency contacts list updated & verified
  ☐ War room calendar blocked
  ☐ On-call team confirmed & available
  ☐ Escalation procedures reviewed
  
DOCUMENTATION & PROCEDURES:
  ☐ Runbook printed & available
  ☐ Contact list posted in war room
  ☐ Procedure walkthrough completed with team
  ☐ Success criteria reviewed & understood
  ☐ Troubleshooting section reviewed
  ☐ Rollback procedures documented
  ☐ Communication plan prepared
  
INFRASTRUCTURE CHECK:
  ☐ Primary environment stable (latency normal)
  ☐ Backup environment accessible & monitored
  ☐ Replication active & lag acceptable
  ☐ Monitoring/alerting systems armed
  ☐ Log aggregation running
  ☐ Performance baseline captured
  ☐ Network connectivity verified
  
PERMISSIONS & ACCESS:
  ☐ All required credentials available
  ☐ VPN access tested
  ☐ Database admin access confirmed
  ☐ Load balancer access available
  ☐ Cloud console access verified
  ☐ Bastion hosts reachable
  
SAFETY & LIMITS:
  ☐ Maintenance window scheduled & isolated
  ☐ Production traffic NOT rerouted yet
  ☐ Chaos engineering tools configured
  ☐ Kill switch accessible & tested
  ☐ Rollback procedure ready
  ☐ Timer/clock synchronized across team

SIGN-OFF:
  Checklist Completed By: ________________ Time: ________________
  Approved for Testing: ________________ Time: ________________
  
  NOTES:
  ___________________________________________________________________
  ___________________________________________________________________
```

---

#### DURING-TEST MONITORING CHECKLIST

```
TEMPLATE: Real-Time Monitoring During Drill
PROJECT: ________________  DRILL START TIME: ________________

MONITORING LEAD: ________________  SCRIBE: ________________

BASELINE METRICS (Capture at T+0):
  Primary Response Time (p95): ______ ms
  Primary Error Rate: ______ %
  Primary Throughput: ______ req/sec
  Database Replication Lag: ______ ms
  User Sessions Active: ______ sessions
  
  [CHECKPOINT] Baseline recorded at: ________________

PHASE 1: TEST INITIATION (T+0 to T+5 min)
  ☐ T+0:   Test begins - Log event "DR_TEST_STARTED"
  ☐ T+1:   Chaos action executed (server down / failover triggered)
  ☐ T+2:   Monitoring alert fired
  ☐ T+3:   On-call team acknowledged alert
  ☐ T+5:   First status report collected

  [CHECKPOINT] Event: ________________ Status: Pass/Fail (circle)

PHASE 2: FAILOVER IN PROGRESS (T+5 to T+target)
  ☐ Failover Status: (Initial / In Progress / Complete)
  ☐ Primary services: (Up / Down / Degraded)
  ☐ Backup services: (Offline / Starting / Online)
  ☐ Database promotion: (Pending / In Progress / Complete)
  ☐ DNS updating: (Not started / In progress / Complete)
  
  Replication Lag During Failover:
    T+5 min:  ______ ms
    T+10 min: ______ ms
    T+15 min: ______ ms
  
  [CHECKPOINT] Failover progress monitored - Status: Pass/Fail

PHASE 3: SERVICE RECOVERY (T+target onwards)
  ☐ Backup receiving traffic: (Yes / No) Time: ________________
  ☐ Application errors: (None / <1% / >1%)
  ☐ User sessions re-established: ______ / ______ active
  ☐ Database queries: (Normal / Slow / Failed)
  ☐ API health: (Green / Yellow / Red)
  
  Performance During Failover:
    Response Time (p95): ______ ms (target: ______ ms)
    Error Rate: ______ % (target: <1%)
    Throughput: ______ req/sec
  
  [CHECKPOINT] Recovery phase metrics - Status: Pass/Fail

PHASE 4: VERIFICATION & VALIDATION (T+target+5 to T+target+15)
  ☐ Backup fully operational
  ☐ All users able to login
  ☐ Core functionality working
  ☐ Data integrity verified (spot check)
  ☐ Replication healthy
  
  Issues Encountered:
    1. ___________________________________________________________________
    2. ___________________________________________________________________
    3. ___________________________________________________________________
  
  [CHECKPOINT] Validation complete - Status: Pass/Fail

REAL-TIME ISSUES LOG:
  
  Issue 1:
    Time: ______ Severity: (Low/Medium/High)
    Description: ___________________________________________________________________
    Resolution: ___________________________________________________________________
    Time Resolved: ______ Owner: ________________
  
  Issue 2:
    Time: ______ Severity: (Low/Medium/High)
    Description: ___________________________________________________________________
    Resolution: ___________________________________________________________________
    Time Resolved: ______ Owner: ________________

COMMUNICATIONS TIMELINE:
  ☐ T+0:   War room standup - "Test starting"
  ☐ T+5:   Status update #1 - "Failover initiated"
  ☐ T+10:  Status update #2 - "Services recovering"
  ☐ T+15:  Status update #3 - "Backup operational"
  ☐ T+20:  Completion announcement

TEST END TIME: ________________  TOTAL DURATION: ________________
```

---

#### POST-TEST VALIDATION CHECKLIST

```
TEMPLATE: Post-Test Validation & Sign-Off
PROJECT: ________________  DRILL DATE: ________________

CONDUCTED BY: ________________  REVIEWED BY: ________________

FUNCTIONAL VALIDATION:
  ☐ All services responding normally
  ☐ Users able to login & authenticate
  ☐ Core features functional (checklist: _____________________)
  ☐ Database queries completing successfully
  ☐ No data loss detected
  ☐ Replication healthy & synced
  ☐ Backups still valid & accessible
  
DATA INTEGRITY CHECKS:
  ☐ Transaction count correct: ______ (expected: ______)
  ☐ User data sample verified (10 random users)
  ☐ Financial data reconciled (if applicable)
  ☐ File integrity verified
  ☐ Configuration files in sync
  ☐ No orphaned or corrupted records
  
RECOVERY TIME METRICS:
  Measured RTO (actual time to recovery): ______ minutes
  Planned RTO (target): ______ minutes
  Result: (Met / Exceeded / Failed) [circle]
  
  Measured RPO (actual data loss): ______ seconds
  Planned RPO (target): ______ seconds
  Result: (Met / Exceeded / Failed) [circle]
  
PERFORMANCE BASELINE RESTORED:
  Response Time (p95): ______ ms (baseline: ______ ms)
  Error Rate: ______ % (baseline: ______ %)
  Throughput: ______ req/sec (baseline: ______ req/sec)
  
SYSTEM CLEANUP & RESET:
  ☐ Backup systems returned to standby
  ☐ Replication re-enabled (if disabled)
  ☐ Monitoring reset to normal thresholds
  ☐ Logs analyzed & archived
  ☐ Temporary test data removed
  ☐ Configurations reverted
  ☐ Chaos engineering tools disabled
  
DOCUMENTATION REVIEW:
  ☐ Procedure accuracy: (Accurate / Needs Update)
  ☐ Timing estimates valid: (Yes / Needs Revision)
  ☐ Troubleshooting section helpful: (Yes / No / Incomplete)
  ☐ Contact list current: (Yes / Updates needed)
  ☐ Success criteria definitions clear: (Yes / Unclear)
  
  Procedure Updates Needed:
    ___________________________________________________________________
    ___________________________________________________________________

FINDINGS & RECOMMENDATIONS:
  
  ✓ PASSED ITEMS:
    1. ___________________________________________________________________
    2. ___________________________________________________________________
    3. ___________________________________________________________________
  
  ⚠ ISSUES FOUND:
    1. ___________________________________________________________________
       Owner: ________________ Due Date: ________________
    2. ___________________________________________________________________
       Owner: ________________ Due Date: ________________
  
  🔧 IMPROVEMENTS FOR NEXT DRILL:
    1. ___________________________________________________________________
    2. ___________________________________________________________________
  
  📚 LESSONS LEARNED:
    ___________________________________________________________________
    ___________________________________________________________________

TEAM FEEDBACK:
  - Procedure clarity: (1-5 scale): _____
  - Team readiness: (1-5 scale): _____
  - Confidence in recovery: (1-5 scale): _____
  - Overall drill quality: (1-5 scale): _____
  
  Comments:
  ___________________________________________________________________
  ___________________________________________________________________

SIGN-OFF:
  Validation Completed By: ________________ Time: ________________
  Approved/Accepted By: ________________ Time: ________________
  
  Next Drill Scheduled: ________________
  Next Procedure Review: ________________
```

---

### MONTHLY DRILL RUNBOOKS

#### DRILL 1: DATABASE FAILOVER (Read Replica Promotion)

```
TEMPLATE: DRILL 1 - Failover to Read Replica
OBJECTIVE: Test automatic promotion of read replica to primary
DURATION: 20 minutes (5 min prep + 10 min failover + 5 min validation)
FREQUENCY: 1st Monday each month, 2 AM PT

TEAM ROLES & RESPONSIBILITIES:
  Lead (Database DBA): ______________ Phone: ______________
  Observer (Infrastructure): ______________ Phone: ______________
  Scribe/Communicator: ______________ Phone: ______________
  Time Keeper: ______________ Phone: ______________

STEP-BY-STEP RUNBOOK:

[PREPARATION PHASE - 5 minutes]

  T+0:00  Scribe: Post "DRILL 1 STARTING - DB Failover Test" in #incidents
  
  T+0:30  Lead: Verify baseline metrics
          $ mysql -u admin -p$DBPASS -e "SHOW SLAVE STATUS\G"
          Look for: Replication lag < 2 seconds ✓
          If lag > 5s: ABORT and investigate
  
  T+0:45  Lead: Confirm read replica is online
          $ mysql -h replica.internal -u admin -p$DBPASS -e "SELECT NOW();"
          Verify replica responds < 500ms ✓
  
  T+1:00  Lead: Take baseline binary log position
          $ mysql -u admin -p$DBPASS -e "SHOW MASTER STATUS\G"
          Record: Binlog: __________________ Position: __________________
  
  T+1:15  Lead: Confirm backup DSN uses read replica
          Verify app config still points to: primary.internal ✓
          (Failover will switch this automatically)
  
  T+1:30  Scribe: Post "PHASE 1 COMPLETE - Proceeding to failover"
          Log time & baseline metrics in checklist

[FAILOVER PHASE - 10 minutes]

  T+1:45  Time Keeper: Call out "5 minutes to failover"
  
  T+2:00  Lead: **EXECUTE FAILOVER** - Promote read replica
  
          Step 1: Stop replica SQL thread
          $ mysql -h replica.internal -u admin -p$DBPASS \
            -e "STOP SLAVE SQL_THREAD;"
          
          Step 2: Verify replica thread stopped
          $ mysql -h replica.internal -u admin -p$DBPASS \
            -e "SHOW SLAVE STATUS\G"
          Look for: Slave_SQL_Running: No ✓
          
          Step 3: Verify no pending relay logs
          $ mysql -h replica.internal -u admin -p$DBPASS \
            -e "SELECT MASTER_LOG_FILE, MASTER_LOG_POS FROM INFORMATION_SCHEMA.PROCESSLIST WHERE INFO LIKE '%BINLOG%';"
          Should be: (empty) ✓
          
          Step 4: Break replication
          $ mysql -h replica.internal -u admin -p$DBPASS \
            -e "RESET SLAVE;"
          Verify: Slave_IO_Running & Slave_SQL_Running = No ✓
          
  T+2:15  Lead: Configure new primary
          $ mysql -h replica.internal -u admin -p$DBPASS -e "SET GLOBAL READ_ONLY=0;"
          $ mysql -h replica.internal -u admin -p$DBPASS -e "SHOW GLOBAL VARIABLES LIKE 'READ_ONLY';"
          Look for: read_only: OFF ✓
  
  T+2:30  Lead: **DNS CUT-OVER** - Point DNS to new primary
          SSH to: dns-master.internal
          $ vi /etc/bind/db.yourdomain.internal
          
          Find line: primary.internal  IN  A  10.0.1.100
          Change to: primary.internal  IN  A  10.0.2.100 (replica IP)
          
          $ systemctl reload bind9
          Verify: $ nslookup primary.internal
          Confirm: 10.0.2.100 ✓
  
  T+2:45  Lead: Wait for DNS propagation
          $ for i in {1..10}; do nslookup primary.internal; sleep 2; done
          Verify all resolve to 10.0.2.100 ✓
  
  T+3:00  Lead: Test application connection to new primary
          $ mysql -h primary.internal -u appuser -p$APPPASS -e "SELECT NOW();"
          Should: Return timestamp from new primary ✓
  
  T+3:15  Scribe: Post "FAILOVER COMPLETE at T+3:15 - Validating services"

[VALIDATION PHASE - 5 minutes]

  T+3:15  Lead: Verify queries executing on new primary
          $ mysql -u admin -p$DBPASS -e "SHOW PROCESSLIST\G" | head -20
          Look for: Active queries from application ✓
  
  T+3:30  Observer: Check application logs for errors
          $ tail -100 /var/log/application/error.log
          Should show: No "connection lost" or "authentication" errors ✓
  
  T+3:45  Lead: Verify data consistency - spot check
          $ mysql -u admin -p$DBPASS -e "SELECT COUNT(*) FROM users;"
          Record: ________________ Compare with baseline
  
  T+4:00  Lead: Restore replication - old primary becomes new replica
          SSH to old-primary.internal
          $ mysql -u admin -p$DBPASS -e "CHANGE MASTER TO \
            MASTER_HOST='10.0.2.100', \
            MASTER_USER='replicator', \
            MASTER_PASSWORD='${REPL_PASS}', \
            MASTER_LOG_FILE='mysql-bin.000123', \
            MASTER_LOG_POS=123456;"
          
          $ mysql -u admin -p$DBPASS -e "START SLAVE;"
          $ mysql -u admin -p$DBPASS -e "SHOW SLAVE STATUS\G"
          Look for: Slave_IO_Running: Yes, Slave_SQL_Running: Yes ✓
  
  T+4:15  Lead: Monitor replication for 2 minutes
          $ watch -n 1 'mysql -u admin -p$DBPASS -e "SHOW SLAVE STATUS\G" | grep -E "Seconds_Behind_Master|Slave_IO_Running|Slave_SQL_Running"'
          Wait until: Seconds_Behind_Master: 0 or < 2 ✓
  
  T+4:30  Scribe: Post "✓ DRILL 1 COMPLETE - All validations passed"

SUCCESS CRITERIA (All must be ✓):
  ✓ Replication lag < 2 seconds at start
  ✓ Failover completed within 5 minutes
  ✓ Zero data loss (binlog position verified)
  ✓ Application reconnected automatically
  ✓ New queries executing on new primary
  ✓ Replication restored in < 10 minutes

TROUBLESHOOTING:

  PROBLEM: Failover exceeds 5 minutes
  CAUSE: DNS propagation delay, replica lag
  FIX: 
    1. Check replica lag: SHOW SLAVE STATUS
    2. If lag > 5s: ABORT drill, investigate async delay
    3. Restart iptables if DNS not resolving: systemctl restart networking
  
  PROBLEM: Application shows connection errors after failover
  CAUSE: DNS cache, old connection still open
  FIX:
    1. Verify DNS resolves to new IP: nslookup primary.internal
    2. Force app reconnection: restart application service
    3. Clear OS DNS cache: systemd-resolve --flush-caches
  
  PROBLEM: Replication won't restart
  CAUSE: Binlog position mismatch
  FIX:
    1. Get exact position from new primary: SHOW MASTER STATUS\G
    2. Manually set position: CHANGE MASTER TO MASTER_LOG_POS=xxxxx
    3. START SLAVE; SHOW SLAVE STATUS;

ROLLBACK PROCEDURE (if needed):
  1. Revert DNS back to original primary IP: 10.0.1.100
  2. Wait 5 minutes for DNS propagation
  3. Restart application to pick up new DNS
  4. Verify connections back to original primary
  5. Restart replication from scratch if needed
  Estimated time: 10 minutes

CONTACTS:
  Database Lead: ________________ Ext: ______ Cell: ______
  Infrastructure: ________________ Ext: ______ Cell: ______
  On-Call Manager: ________________ Ext: ______ Cell: ______
  
  Escalation Chain:
    1. Infrastructure Lead (5 min no response)
    2. Database Architect (10 min no response)
    3. VP Infrastructure (15 min no response)
```

---

#### DRILL 2: REGIONAL FAILOVER (Primary to DR)

```
TEMPLATE: DRILL 2 - Regional Failover to Disaster Recovery Site
OBJECTIVE: Test complete failover from primary US-EAST to backup US-WEST
DURATION: 45 minutes (10 min prep + 25 min failover + 10 min validation)
FREQUENCY: 2nd Monday each month, 2 AM PT

TEAM ROLES & RESPONSIBILITIES:
  Lead (Ops Manager): ______________ Phone: ______________
  Failover Expert (Primary DC): ______________ Phone: ______________
  Failover Expert (Backup DC): ______________ Phone: ______________
  Network Lead (Load Balancer): ______________ Phone: ______________
  Scribe/Communicator: ______________ Phone: ______________

STEP-BY-STEP RUNBOOK:

[PREPARATION PHASE - 10 minutes]

  T+0:00  Scribe: Post "DRILL 2 STARTING - Regional Failover" in #incidents
          Tag all team members
  
  T+0:30  Lead: Verify primary region health
          SSH to: primary-us-east-load-balancer
          $ curl -s http://health.internal/status | jq '.'
          Verify: All endpoints = "healthy" ✓
          
          Check: DNS currently points to: 10.0.1.5 (primary LB)
          $ dig primary.yourdomain.com +short
          Confirm: 10.0.1.5 ✓
  
  T+1:00  Network Lead: Verify backup region is online
          SSH to: backup-us-west-load-balancer
          $ curl -s http://health.internal/status | jq '.'
          Verify: All endpoints = "healthy" (but should have minimal traffic)
          Check traffic: should be 0-5% ✓
  
  T+1:30  Lead: Capture baseline metrics
          Primary US-EAST:
            Connections: ______ (target: 1,500)
            Throughput: ______ Mbps (target: 225 Mbps)
            Response time (p95): ______ ms
            Error rate: ______ %
            
          Backup US-WEST:
            Connections: ______ (target: 0)
            Throughput: ______ Mbps
  
  T+2:00  Lead: Verify cross-region replication is synced
          $ ssh replica-query-us-west
          $ mysql -e "SHOW SLAVE STATUS\G" | grep Seconds_Behind_Master
          Verify: Seconds_Behind_Master: 0 or < 5 seconds ✓
  
  T+2:30  Scribe: Post "PHASE 1 COMPLETE - All systems ready"
          Log metrics in DR drill log

[FAILOVER PHASE - 25 minutes]

  T+2:45  Time Keeper: "10 minutes to failover initiation"
  
  T+3:00  Lead: **INITIATE FAILOVER** - Begin traffic shift
  
          Step 1: Notify all teams
          $ slack-notify "#incidents" "DRILL 2: Initiating failover to US-WEST in 1 minute"
          
          Step 2: Gracefully drain primary region (reduce traffic)
          SSH to: primary-us-east-load-balancer
          $ /opt/loadbalancer/drain.sh --percentage 25
          (Sends 25% of new connections to backup)
          
          Wait 2 minutes for existing sessions to complete
          $ sleep 120
  
  T+3:15  Network Lead: Increase traffic shift
          $ /opt/loadbalancer/drain.sh --percentage 50
          Wait 2 minutes
  
  T+3:30  Network Lead: Move majority of traffic
          $ /opt/loadbalancer/drain.sh --percentage 75
          $ curl -s http://backup-us-west-load-balancer/status \
            | jq '.connections'
          Should show: Connections increasing ✓
  
  T+3:45  Network Lead: **CUT OVER DNS** - Switch to backup region
          SSH to: dns-master.internal
          $ vi /etc/bind/db.yourdomain.internal
          
          Current:
            primary.yourdomain.com  IN  A  10.0.1.5   (primary LB)
          
          Change to:
            primary.yourdomain.com  IN  A  10.0.3.5   (backup LB)
          
          $ systemctl reload bind9
          $ sleep 5
  
  T+4:00  Network Lead: Verify DNS cut-over
          $ for i in {1..5}; do dig primary.yourdomain.com +short; done
          Verify all resolve to: 10.0.3.5 (backup LB) ✓
  
  T+4:15  Network Lead: Move remaining traffic
          $ /opt/loadbalancer/drain.sh --percentage 100
          Verify backup region now serving all traffic
          
  T+4:30  Lead: Monitor backup region load
          SSH to: backup-us-west-monitoring
          $ watch -n 2 'curl -s http://health.internal/metrics | jq "{connections, throughput_mbps, error_rate}"'
          
          Target metrics for backup:
            Connections: 1,500 (up from 0) ✓
            Throughput: 225 Mbps ✓
            Error rate: < 1% ✓
  
  T+4:45  Scribe: Post "TRAFFIC FULLY SHIFTED to US-WEST at T+4:45"
  
  T+5:00  Lead: Verify cross-region database replication
          SSH to: replica-query-us-west
          $ mysql -e "SHOW SLAVE STATUS\G"
          Verify: Slave_IO_Running: Yes, Slave_SQL_Running: Yes ✓
          And: Seconds_Behind_Master: < 2 seconds ✓

[VALIDATION PHASE - 10 minutes]

  T+5:15  Lead: Test application functionality on backup region
          
          Test 1: User login
          $ curl -X POST http://primary.yourdomain.com/api/login \
            -d '{"user":"test","pass":"..."}' | jq '.status'
          Should return: "success" ✓
          
          Test 2: Core API calls
          $ curl http://primary.yourdomain.com/api/users | jq '.count'
          Should return: User count ✓
          
          Test 3: File operations
          $ curl http://primary.yourdomain.com/api/files/list | jq '.status'
          Should return: "success" ✓
  
  T+5:45  Observer: Verify zero connection drops
          SSH to: backup-us-west-load-balancer
          $ grep "connection reset" /var/log/haproxy/access.log | wc -l
          Should be: < 10 (normal network noise) ✓
  
  T+6:00  Lead: Failback procedure - Restore primary region
          
          Step 1: Restore primary region to full capacity
          SSH to: primary-us-east-load-balancer
          $ /opt/loadbalancer/drain.sh --percentage 0
          (Puts all connections back to primary)
          
          Step 2: Wait for replication catch-up
          SSH to: replica-query-us-east (standby during DR)
          $ mysql -e "SHOW SLAVE STATUS\G"
          Wait until: Seconds_Behind_Master: 0 ✓
  
  T+6:30  Network Lead: **CUT BACK TO PRIMARY** - Switch DNS
          SSH to: dns-master.internal
          $ vi /etc/bind/db.yourdomain.internal
          
          Revert to:
            primary.yourdomain.com  IN  A  10.0.1.5   (primary LB)
          
          $ systemctl reload bind9
          $ sleep 5
  
  T+6:45  Network Lead: Verify DNS back to primary
          $ for i in {1..5}; do dig primary.yourdomain.com +short; done
          Verify all resolve to: 10.0.1.5 ✓
  
  T+7:00  Lead: Monitor primary region for stability
          $ watch -n 2 'curl -s http://health.internal/metrics | jq "{connections, error_rate}"'
          Verify: Connections back to 1,500 within 2 minutes ✓
  
  T+7:15  Scribe: Post "✓ DRILL 2 COMPLETE - All systems back to normal"

SUCCESS CRITERIA (All must be ✓):
  ✓ Primary region healthy at start
  ✓ Backup region healthy at start
  ✓ Failover completed within 10 minutes
  ✓ All traffic shifted to backup with < 1% errors
  ✓ Application functionality verified
  ✓ Zero connection drops
  ✓ Failback to primary smooth
  ✓ Replication synced after failback

TROUBLESHOOTING:

  PROBLEM: Backup region shows errors during failover
  CAUSE: Insufficient capacity, stale cache, unsynced data
  FIX:
    1. Check backup region capacity: free disk, CPU, memory
    2. Clear application cache on backup: redis-cli FLUSHALL
    3. Verify database replication lag: SHOW SLAVE STATUS
    4. If lag > 10s: Abort drill and investigate
  
  PROBLEM: DNS doesn't update or still resolves to old IP
  CAUSE: TTL not expired, DNS cache, bind reload failed
  FIX:
    1. Manually flush DNS caches: systemd-resolve --flush-caches
    2. Verify bind9 is running: systemctl status bind9
    3. Check bind config syntax: named-checkconf /etc/bind/named.conf
    4. Force clients to reconnect: restart application
  
  PROBLEM: Failback causes errors/data loss
  CAUSE: Primary region not ready, replication lag
  FIX:
    1. Verify primary region fully synced: check replication lag
    2. Only failback if lag = 0
    3. Keep backup as primary longer if unsure
    4. Manual data consistency check before failback

ROLLBACK PROCEDURE (if needed):
  1. Revert DNS back to backup region: 10.0.3.5
  2. Drain primary region to 0 traffic: /opt/loadbalancer/drain.sh --percentage 100
  3. Keep backup as primary until primary fixed
  4. Only failback once primary verified healthy
  Estimated time: 15 minutes

CONTACTS:
  Ops Manager: ________________ Ext: ______ Cell: ______
  Primary DC Lead: ________________ Ext: ______ Cell: ______
  Backup DC Lead: ________________ Ext: ______ Cell: ______
  Network Lead: ________________ Ext: ______ Cell: ______
  On-Call Manager: ________________ Ext: ______ Cell: ______
  
  Escalation Chain:
    1. Lead Ops (5 min no response)
    2. Director Infrastructure (10 min)
    3. VP Infrastructure (15 min)
    4. CTO (20 min if still ongoing)
```

---

#### DRILL 3: COMPLETE DATA CENTER FAILURE

```
TEMPLATE: DRILL 3 - Complete Data Center Failure (Cold Start from Backup)
OBJECTIVE: Test full recovery from archival backup to new infrastructure
DURATION: 2-4 hours (sandbox environment)
FREQUENCY: 3rd Monday each month, 1 AM PT

TEAM ROLES & RESPONSIBILITIES:
  Lead (Disaster Recovery Officer): ______________ Phone: ______________
  Database Recovery: ______________ Phone: ______________
  Infrastructure Lead: ______________ Phone: ______________
  Application Verification: ______________ Phone: ______________
  Scribe/Communicator: ______________ Phone: ______________

PREREQUISITES:
  - Sandbox environment available & isolated from production
  - Cold backup archive accessible & verified
  - Restore scripts tested & ready
  - Adequate storage for full database restore

STEP-BY-STEP RUNBOOK:

[PHASE 1: BACKUP VERIFICATION & PREPARATION - 15 minutes]

  T+0:00  Scribe: Post "DRILL 3 STARTING - Cold Start DC Failure Recovery"
          Tag all DR team members
  
  T+0:30  Lead: Verify backup archive integrity
          SSH to: backup-storage.internal
          $ aws s3 ls s3://company-dr-backups/daily/ --recursive | tail -5
          
          Verify latest backup:
            Timestamp: ________________
            Size: ________________
            Status: Available ✓
  
  T+1:00  Database Recovery: Retrieve backup metadata
          $ aws s3 cp s3://company-dr-backups/daily/LATEST/manifest.json .
          $ cat manifest.json | jq '.'
          
          Verify:
            Backup Type: Full backup ✓
            Database: ________________
            Timestamp: ________________
            Size (GB): ________________
            Checksum verified: ✓
  
  T+1:30  Infrastructure Lead: Allocate sandbox resources
          
          Create sandbox database server:
          $ aws ec2 run-instances \
            --image-id ami-xxxxxxxx \
            --instance-type m5.2xlarge \
            --availability-zone us-east-1a \
            --security-group-ids sg-dr-sandbox \
            --tag-specifications 'ResourceType=instance,Tags=[{Key=Name,Value=DR-Sandbox-DB}]'
          
          Instance ID: ________________
          Wait for: "running" state (5 minutes)
  
  T+2:00  Infrastructure Lead: Provision storage
          
          Create EBS volume: 2TB (for database + logs)
          $ aws ec2 create-volume \
            --size 2000 \
            --availability-zone us-east-1a \
            --volume-type gp3
          
          Volume ID: ________________
          Attach to instance:
          $ aws ec2 attach-volume \
            --volume-id vol-xxxxxxxx \
            --instance-id i-xxxxxxxx \
            --device /dev/sdb
          
          SSH to instance and format:
          $ sudo mkfs -t ext4 /dev/nvme1n1
          $ sudo mkdir -p /mnt/restore
          $ sudo mount /dev/nvme1n1 /mnt/restore
  
  T+2:15  Scribe: Post "PHASE 1 COMPLETE - Sandbox ready for restore"

[PHASE 2: BACKUP RESTORE - 45 minutes to 2 hours]

  T+2:30  Database Recovery: **DOWNLOAD BACKUP**
          
          SSH to: dr-sandbox-db instance
          $ cd /mnt/restore
          $ aws s3 cp s3://company-dr-backups/daily/LATEST/database.sql.gz .
          
          Download progress:
          Estimated: 1-2 hours depending on backup size
          Monitor: $ watch -n 10 'du -sh /mnt/restore/database.sql.gz'
  
  T+3:00  Database Recovery: Verify backup integrity
          $ aws s3 cp s3://company-dr-backups/daily/LATEST/database.sql.gz.sha256sum .
          $ sha256sum -c database.sql.gz.sha256sum
          
          Should show: "OK" ✓
          If FAILED: Abort and investigate backup corruption
  
  T+3:30  Database Recovery: **START RESTORE**
          
          Decompress backup:
          $ gunzip -c database.sql.gz | pv -L 100M > database.sql
          (pv shows progress)
          
          Estimated time: 15-30 minutes
          
  T+4:00  Database Recovery: Initialize MySQL
          $ sudo systemctl start mysql
          $ mysql -u root << EOF
          CREATE USER 'restored'@'localhost' IDENTIFIED BY 'password123';
          GRANT ALL PRIVILEGES ON *.* TO 'restored'@'localhost';
          FLUSH PRIVILEGES;
          EOF
  
  T+4:30  Database Recovery: **IMPORT BACKUP DATA**
          
          $ mysql -u restored -p'password123' < database.sql
          
          This may take 1-2 hours for large backups
          Monitor progress:
          $ watch -n 30 'mysql -u restored -p"password123" -e "SHOW PROCESSLIST\G" | head -20'
  
  T+5:30  Database Recovery: Monitor restoration
          
          Every 30 minutes, check:
          $ mysql -u restored -p'password123' -e "SELECT COUNT(*) FROM users;"
          $ mysql -u restored -p'password123' -e "SELECT COUNT(*) FROM transactions;"
          $ mysql -u restored -p'password123' -e "SELECT COUNT(*) FROM products;"
          
          Log counts:
          Users: ________________
          Transactions: ________________
          Products: ________________
  
  T+6:30  Database Recovery: Restoration complete
          
          Verify last transaction:
          $ mysql -u restored -p'password123' -e "SHOW MASTER STATUS\G"
          
          Last restore:
          Binlog: ________________
          Position: ________________
          Timestamp: ________________

[PHASE 3: DATA INTEGRITY VALIDATION - 20 minutes]

  T+7:00  Database Recovery: Spot-check data integrity
          
          Test 1: Count totals
          $ mysql -u restored -p'password123' << EOF
          SELECT 'Users' as table_name, COUNT(*) as row_count FROM users
          UNION
          SELECT 'Transactions', COUNT(*) FROM transactions
          UNION
          SELECT 'Products', COUNT(*) FROM products;
          EOF
          
          Compare with production baseline:
          Users: Expected ______ Got ______
          Transactions: Expected ______ Got ______
          Products: Expected ______ Got ______
  
          Test 2: Sample data validation
          $ mysql -u restored -p'password123' -e "SELECT * FROM users LIMIT 10;"
          Verify: User data looks correct ✓
          
          Test 3: Referential integrity
          $ mysql -u restored -p'password123' << EOF
          SELECT COUNT(*) FROM transactions t
          WHERE NOT EXISTS (SELECT 1 FROM users WHERE id = t.user_id);
          EOF
          Should return: 0 (no orphaned records) ✓
  
  T+7:15  Database Recovery: Verify backup age
          $ mysql -u restored -p'password123' \
            -e "SELECT MAX(created_at) as latest_data FROM transactions;"
          
          Latest data timestamp: ________________
          Expected: Within 24 hours of drill start ✓

[PHASE 4: APPLICATION RECOVERY - 20 minutes]

  T+7:30  Infrastructure Lead: Provision web servers
          
          $ aws ec2 run-instances \
            --image-id ami-xxxxxxxx \
            --count 2 \
            --instance-type t3.large \
            --security-group-ids sg-dr-sandbox
          
          Instance IDs: ________________, ________________
  
  T+8:00  Application Verification: Deploy application
          
          SSH to: dr-sandbox-web-1
          $ git clone https://github.com/company/application.git
          $ cd application
          $ ./deploy.sh --config dr-sandbox --db-host 10.0.5.100
          
          Verify deployment:
          $ systemctl status application
          $ curl http://localhost:8080/health
          Should return: "OK" ✓
  
  T+8:15  Application Verification: Configure DNS for sandbox
          
          Update /etc/hosts on sandbox:
          10.0.5.100   dr-database.test
          10.0.5.101   dr-app-1.test
          10.0.5.102   dr-app-2.test

[PHASE 5: FUNCTIONAL VALIDATION - 15 minutes]

  T+8:30  Application Verification: Test core functionality
          
          Test 1: User authentication
          $ curl -X POST http://dr-app-1.test:8080/api/login \
            -H "Content-Type: application/json" \
            -d '{"email":"test@example.com","password":"test123"}'
          Should return: JWT token ✓
          
          Test 2: Query data
          $ curl http://dr-app-1.test:8080/api/users | jq '.count'
          Should return: Same count as production ✓
          
          Test 3: Create transaction
          $ curl -X POST http://dr-app-1.test:8080/api/transactions \
            -H "Authorization: Bearer $TOKEN" \
            -d '{"amount":100,"description":"test"}'
          Should return: "success" ✓
  
  T+8:45  Application Verification: Verify no data loss
          
          $ curl http://dr-app-1.test:8080/api/transactions/count | jq '.total'
          Compare with production: Expected ______ Got ______
  
  T+9:00  Scribe: Post "✓ DRILL 3 COMPLETE - Full recovery verified"

SUCCESS CRITERIA (All must be ✓):
  ✓ Backup archive accessible & integrity verified
  ✓ Backup restored to sandbox within 2-4 hours
  ✓ Zero data loss (all records present)
  ✓ Data integrity verified (no corruption)
  ✓ Application deployed successfully
  ✓ All core functionality working
  ✓ Zero connection/authentication errors

RECOVERY TIME ANALYSIS:
  Phase 1 (Prep): ______ minutes
  Phase 2 (Restore): ______ minutes (actual vs estimated)
  Phase 3 (Validation): ______ minutes
  Phase 4 (Application): ______ minutes
  Phase 5 (Testing): ______ minutes
  
  Total: ______ minutes (target: < 240 minutes)

TROUBLESHOOTING:

  PROBLEM: Backup archive corrupted or missing
  CAUSE: Storage failure, incomplete backup
  FIX:
    1. Try alternate backup location
    2. Check backup logs for errors: S3 upload log
    3. Restore from previous day if needed
    4. Alert ops team to backup system failure
  
  PROBLEM: Restore takes > 2 hours
  CAUSE: Large database, slow I/O, network bottleneck
  FIX:
    1. Increase instance type to larger compute
    2. Use faster storage (NVMe SSD)
    3. Increase network bandwidth
    4. Parallel restore if database supports it
  
  PROBLEM: Data integrity check fails
  CAUSE: Backup corruption, incomplete transfer
  FIX:
    1. Abort restore, delete corrupted data
    2. Download backup again with checksum verification
    3. Try older backup if current one corrupted
    4. Investigate storage system

CLEANUP:
  After validation complete:
  $ aws ec2 terminate-instances --instance-ids i-xxxxxxxx i-yyyyyyyy
  $ aws ec2 delete-volume --volume-id vol-xxxxxxxx

CONTACTS:
  DR Officer: ________________ Ext: ______ Cell: ______
  Database Expert: ________________ Ext: ______ Cell: ______
  Infrastructure Lead: ________________ Ext: ______ Cell: ______
  
  Escalation:
    1. DR Officer (immediate)
    2. Director Operations (15 min)
    3. VP Infrastructure (30 min)
```

---

#### DRILL 4: NETWORK FAILURE (ISP/WAN Link Down)

```
TEMPLATE: DRILL 4 - Network Failover (Backup ISP/WAN Link)
OBJECTIVE: Test failover when primary WAN link to ISP fails
DURATION: 15 minutes (5 min setup + 5 min failover + 5 min validation)
FREQUENCY: 4th Monday each month, 2 AM PT

TEAM ROLES & RESPONSIBILITIES:
  Lead (Network Engineer): ______________ Phone: ______________
  Load Balancer Expert: ______________ Phone: ______________
  Monitoring Lead: ______________ Phone: ______________
  Application Observer: ______________ Phone: ______________
  Scribe: ______________ Phone: ______________

STEP-BY-STEP RUNBOOK:

[PREPARATION PHASE - 5 minutes]

  T+0:00  Scribe: Post "DRILL 4 STARTING - Network Failover Test"
  
  T+0:30  Lead: Verify primary ISP circuit health
          SSH to: router-primary.internal
          $ show interfaces gigabit 0/0 | include BW|CRC|drops
          
          Verify:
          - Input/output rate: Normal ✓
          - CRC errors: 0 ✓
          - Dropped packets: 0 ✓
          - Interface: UP ✓
  
  T+1:00  Lead: Verify backup ISP circuit online
          SSH to: router-primary.internal
          $ show interfaces gigabit 0/1 | include status|description
          
          Verify: Interface UP (but admin down or no traffic) ✓
          Description: "Backup ISP - Verizon"
  
  T+1:30  Lead: Capture baseline routing
          $ show ip route summary
          $ show ip bgp summary | include "Neighbor|State"
          
          Record:
          BGP Session with Primary ISP (AS 12345): ______ (should be Up)
          BGP Session with Backup ISP (AS 54321): ______ (may be Up with lower priority)
  
  T+2:00  Monitoring Lead: Baseline metrics
          $ curl http://monitoring.internal/api/metrics | jq '.network'
          
          Primary ISP:
          - Throughput: ______ Mbps
          - Latency: ______ ms
          - Packet loss: ______ %
          
          Backup ISP:
          - Throughput: ______ Mbps (expect: minimal)
          - Latency: ______ ms
  
  T+2:30  Scribe: Post "PHASE 1 COMPLETE - Network healthy"

[FAILOVER PHASE - 5 minutes]

  T+2:45  Time Keeper: "2 minutes to failover"
  
  T+3:00  Lead: **SIMULATE PRIMARY ISP FAILURE**
          
          SSH to: router-primary.internal
          
          Option 1: Administratively shut down interface
          $ configure terminal
          $ interface GigabitEthernet 0/0
          $ shutdown
          $ end
          $ write memory
          
          Verify disabled:
          $ show interface gigabit 0/0 | include Protocol
          Should show: "Protocol is down" ✓
  
  T+3:15  Lead: Monitor failover decision
          $ show ip bgp summary | include "Neighbor|State"
          
          Wait for BGP to detect failure (< 30 seconds):
          Primary ISP state: Idle/Connect (down) ✓
          Backup ISP state: Established (should be Up) ✓
  
  T+3:30  Lead: Verify routing changed
          $ show ip route | grep 0.0.0.0
          
          Should now show:
          Default route via: Backup ISP gateway (10.254.1.1)
          Next hop: via backup ISP ✓
  
  T+3:45  Monitoring Lead: Check application connectivity
          
          From external internet:
          $ curl -I http://www.yourcompany.com
          Should return: "HTTP/1.1 200 OK" ✓
          
          Latency should be: ______ ms (may be slightly higher than primary)

[VALIDATION PHASE - 5 minutes]

  T+4:00  Application Observer: Verify user connectivity
          
          Test 1: SSH to production server
          $ ssh ubuntu@app-server-prod
          Connection: (Success / Timeout)
          If timeout: Connection is still routed through failed ISP
  
          Test 2: API connectivity from backup ISP
          $ curl http://api.internal/health | jq '.status'
          Should return: "healthy" ✓
  
          Test 3: Check application logs
          $ tail -20 /var/log/application/error.log
          Should show: No "connection refused" or "timeout" errors ✓
  
  T+4:30  Lead: Monitor backup ISP traffic
          $ watch -n 2 'show interfaces gigabit 0/1 | include "output rate|input rate"'
          
          Verify:
          - Input rate: > 500 Mbps ✓
          - Output rate: > 500 Mbps ✓
          - No CRC errors ✓
  
  T+4:45  Lead: **RESTORE PRIMARY ISP** - Failback procedure
          
          SSH to: router-primary.internal
          $ configure terminal
          $ interface GigabitEthernet 0/0
          $ no shutdown
          $ end
          $ write memory
          
          Verify interface up:
          $ show interface gigabit 0/0 | include Protocol
          Should show: "Protocol is up" ✓
  
  T+5:00  Lead: Monitor BGP re-convergence
          $ watch -n 2 'show ip bgp summary | include "Neighbor|State"'
          
          Wait for (< 60 seconds):
          Primary ISP state: Established ✓
          
          Then BGP should prefer primary (higher priority):
          $ show ip route | grep 0.0.0.0
          Should now show: "via primary ISP gateway (10.254.0.1)" ✓
  
  T+5:15  Monitoring Lead: Verify traffic shifted back
          $ show interfaces gigabit 0/0 | include "output rate"
          
          Should show:
          - Throughput on primary ISP: > 500 Mbps ✓
          - Throughput on backup ISP: < 50 Mbps (or 0) ✓
  
  T+5:30  Scribe: Post "✓ DRILL 4 COMPLETE - Network failover successful"

SUCCESS CRITERIA (All must be ✓):
  ✓ Primary ISP failure detected within 30 seconds
  ✓ BGP converged to backup ISP within 1 minute
  ✓ Routing table updated to use backup ISP
  ✓ Applications remained accessible (no timeout)
  ✓ No persistent errors in logs
  ✓ Failback to primary smooth
  ✓ Traffic re-shifted to primary within 2 minutes

TROUBLESHOOTING:

  PROBLEM: Failover takes > 2 minutes
  CAUSE: BGP convergence slow, keepalive timer misconfigured
  FIX:
    1. Check BGP keepalive timer: show ip bgp neighbor
    2. BGP deadtimer should be 3-4× keepalive
    3. Reduce timers in test for faster convergence
    4. BGP should detect within 30 seconds: 3 × (keepalive 10sec)
  
  PROBLEM: Application shows errors during failover
  CAUSE: Connections dropped, TCP reset
  FIX:
    1. This is expected - connections reset on ISP change
    2. Verify application reconnects automatically
    3. Check application timeout/retry logic
    4. May need to restart app if it doesn't retry
  
  PROBLEM: Backup ISP not taking traffic
  CAUSE: BGP metrics wrong, backup ISP not advertised
  FIX:
    1. Check BGP AS paths: show ip bgp summary
    2. Verify backup ISP is peered: show bgp neighbor
    3. Verify default route advertised from backup
    4. Check access lists aren't blocking backup ISP traffic

CONTACTS:
  Network Lead: ________________ Ext: ______ Cell: ______
  ISP Primary Contact: ________________ Ext: ______ Cell: ______
  ISP Backup Contact: ________________ Ext: ______ Cell: ______
  On-Call Network: ________________ Ext: ______ Cell: ______
  
  ISP Support (if needed):
    Primary ISP: 1-800-XXX-XXXX | Support#: ________________
    Backup ISP: 1-800-YYY-YYYY | Support#: ________________
```

---

### ANNUAL COMPREHENSIVE DISASTER RECOVERY TEST

#### ANNUAL COMPREHENSIVE TEST PLAN

```
TEMPLATE: Annual Comprehensive Disaster Recovery Exercise
OBJECTIVE: Full recovery to alternate location, multi-day operation simulation
DURATION: 3-5 days (depends on complexity)
FREQUENCY: Once per year (recommend: October)
SCOPE: Complete infrastructure failover, data restoration, operations simulation

PROJECT: ________________  FISCAL YEAR: ____  DRILL DATE: ________________

EXECUTIVE STAKEHOLDERS:
  Executive Sponsor (CTO/VP): ________________ Phone: ______________
  Ops Director: ________________ Phone: ______________
  Finance Lead (cost tracking): ________________ Phone: ______________
  Communications/PR: ________________ Phone: ______________

TECHNICAL LEADS:
  Disaster Recovery Officer: ________________ Phone: ______________
  Infrastructure Lead: ________________ Phone: ______________
  Database Architect: ________________ Phone: ______________
  Application Lead: ________________ Phone: ______________
  Security Lead: ________________ Phone: ______________
  Network Lead: ________________ Phone: ______________

---

## DAY 1: PREPARATION & PLANNING (8 hours)

### MORNING SESSION (9 AM - 12 PM)

  09:00  Executive Kickoff Meeting (All stakeholders)
         - Review annual DR objectives
         - Explain test scope & timeline
         - Discuss acceptable production impact
         - Q&A from stakeholders
         Duration: 30 minutes
  
  09:30  Logistics Briefing
         - War room location & supplies
         - Communication channels (Slack, phone, email)
         - Daily standups (8 AM & 5 PM)
         - Decision escalation procedures
         Duration: 20 minutes
  
  10:00  BREAK
  
  10:15  Technical Deep-Dive Planning
         - Review current infrastructure topology
         - Confirm backup locations & accessibility
         - Verify team roles & responsibilities
         - Review critical dependencies
         Deliverable: Signed-off technical plan
         Duration: 60 minutes
  
  11:15  Documentation Walkthrough
         - Review runbooks for each component
         - Identify any gaps or outdated procedures
         - Assign documentation owners
         Deliverable: Documentation checklist
         Duration: 45 minutes

### AFTERNOON SESSION (1 PM - 5 PM)

  13:00  Backup Verification Sprint
         - Database backups: Verify integrity & accessibility
         - Application code: Latest version available
         - Configuration files: Latest documented
         - Certificates & keys: Accessible & valid
         Duration: 90 minutes
         Deliverable: Backup verification checklist
  
  14:30  BREAK
  
  14:45  Resource Provisioning
         - Allocate disaster recovery site resources
         - Provision virtual machines / cloud instances
         - Configure networking & routing
         - Set up monitoring & logging
         Duration: 90 minutes
         Deliverable: DR site fully provisioned
  
  16:15  Pre-Test Validation
         - Confirm all systems ready
         - Review procedures one final time
         - Team goes through runbooks mentally
         - Identify any last-minute issues
         Duration: 45 minutes
  
  17:00  END OF DAY 1 - Evening Standup
         - Summary of day's achievements
         - Any blockers or concerns
         - Tomorrow's starting time (typically 7 AM)

---

## DAY 2: DATABASE RECOVERY (12 hours) - 7 AM to 7 PM

### MORNING SESSION (7 AM - 12 PM)

  07:00  Team Standup
         - Today's objective: Full database recovery
         - Critical success criteria
         - Contingency plans
         Duration: 15 minutes
  
  07:15  **DATABASE RECOVERY BEGINS**
  
         Step 1: Retrieve Backup Archive (30 minutes)
         ├─ Database Recovery Lead: Locate latest full backup
         ├─ Verify backup integrity: checksums match
         ├─ Begin download to DR site
         └─ Monitor network bandwidth
         
         Step 2: Provision Database Infrastructure (60 minutes)
         ├─ Allocate storage at DR site (2× database size)
         ├─ Configure RAID and performance settings
         ├─ Install database software (MySQL/PostgreSQL)
         ├─ Configure database parameters
         └─ Setup user accounts & permissions
         
         Step 3: Restore from Backup (variable: 1-4 hours)
         ├─ Begin restoration process
         ├─ Monitor restoration progress every 15 minutes
         ├─ Record ETA for completion
         └─ Have coffee / monitor for errors
  
  10:00  BREAK (30 minutes)
  
  10:30  Database Restoration - Continued Monitoring
         - Continue restoration
         - Monitor CPU, disk I/O, memory
         - If restoration stalls > 10 minutes: Troubleshoot
         - Log all metrics hourly
  
  12:00  Restoration Status Update
         - Database Recovery Lead: Report current progress
         - ETA for completion
         - Any issues encountered
         - Continue into afternoon if needed

### AFTERNOON SESSION (1 PM - 7 PM)

  13:00  Continue Database Restoration (if still in progress)
         - Continue monitoring
         - Verify data integrity checks
         - Prepare application servers while waiting
  
  [When Database Restoration Complete]
  
  TBD:00  Data Integrity Validation (60 minutes)
         ├─ SQL queries verify record counts
         ├─ Spot check random data samples
         ├─ Verify referential integrity
         ├─ Check for corruption
         └─ Document findings
  
  TBD:00  Replication Setup (if applicable) (30 minutes)
         ├─ Set up replication from DR primary to other replicas
         ├─ Verify replication lag < 2 seconds
         ├─ Monitor for consistency issues
         └─ Prepare for application connection
  
  TBD:00  Database Handoff to Application Team
         ├─ Confirm all data present & accessible
         ├─ Provide connection details to app team
         ├─ Database team transitions to monitoring only
         └─ Application team begins setup
  
  19:00  END OF DAY 2 - Evening Standup
         - Database recovery: COMPLETE ✓ (or status)
         - Any issues for Day 3
         - Day 3 preparation

---

## DAY 3: APPLICATION & SERVICES RECOVERY (12 hours) - 7 AM to 7 PM

### MORNING SESSION (7 AM - 12 PM)

  07:00  Team Standup
         - Today's objective: Deploy applications
         - Application dependencies (DB, cache, queues)
         - Load balancer configuration
         Duration: 15 minutes
  
  07:15  **APPLICATION DEPLOYMENT BEGINS**
  
         Step 1: Prepare Application Servers (60 minutes)
         ├─ Deploy application code (git clone / package install)
         ├─ Install runtime (JVM, Python, Node.js, etc.)
         ├─ Install dependencies / libraries
         ├─ Deploy configuration files
         └─ Configure logging & monitoring
         
         Step 2: Configure Application (90 minutes)
         ├─ Database connection strings → DR database IP
         ├─ Cache/Redis connection strings → DR redis
         ├─ Message queue connections → DR queue servers
         ├─ External service integrations (Stripe, Auth0, etc.)
         ├─ API keys & secrets (from secure vault)
         └─ Feature flags (disable non-critical features if needed)
         
         Step 3: Start Services (30 minutes)
         ├─ Start application services
         ├─ Monitor startup logs for errors
         ├─ Verify services responding on correct ports
         ├─ Check health endpoints
         └─ Confirm no crash/restart loops
  
  10:00  BREAK (30 minutes)
  
  10:30  Application Health Checks (60 minutes)
         ├─ Health endpoint responds: /health → "OK"
         ├─ Readiness check: Can connect to database
         ├─ Liveness check: Responding to requests
         ├─ Spot-check core functionality
         └─ No errors in application logs
  
  11:30  Load Balancer Configuration (30 minutes)
         ├─ Configure load balancer (HAProxy, F5, etc.)
         ├─ Point to new application servers
         ├─ Set up health checks
         ├─ Configure sticky sessions if needed
         └─ Verify traffic distribution

### AFTERNOON SESSION (1 PM - 7 PM)

  13:00  **DNS CUT-OVER** - Point to DR Site
         ├─ Update DNS records to point to DR load balancer
         ├─ Monitor DNS propagation (5-30 min)
         ├─ Verify globally resolves to DR site
         └─ Begin directing limited test traffic
  
  13:30  Test Traffic Phase 1 (Canary) - 5% of Users
         ├─ Configure load balancer: 95% primary, 5% DR
         ├─ Monitor error rates on DR site
         ├─ Monitor response times
         ├─ Check application logs for errors
         ├─ Allow 15 minutes of observation
         └─ If errors < 0.1%: Proceed to next phase
  
  14:00  Test Traffic Phase 2 (25% of Users)
         ├─ Increase to 25% traffic to DR site
         ├─ Monitor for 15 minutes
         ├─ Verify no errors or slowness
         ├─ If successful: Proceed
         └─ If issues: Revert to 5% and troubleshoot
  
  14:30  BREAK (30 minutes)
  
  15:00  Test Traffic Phase 3 (50% of Users)
         ├─ Shift 50% of traffic to DR
         ├─ Monitor for 30 minutes
         ├─ Full production load verification
         ├─ Database query performance check
         └─ User reports / feedback collection
  
  15:45  Full Production Traffic (100% to DR)
         ├─ All traffic now on DR site
         ├─ Primary site is now in standby
         ├─ Continue monitoring for 2+ hours
         ├─ Document any issues
         └─ Celebrate: DR recovery complete! 🎉
  
  18:00  Service Verification (60 minutes)
         ├─ All users able to login
         ├─ Core features working (file download, API calls)
         ├─ Reports/analytics accessible
         ├─ No new errors in logs
         ├─ Performance metrics stable
         └─ Customer-facing metrics: Response time, error rate
  
  19:00  END OF DAY 3 - Evening Standup
         - Full recovery to DR: COMPLETE ✓
         - Day 4 plan: Extended operations & failure scenarios

---

## DAY 4: MULTI-DAY OPERATIONS SIMULATION (12 hours)

### MORNING SESSION (7 AM - 12 PM)

  OBJECTIVE: Simulate operating from DR site for extended period
  
  07:00  Team Standup & Shift 1 Briefing
         - Continue normal operations from DR site
         - Today's scope: Extended operation + failure scenarios
         - Shift 1 (7 AM-3 PM) & Shift 2 (3 PM-11 PM) assignments
  
  07:15  **INJECT FAILURE SCENARIOS**
  
         Scenario 1: One Web Server Failure (30 minutes)
         ├─ Take one app server offline
         ├─ Confirm load balancer detected failure
         ├─ Verify traffic rerouted to remaining servers
         ├─ Application remains responsive
         └─ Bring server back online
  
         Scenario 2: Database Read Replica Failure (30 minutes)
         ├─ Fail replica server
         ├─ Confirm connection pooling detects failure
         ├─ Verify app continues with single server
         ├─ Monitor for performance degradation
         └─ Restore replica
  
         Scenario 3: Cache/Redis Server Failure (30 minutes)
         ├─ Take Redis offline
         ├─ Confirm cache-miss handling works
         ├─ Verify app doesn't crash (graceful degradation)
         ├─ Monitor query latency increase
         └─ Restore Redis
  
  10:00  BREAK (30 minutes)
  
  10:30  Customer Usage Simulation (90 minutes)
         ├─ Load test with realistic traffic patterns
         ├─ 50% of peak concurrent users
         ├─ Mix of read and write operations
         ├─ Monitor response times & error rates
         ├─ Verify system stable under load
         └─ Document performance metrics

### AFTERNOON SESSION (1 PM - 7 PM) - SHIFT HANDOFF

  13:00  Shift 1 → Shift 2 Handoff (15 minutes)
         ├─ Shift 1 lead: Brief Shift 2 on status
         ├─ Any issues encountered
         ├─ Continuing from: DR fully operational
         ├─ Shift 2 responsible for evening/night monitoring
         └─ Handoff sign-off: "Shift 2 assumes responsibility"
  
  13:15  Shift 2: Extended Monitoring Period (10+ hours)
         ├─ Continue normal operations from DR
         ├─ Run automated regression tests
         ├─ Monitor all systems every 30 minutes
         ├─ Log any issues or slowness
         └─ Document lessons learned
  
  [Throughout afternoon & evening]
  
         Scenario 4: Network Latency (60 minutes)
         ├─ Inject 500ms latency between services
         ├─ Monitor app response times
         ├─ Verify graceful timeout handling
         ├─ Confirm no connection drops
         └─ Remove latency
  
         Scenario 5: Database Replication Lag (30 minutes)
         ├─ Artificially lag database replication
         ├─ Verify app detects stale data
         ├─ Confirm writes still succeed to primary
         ├─ Verify reads degrade gracefully
         └─ Restore replication
  
  19:00  Shift 2 Evening Status Report
         - All systems stable
         - No critical issues
         - Ready for Day 5

---

## DAY 5: FAILBACK & WRAP-UP (8 hours)

### MORNING SESSION (7 AM - 12 PM)

  07:00  Team Standup
         - Today's objective: Failback to primary + wrap-up
         - Verify primary site ready
         - Coordinate failback
  
  07:15  Prepare Primary Site for Failback (60 minutes)
         ├─ Primary infrastructure verified online
         ├─ Database synchronized with DR (< 1 second lag)
         ├─ All services ready to receive traffic
         ├─ Health checks green
         └─ Load balancer configured
  
  08:15  **BEGIN FAILBACK TO PRIMARY**
  
         Phased Traffic Shift (90 minutes total):
         ├─ T+0:   Shift 5% to primary
         ├─ T+15:  Monitor for errors (should be none)
         ├─ T+15:  Shift 25% to primary
         ├─ T+30:  Shift 50% to primary
         ├─ T+45:  Shift 75% to primary
         ├─ T+60:  Shift 100% to primary
         └─ T+90:  All traffic back to primary
  
  09:45  Verify Primary Stability (30 minutes)
         ├─ All users back on primary
         ├─ No errors or slowness
         ├─ Response times normal
         ├─ Database replication to DR healthy
         └─ Primary is now production again
  
  10:15  DR Site Shutdown & Cleanup (45 minutes)
         ├─ Stop application services on DR
         ├─ Stop database on DR
         ├─ Shut down virtual machines
         ├─ Release compute resources
         ├─ Archive logs from DR recovery
         └─ Decommission temporary setup

### AFTERNOON SESSION (1 PM - 5 PM)

  13:00  Post-Exercise Documentation (120 minutes)
         ├─ Database Recovery Lead: Document findings
         ├─ App Lead: Document deployment issues
         ├─ Ops Lead: Document operational issues
         ├─ Each team completes lessons-learned form
         └─ Central documentation: Consolidated report
  
  15:00  Lessons Learned Workshop (60 minutes)
         ├─ What went well?
         ├─ What didn't go as planned?
         ├─ What procedures need updating?
         ├─ What training is needed?
         └─ Assign action items for next 30 days
  
  16:00  Executive Debrief (45 minutes)
         ├─ CTO/VP receives briefing
         ├─ Key metrics: RTO, RPO achieved
         ├─ Cost of exercise
         ├─ Top 3 issues found & remediation plan
         ├─ Confidence level in DR capabilities
         └─ Recommendations for next year
  
  16:45  Team Celebration & Thanks (15 minutes)
         - Thank all participants
         - Recognize outstanding contributions
         - Preview of upcoming fixes
```

---

#### MULTI-DAY OPERATIONS HANDOFF PROCEDURES

```
TEMPLATE: Shift Handoff Procedures (DR Exercise)
OBJECTIVE: Ensure continuity of operations during multi-day exercise

HANDOFF OCCURS: Every 8-12 hours (Day 2 evening, Day 3 evening, Day 4 evening)

---

## SHIFT START (Incoming Shift - 15 min before shift)

INCOMING SHIFT LEAD CHECKLIST:
  ☐ Arrive 15 minutes early
  ☐ Read previous shift's notes in shared log
  ☐ Check #incidents Slack channel for recent issues
  ☐ Verify all systems still operational
  ☐ Note any ongoing monitoring tasks
  ☐ Have pens, notepaper, checklist ready
  ☐ Confirm all team members present

---

## HANDOFF MEETING (At shift change)

MEETING DURATION: 15 minutes

ATTENDEES:
  - Outgoing Shift Lead
  - Incoming Shift Lead
  - 1-2 Key personnel from each shift (database, app, ops)
  - Scribe

AGENDA:

  1. CURRENT STATUS (3 minutes)
     
     Outgoing Lead:
     "We're currently [description of current state]
     
     Last action taken: [action] at [time]
     Result: [success/issue]
     
     All systems: [green/yellow/red]
     "
     
     Status Board to Review:
     ├─ Database: [Online / Operational / Read lag: X sec]
     ├─ Application servers: [# operational / # failed]
     ├─ Load balancer: [distributing traffic normally]
     ├─ Cache/Redis: [Online]
     ├─ Message queues: [Online]
     └─ Monitoring: [All alerts green]
  
  2. ISSUES & BLOCKERS (3 minutes)
     
     Outgoing Lead:
     "Issues we encountered today:
     
     [Issue 1]: [Description]
       Status: [Resolved / Ongoing / Monitoring]
       Incoming team action: [Watch for this / If occurs, do this]
     
     [Issue 2]: [Description]
       Status: [Resolved / Ongoing / Monitoring]
       Incoming team action: [Watch for this / If occurs, do this]
     
     No critical issues preventing handoff: [Yes / No]
     "
  
  3. SCHEDULED TASKS (3 minutes)
     
     Outgoing Lead:
     "Scheduled for incoming shift:
     
     Time: HH:MM  Task: [Description]  Owner: [Name]
     Time: HH:MM  Task: [Description]  Owner: [Name]
     Time: HH:MM  Task: [Description]  Owner: [Name]
     "
  
  4. ESCALATION CONTACTS (2 minutes)
     
     Outgoing Lead provides:
     - Current escalation status (if any)
     - On-call contacts for night shift
     - Any known issues that may need escalation
     - War room phone number & dial-in code
  
  5. QUESTIONS & SIGN-OFF (2 minutes)
     
     Incoming Lead:
     "Any questions before we take over?"
     [Address questions]
     
     "Incoming shift: Ready to assume responsibility?"
     Incoming: "Yes, Shift 2 assumes responsibility at [time]"
     
     Outgoing: "Shift 1 release responsibility at [time]"
     
     Scribe: Document handoff time & sign-off

---

## HANDOFF LOG TEMPLATE

SHIFT: 1 (Day/Night) | Shift Duration: _____________ to _____________

INCOMING SHIFT LEAD: ________________ | OUTGOING SHIFT LEAD: ________________

HANDOFF TIME: ________________ | SCRIBE: ________________

### CURRENT STATUS AT HANDOFF:

```
System Status:
  Database:
    ├─ Primary: [Online/Offline]
    ├─ Replicas: [Number operational]
    ├─ Replication lag: ______ seconds
    ├─ Queries/sec: ______
    └─ Last backup: [date/time]
  
  Applications:
    ├─ App Server 1: [Online/Offline]
    ├─ App Server 2: [Online/Offline]
    ├─ App Server 3: [Online/Offline]
    ├─ Current connections: ______
    └─ Error rate: ______%
  
  Services:
    ├─ Cache (Redis): [Online/Offline]
    ├─ Message Queue: [Online/Offline]
    ├─ Load Balancer: [Active/Standby]
    └─ DNS: [Responding normally]
  
  Network:
    ├─ Primary WAN: [Operational]
    ├─ Backup WAN: [Standby/In use]
    └─ Replication link: [< 50ms latency]
```

### ISSUES ENCOUNTERED THIS SHIFT:

```
Issue 1:
  Description: _________________________________________________________________
  Severity: (Low / Medium / High / Critical)
  Status: (Resolved / In Progress / Watching)
  Mitigation: _________________________________________________________________
  Incoming team action: _________________________________________________________________

Issue 2:
  Description: _________________________________________________________________
  Severity: (Low / Medium / High / Critical)
  Status: (Resolved / In Progress / Watching)
  Mitigation: _________________________________________________________________
  Incoming team action: _________________________________________________________________

Issue 3:
  Description: _________________________________________________________________
  Severity: (Low / Medium / High / Critical)
  Status: (Resolved / In Progress / Watching)
  Mitigation: _________________________________________________________________
  Incoming team action: _________________________________________________________________
```

### SCHEDULED TASKS FOR INCOMING SHIFT:

```
Time: ______ | Task: ________________ | Owner: ________________ | Status: ( ) Complete
Time: ______ | Task: ________________ | Owner: ________________ | Status: ( ) Complete
Time: ______ | Task: ________________ | Owner: ________________ | Status: ( ) Complete
```

### ESCALATION STATUS:

```
Current Escalation Level: (None / Level 1 / Level 2 / Level 3)

If escalated:
  Initial Issue: _________________________________________________________________
  Escalation time: ________________
  Current status: _________________________________________________________________
  On-Call Contact: ________________ Phone: ____________________
  War Room: (Active / Standby)
```

### SIGN-OFF:

```
Outgoing Shift Lead: ________________ Time: ______ | Signature: ________________
Incoming Shift Lead: ________________ Time: ______ | Signature: ________________
Scribe: ________________ Time: ______ | Signature: ________________

Handoff: APPROVED ✓
Incoming shift responsibility assumed: ✓
All systems briefed: ✓
```

---

## CONTINUOUS MONITORING DURING SHIFT (Every 30 minutes)

INCOMING SHIFT LEAD - Monitoring Checklist:

```
DURING SHIFT - Every 30 minutes, review:

Time: ________  Checked by: ________________

☐ Database query response time: ______ ms (target: < 100 ms)
☐ Error rate: ______ % (target: < 0.5%)
☐ Active connections: ______ (target: 1,500)
☐ Replication lag: ______ seconds (target: < 2 sec)
☐ Cache hit rate: ______ % (target: > 90%)
☐ All web servers responding ✓
☐ Load balancer health checks green ✓
☐ Message queues not backed up ✓
☐ No critical errors in logs ✓

If any concern:
  → Investigate immediately
  → Log issue in handoff log
  → Escalate if severity is high

Time: ________  Checked by: ________________

[Repeat every 30 minutes]
```

---

## SHIFT END (Preparing for next handoff)

OUTGOING SHIFT LEAD - Preparation Checklist:

  ☐ Update shift log with final status
  ☐ Note any ongoing issues for next shift
  ☐ Create handoff notes (3-5 key points)
  ☐ Identify any pending tasks
  ☐ Verify no unfinished business
  ☐ Make sure next shift has all info needed
  ☐ Brief available to incoming lead if questions
```

---

#### COMMUNICATION TEMPLATES FOR DR EXERCISE

```
TEMPLATE: Communication Templates for Annual DR Exercise

---

## TEMPLATE 1: Pre-Exercise Announcement (Send 2 weeks before)

Subject: Upcoming Annual Disaster Recovery Exercise - [Dates]

Dear Team,

We are conducting our annual Disaster Recovery (DR) exercise on [DATE] through [DATE].
This is a critical test of our ability to recover from a complete data center failure.

WHAT TO EXPECT:
  • We will simulate a complete failure of our primary data center
  • All traffic will be failed over to our backup site
  • The system will operate from backup for 3-5 days
  • You may experience slower response times or minor unavailability
  • This is intentional and part of the test

IMPACT TO USERS:
  • Service will remain available throughout the exercise
  • Response times may increase 10-20% at times
  • Some advanced features may be disabled temporarily
  • Database query latency may increase
  • User sessions should NOT be affected

WHO IS INVOLVED:
  • Infrastructure & Operations team (primary)
  • Database team (database recovery & monitoring)
  • Application Engineering team (deployment & support)
  • Network team (failover operations)
  • Security team (monitoring & compliance)

TIMELINE:
  Day 1 (preparation): Infrastructure team preparing
  Day 2 (database recovery): Database being restored (5-6 hours)
  Day 3-4 (operations): Full production on backup infrastructure
  Day 5 (failback): Traffic returned to primary

YOUR ROLE:
  • Help us identify issues
  • Report any problems via Slack #incidents channel
  • If critical issue: escalate immediately to On-Call
  • Provide feedback after exercise

If you have questions, ask in #dr-exercise or contact [DR_LEAD@company.com]

Thank you for your patience as we practice our recovery procedures.

---

## TEMPLATE 2: Day 1 - Exercise Begins

Subject: DR Exercise Starting NOW - [Time]

**ATTENTION: Annual DR Exercise is STARTING**

Timing: NOW (T+0)
Duration: 3-5 days
Status: All systems normal, entering test mode

WHAT'S HAPPENING:
  → Database recovery team beginning backup restoration
  → This should not impact users yet
  → Primary production system still operational

USER IMPACT:
  → NONE expected at this time
  → System operating normally
  → Continue normal operations

NEXT PHASE:
  → Day 2 at 7 AM: Begin application failover to DR site
  → Users may see brief DNS resolution delays
  → Services should remain available

Questions? Post in #dr-exercise channel.

---

## TEMPLATE 3: Day 3 - Full Failover

Subject: DR Exercise - TRAFFIC SWITCHED TO BACKUP SITE

**TRAFFIC FAILOVER COMPLETE**

Timing: T+48 hours (approximately)
Status: All traffic now on Disaster Recovery site (primary)

WHAT CHANGED:
  → DNS now resolves to backup data center
  → Application servers running on backup infrastructure
  → Database serving requests from backup location
  → Backup site is now production

USER IMPACT:
  → Response times may be 5-15% slower (expected)
  → Functionality fully intact
  → Sessions remain active
  → No login or authentication changes

WHAT TO WATCH FOR:
  → If you see timeouts: Likely network latency to backup
  → If you see errors: Report in #incidents
  → If service is unavailable: Escalate immediately

HOW LONG?
  → Backup site will serve traffic through Day 4
  → Failback to primary planned for Day 5 morning
  → Return to normal operations Day 5 afternoon

---

## TEMPLATE 4: Day 5 - Failback Begins

Subject: DR Exercise - FAILBACK STARTED

**TRAFFIC RETURNING TO PRIMARY DATA CENTER**

Timing: Day 5, 8 AM
Status: Phased traffic migration starting

WHAT'S HAPPENING:
  → Gradual traffic shift from backup → primary
  → Phase 1: 5% of users to primary (8:00 AM)
  → Phase 2: 25% of users to primary (8:15 AM)
  → Phase 3: 50% of users to primary (8:30 AM)
  → Phase 4: 100% of users to primary (9:00 AM)

USER IMPACT:
  → You may be temporarily routed between data centers
  → Response times may fluctuate during shift
  → Sessions should remain intact
  → Brief DNS changes (normal)

STATUS UPDATES:
  → Each phase: Status post in #incidents
  → Expect 1 hour to complete migration
  → 10:00 AM: Exercise complete, all systems normal

If ISSUES appear:
  → Report in #incidents immediately
  → Include: Time, error message, affected feature

---

## TEMPLATE 5: Exercise Complete

Subject: ✓ Annual DR Exercise COMPLETE

**DR EXERCISE SUCCESSFULLY COMPLETED**

Exercise Dates: [Start] through [End]
Status: ALL OBJECTIVES MET ✓

KEY RESULTS:
  ✓ Database recovered in 2.5 hours (target: < 4 hours)
  ✓ Full application deployment in 3 hours
  ✓ All functionality verified working
  ✓ Zero data loss - all records present
  ✓ Back to primary in 1 hour (smooth failback)

ISSUES FOUND & FIXED:
  • [Issue 1]: [Description] - FIXED ✓
  • [Issue 2]: [Description] - FIXED ✓
  • [Issue 3]: [Description] - Planned for Q1

CONFIDENCE LEVEL:
  Our ability to recover from a data center failure: 95%
  Timeline to recovery: 6-8 hours (down from 12+ hours last year)

THANK YOU:
  Special thanks to [Team names] for executing this complex exercise.
  Your work ensures our customers have reliable service.

NEXT STEPS:
  → Full report shared by [date]
  → Lessons learned workshop: [date/time]
  → Remediations tracked in [system]

DOCUMENT ACCESS:
  → Full exercise logs: [link]
  → Lessons learned: [link]
  → Procedure updates: [link]

---

## TEMPLATE 6: Issues During Exercise - Escalation

Subject: 🚨 DR Exercise Issue - ESCALATION - [Description]

**CRITICAL ISSUE DURING DR EXERCISE**

Issue: [Description of problem]
Time Detected: [Time]
Severity: [Low / Medium / High / Critical]
Impact: [What is affected]

ACTIONS TAKEN:
  → [Action 1 - time taken]
  → [Action 2 - time taken]
  → Status: [In Progress / Investigating / Attempting Fix]

CURRENT STATE:
  → Service impact: [Description]
  → Users affected: [%]
  → Estimated recovery: [Time]

ESCALATION:
  → Escalated to: [Person/team]
  → War room activated: Yes/No
  → Additional resources needed: [Yes/No - what?]

NEXT UPDATE: [Time or "in X minutes"]

Please standby for updates.

---

## TEMPLATE 7: Post-Exercise Feedback Survey (Email to all participants)

Subject: Feedback Survey - Annual DR Exercise [Brief 5 min survey]

Dear Participant,

Thank you for helping with our annual DR exercise. Your feedback helps us improve.

QUICK SURVEY (5 minutes):

1. How prepared did you feel?
   [ ] Very prepared
   [ ] Adequately prepared
   [ ] Could have been more prepared
   [ ] Not prepared

2. What went well?
   [Text box]

3. What could be improved?
   [Text box]

4. Rate our recovery capability (1-10): ____

5. Would you recommend any changes to procedures?
   [Text box]

6. Any unexpected issues?
   [Text box]

Please complete by [date] via this link: [survey link]

---

## TEMPLATE 8: Executive Summary - Posted Day 5 afternoon

Subject: Annual DR Exercise 2024 - Final Report & Recommendations

TO: Executive Team, Board of Directors

EXERCISE SUMMARY:
  Dates: [Date] through [Date]
  Duration: 5 days
  Participants: 15 technical staff
  Cost: $[amount] (mostly staff time)
  Result: SUCCESSFUL ✓

KEY METRICS:
  Recovery Time Objective (RTO): 6 hours 15 minutes (target: < 8 hours) ✓
  Recovery Point Objective (RPO): 0 (zero data loss) ✓
  Confidence in DR capability: 95% (up from 85% last year)

OBJECTIVES ACHIEVED:
  ✓ Full database recovery from archive
  ✓ Complete application redployment
  ✓ All services operational
  ✓ Zero customer data loss
  ✓ Smooth failback to primary

FINDINGS:
  • 3 minor issues identified & fixed
  • Database recovery process needs optimization (reduce 2-3 hours)
  • Network bandwidth underutilized (can improve to 2 Gbps)
  • Documentation needs updating in 2 areas

RECOMMENDATIONS:
  1. Invest in faster backup system (saves 2-3 hours RTO)
  2. Update procedures for new application version
  3. Conduct quarterly mini-drills (not just annual)
  4. Cross-train 2 additional staff in DR procedures

CONFIDENCE STATEMENT:
  "If a primary data center failed today, we would be fully operational
   on backup infrastructure within 6-8 hours with zero data loss."

COST/BENEFIT:
  Exercise cost: $[amount]
  Insurance value: Unlimited (compliance + risk mitigation)
  Competitive advantage: Demonstrable disaster recovery capability

Detailed report attached: [PDF]
```

---

Done. Here's a summary of what I've created:

**Expanded Disaster Recovery Testing Section** with the following comprehensive templates and procedures:

1. **Testing Templates & Checklists** (3 templates):
   - Pre-Test Checklist (48-hour prep: backups, notifications, infrastructure)
   - During-Test Monitoring Checklist (real-time phase tracking)
   - Post-Test Validation Checklist (success metrics, findings, sign-off)

2. **Four Monthly Drill Runbooks** (detailed, step-by-step):
   - **Drill 1**: Database Failover (20 min) - Promote read replica with actual commands
   - **Drill 2**: Regional Failover (45 min) - Complete primary → backup site switchover
   - **Drill 3**: Complete DC Failure (2-4 hours) - Cold start from archive backup
   - **Drill 4**: Network Failure (15 min) - ISP/WAN failover test

   Each includes:
   - Exact numbered steps with timing
   - Specific commands & verification steps
   - Contact list templates
   - Pass/fail success criteria
   - Troubleshooting section for common failures

3. **Annual Comprehensive Test Plan** (5-day exercise):
   - **Day 1**: Preparation & planning (8 hours)
   - **Day 2**: Database recovery (12 hours)
   - **Day 3**: Application deployment (12 hours)
   - **Day 4**: Multi-day operations simulation (12 hours)
   - **Day 5**: Failback & wrap-up (8 hours)

4. **Multi-Day Handoff Procedures**:
   - Shift start/end checklists
   - 15-minute handoff meeting format
   - Detailed handoff log template
   - Continuous monitoring checklist (every 30 min)

5. **Communication Templates** (8 templates):
   - Pre-exercise announcement (2 weeks before)
   - Day 1 kickoff announcement
   - Day 3 traffic failover announcement
   - Day 5 failback announcement
   - Exercise completion announcement
   - Critical issue escalation template
   - Post-exercise feedback survey
   - Executive summary report

All templates are **production-ready, copy-paste format** with fillable fields, checklists, and clear responsibilities. File updated at: `c:\Users\christopher.hull\V\project-flowchart-workspace\project-flowchart\docs\guide\project-performance-targets.md`

---

## Infrastructure Maintenance Windows & Planned Outages

### Maintenance Schedules by Project Size

```
SMALL PROJECT:
  Maintenance Window: Monthly, 2nd Saturday, 2-4 AM ET
  Duration: 2 hours
  Impact: Application unavailable
  Notification: 1 week advance notice
  Activities: DB maintenance, OS patches, app updates

MEDIUM PROJECT:
  Maintenance Window: Monthly, 3rd Saturday, 10 PM - 2 AM ET
  Duration: 4 hours
  Impact: Degraded service (using DR region)
  Notification: 2 weeks + 48 hours advance
  Process: Failover to DR → Update primary → Failback
  Rollback: Automatic if primary not ready by 1 AM

ENTERPRISE PROJECT:
  Maintenance Windows: 2nd & 4th Saturday rotating across regions
  Duration: 2-4 hours per region (zero downtime)
  Impact: Zero downtime (failover active)
  Notification: 3 weeks + 1 week advance
  Automation: Regional load balancer marks region "maintenance"
  Safety: Gradual traffic shift back after update
```

### Blackout Periods (NO MAINTENANCE)
- Business hours: 9 AM - 6 PM ET on weekdays
- Holidays and company events
- Month-end (last 5 days)
- Quarter-end (last 10 days)
- Peak usage periods

---

### PRE-MAINTENANCE PROCEDURES (T-72 hours to T-0)

#### T-72 Hours: Planning & Communication

**Health Check Templates:**

```
CURRENT SYSTEM STATE BASELINE:
Collected: [Date/Time]
Collected By: [Name]

APPLICATION METRICS:
  Peak concurrent users (last 24h): ___________
  Average response time (p95): ___________
  API error rate: ___________
  Database query latency (p99): ___________
  TLS session reuse rate: ___________
  Cache hit rate: ___________
  
INFRASTRUCTURE HEALTH:
  CPU utilization (all servers): ___________
  Memory utilization: ___________
  Disk usage: ___________
  Network throughput: ___________
  Database replication lag (if applicable): ___________
  
DEPENDENCY STATUS:
  Primary DB: [ ] Healthy [ ] Degraded [ ] Issues
  Cache layer: [ ] Healthy [ ] Degraded [ ] Issues
  External APIs: [ ] Healthy [ ] Degraded [ ] Issues
  DNS resolution: OK / Average latency _____ ms
  Certificate expiration dates: ___________
  
ALERTS & WARNINGS (Last 7 days):
  - [List recent alerts]
  - [Severity levels]
  - [Current status]

MAINTENANCE BLOCKERS:
  [ ] No: Proceed with maintenance
  [ ] Yes: Blocking issues found (describe):
        ________________________________________________
        Action: [Postpone / Mitigate before proceeding]
```

**Customer/Stakeholder Communication Template:**

```
SUBJECT: Scheduled Maintenance - [Date] at [Time] [Timezone]

Dear [Customers/Stakeholders],

We will be performing scheduled maintenance on [DATE] from [START TIME] to [END TIME] 
[TIMEZONE] to ensure the security, performance, and reliability of our systems.

WHAT TO EXPECT:
- Service: [Will be unavailable / Degraded / Minimal impact]
- Duration: [X hours/minutes]
- Affected features: [List specific features, if applicable]
- Data impact: None - all data is preserved

WHY WE'RE DOING THIS:
- [Security patches / Performance optimization / Infrastructure upgrade / etc.]

WHAT WE'RE DOING TO MINIMIZE IMPACT:
- [Scheduled during lowest-traffic window]
- [Failover to backup system ready]
- [24/7 monitoring team standing by]

WHAT YOU CAN DO:
- Plan critical activities outside this window
- Save your work before [TIME]
- Contact [SUPPORT EMAIL] if you have questions

We appreciate your patience and understanding.

[Infrastructure Team]
```

**Verification Checklist Before Starting Maintenance:**

```
ENVIRONMENT VERIFICATION:
  [ ] Access to all required systems confirmed
  [ ] SSH keys / credentials are current and working
  [ ] VPN connection stable
  [ ] Jump host / bastion accessible
  [ ] Database credentials validated

BACKUP VERIFICATION:
  [ ] Latest backup exists (verify timestamp)
  [ ] Backup integrity check passed
  [ ] Backup restore procedure documented
  [ ] Off-site backup copy confirmed
  [ ] Restore time estimate: ___________

RUNBOOK VALIDATION:
  [ ] Maintenance runbook reviewed by 2+ engineers
  [ ] All steps tested in pre-prod environment
  [ ] Rollback procedure tested and documented
  [ ] Estimated time per step validated
  [ ] Contingency plans in place

TEAM PREPARATION:
  [ ] On-call team notified (calendar invite sent)
  [ ] All team members have latest documentation
  [ ] Escalation contacts confirmed
  [ ] War room details documented (video call, chat channel)
  [ ] Primary lead confirmed ___________
  [ ] Backup lead confirmed ___________

MONITORING & ALERTS:
  [ ] Monitoring dashboards prepared
  [ ] Alert thresholds reviewed
  [ ] On-call monitoring team briefed
  [ ] Incident response team on standby
  [ ] Customer support team notified (no escalations expected)

APPLICATION-SPECIFIC CHECKS:
  [ ] Database consistency check passed
  [ ] Transaction log size acceptable
  [ ] Long-running transactions cleared
  [ ] Cache warmed and stable
  [ ] External API connectivity verified
  [ ] Third-party dependencies checked

REGULATORY/COMPLIANCE:
  [ ] Maintenance logged in audit trail
  [ ] Change management ticket created
  [ ] Any compliance requirements documented
  [ ] Data residency requirements reviewed (if multi-region)

STAKEHOLDER SIGN-OFF:
  [ ] Infrastructure team lead approved
  [ ] Application owner approved
  [ ] Security team approved (if patches involved)
  [ ] Customer success team notified
  [ ] Executive notification sent (if critical system)
```

---

### DURING-MAINTENANCE PROCEDURES (T-0 to Completion)

#### Real-Time Monitoring Checklist

```
MAINTENANCE START (T+0):
  [ ] War room activated
  [ ] All team members connected (chat + video)
  [ ] Live dashboards visible to all participants
  [ ] Monitoring team watching for anomalies
  [ ] Customer support standing by
  [ ] Incident commander designated
  
EVERY 5 MINUTES (Throughout maintenance):
  [ ] Application responsiveness check
  [ ] Error rate trending
  [ ] Database performance metrics stable
  [ ] Memory/CPU not spiking
  [ ] Network latency acceptable
  [ ] External dependencies responding
  [ ] User session continuity (if applicable)

REAL-TIME METRICS TO WATCH:
  Metric                          Warning Threshold       Critical Threshold
  ───────────────────────────────────────────────────────────────────────
  Response time (p95)             > Target × 1.5         > Target × 2.0
  Error rate                      > 0.5%                 > 1%
  Database query latency (p99)    > 500 ms               > 1000 ms
  CPU utilization                 > 80%                  > 95%
  Memory utilization              > 85%                  > 95%
  Replication lag (if multi-DC)   > 500 ms               > 2000 ms
  API gateway queue depth         > 100 requests         > 500 requests
  Disk I/O                        > 80%                  > 95%

PROGRESS TRACKING LOG:
  Time        Step #      Description                Status         Notes
  ─────────────────────────────────────────────────────────────────────────
  [Time]      [Step]      [What was done]            [Success/Warn/Fail] [Details]
```

#### Escalation Procedures (Decision Tree)

```
ESCALATION DECISION TREE:

START: Maintenance underway
  │
  ├─→ All metrics GREEN (normal) → Continue to next step
  │   └─→ Every 10 minutes: Confirm status
  │
  ├─→ One metric YELLOW (warning threshold exceeded)
  │   │
  │   ├─→ Is this expected? (e.g., during failover?)
  │   │   ├─→ YES → Log & continue with enhanced monitoring
  │   │   └─→ NO → PAUSE maintenance, investigate (10 min timeout)
  │   │       └─→ Issue identified & mitigated? 
  │   │           ├─→ YES → Resume maintenance
  │   │           └─→ NO → ROLLBACK (see rollback criteria)
  │   │
  │   └─→ Time in WARNING > 15 minutes? → ESCALATE to Incident Commander
  │       └─→ Decision: Continue or rollback?
  │
  ├─→ One metric RED (critical threshold exceeded)
  │   │
  │   ├─→ Database unreachable or replication broken?
  │   │   └─→ IMMEDIATE PAUSE
  │   │   └─→ Investigation team (5 min limit)
  │   │   └─→ No resolution → ROLLBACK
  │   │
  │   ├─→ Application generating errors (>1% rate)?
  │   │   └─→ IMMEDIATE PAUSE
  │   │   └─→ Check if error is from new deployment
  │   │   └─→ If new code: ROLLBACK
  │   │   └─→ If infrastructure: Investigate (5 min limit)
  │   │
  │   ├─→ Users reporting issues (via support)?
  │   │   └─→ Check if widespread (>50 users reporting similar issue)
  │   │   └─→ If YES: IMMEDIATE ESCALATION → Incident Commander
  │   │   └─→ If NO: Investigate specific user sessions
  │   │
  │   └─→ Incident Commander decision:
  │       ├─→ Can fix quickly (< 5 min)? → Continue with monitoring
  │       ├─→ Needs investigation? → PAUSE (< 15 min investigation)
  │       └─→ Cannot fix? → ROLLBACK
  │
  └─→ Multiple metrics in WARNING/RED
      └─→ IMMEDIATE ESCALATION
      └─→ Incident Commander: Continue or rollback?
      └─→ No resolution in 10 minutes → ROLLBACK

ESCALATION CONTACTS:
  Incident Commander: [NAME / PHONE / CHAT]
  On-call Manager: [NAME / PHONE / CHAT]
  VP Infrastructure: [NAME / PHONE] (if critical outage)

ROLLBACK CONTACTS:
  Primary RTO Lead: [NAME]
  Backup RTO Lead: [NAME]
  Database DBA: [NAME]
```

#### Automatic Rollback Criteria

```
AUTOMATIC ROLLBACK TRIGGERS:

Trigger                                 Wait Time        Auto-Rollback?
─────────────────────────────────────────────────────────────────────
Database connection pool exhausted      5 minutes        YES
(all connections rejected)

Application crash loop detected         3 consecutive    YES
(service restart > 3 times/5 min)       crashes

Error rate > 2%                         Immediate        YES
(critical threshold exceeded)

Database replication broken             5 minutes        YES
(lag > 10 seconds for >5 min)

Memory leak detected (usage             10 minutes       YES
growing > 100 MB/min)

Data corruption detected                Immediate        YES
(integrity check failed)

Network connectivity lost               30 seconds       YES
(all outbound connections failed)

CPU at 100% for > 2 minutes             2 minutes        YES
(system thrashing)

Disk space critical (< 1 GB free)       Immediate        YES

User login failures > 50%               2 minutes        YES

Load balancer health checks failing     1 minute         YES
(> 80% nodes unhealthy)

MANUAL ROLLBACK TRIGGERS:
  - Incident Commander calls for rollback
  - Unexpected production impact
  - Critical customer impact reported
  - Security incident detected
  - Compliance violation imminent

ROLLBACK PROCEDURE (< 5 minutes):
  1. [ ] Issue rollback command
  2. [ ] Verify traffic redirected to previous version
  3. [ ] Check error rates returning to normal
  4. [ ] Verify database consistency
  5. [ ] Notify all stakeholders
  6. [ ] Update incident log
  7. [ ] Begin root cause analysis
```

---

### POST-MAINTENANCE PROCEDURES (T+completion to T+24h)

#### Service Health Verification Steps

```
IMMEDIATE (T+0 to T+15 minutes after maintenance ends):

TIER 1: CRITICAL PATH VERIFICATION
  [ ] Application responding to requests (ping test)
  [ ] Home page loads in < 2 seconds
  [ ] Login flow works end-to-end
  [ ] Database reads and writes working
  [ ] API endpoints responding with correct data
  [ ] No error messages in application logs
  [ ] Session creation/management working
  
TIER 2: INTEGRATION CHECKS (T+5 to T+15 minutes)
  [ ] External API integrations responding
  [ ] File upload/download working
  [ ] Email notifications sending
  [ ] Scheduled jobs triggering
  [ ] Cache invalidation working
  [ ] Database replication synced (if applicable)
  
TIER 3: MONITORING & LOGGING (T+10 to T+15 minutes)
  [ ] All monitoring dashboards showing data
  [ ] Error logs at baseline (no spike)
  [ ] Warning logs within normal range
  [ ] Performance metrics trending toward normal
  [ ] Alert system responding correctly

SHORT-TERM (T+15 minutes to T+2 hours):

WORKLOAD ACCEPTANCE:
  [ ] Peak concurrent users back to normal
  [ ] Transaction volume normalized
  [ ] Response time (p95) within target
  [ ] API error rate < 0.1%
  [ ] Database query time stable
  [ ] Network throughput normalized
  [ ] CPU/memory utilization stable
  
AUTOMATED TEST SUITE:
  [ ] Smoke tests: 100% pass rate
  [ ] Critical path tests: 100% pass rate
  [ ] API integration tests: 100% pass rate
  [ ] Database integrity check: passed
  [ ] Certificate validation: OK
  
CUSTOMER IMPACT CHECK:
  [ ] Support channel monitoring active
  [ ] No spike in support tickets
  [ ] No customer-reported issues
  [ ] Social media/forums checked for complaints
```

#### Performance Baseline Comparison

```
COMPARING PRE- vs POST-MAINTENANCE METRICS:

Metric                              Pre-Maint        Post-Maint        Variance        Status
────────────────────────────────────────────────────────────────────────────────────────────
Response Time (p50)                 _____ ms         _____ ms          ±_____% 
Response Time (p95)                 _____ ms         _____ ms          ±_____% 
Response Time (p99)                 _____ ms         _____ ms          ±_____% 
Throughput (req/sec)                _____ req/s      _____ req/s       ±_____% 
Error Rate                          _____ %          _____ %           ±_____% 
Database Query Time (p95)           _____ ms         _____ ms          ±_____% 
Memory Utilization                  _____ %          _____ %           ±_____% 
CPU Utilization                     _____ %          _____ %           ±_____% 
Active Connections                  _____ conn       _____ conn        ±_____% 
Cache Hit Rate                      _____ %          _____ %           ±_____% 
TLS Handshake Time                  _____ ms         _____ ms          ±_____% 

ACCEPTANCE CRITERIA:
  ✓ All metrics within ±10% of baseline
  ✓ No metrics degraded > 15%
  ✓ Error rate not elevated
  ✓ Response times stable

If metrics exceed thresholds: [ ] Investigate [ ] Document [ ] Alert team

ROOT CAUSE (if deviation found):
  _________________________________________________________________
  _________________________________________________________________
```

#### Communication & All-Clear Procedures

```
T+30 MINUTES - Customer "All Clear" Announcement:

EMAIL TO CUSTOMERS:
  Subject: Service Restoration Complete - [Date]
  
  Dear [Customers],
  
  Maintenance completed successfully at [TIME] [TIMEZONE].
  All systems are operating normally.
  
  WHAT WAS DONE:
  - [Brief description of maintenance]
  
  CURRENT STATUS:
  - Service: Fully operational
  - Performance: Normal
  - Data: All preserved, no loss
  
  VERIFICATION:
  - All systems tested and verified
  - Monitoring active and healthy
  - Support team standing by
  
  Thank you for your patience.
  
  [Infrastructure Team]

INTERNAL COMMUNICATION:
  [ ] War room: "All clear" declared
  [ ] Maintenance log updated
  [ ] On-call team released
  [ ] Incident ticket closed
  [ ] Team Slack/channel notification
  [ ] Email to stakeholders

POST-MAINTENANCE MONITORING WINDOW (2 hours):
  [ ] Dedicated team monitoring dashboards
  [ ] Support team on high alert
  [ ] Incident commander on standby
  [ ] No automatic escalation, escalate manually if issues
```

#### Incident Review Template

```
MAINTENANCE REVIEW MEETING (Schedule within 24 hours)

Meeting: Post-Maintenance Review for [DATE]
Attendees: [List team members who participated]
Date: [Within 24 hours of maintenance]
Duration: 30-45 minutes

MAINTENANCE OVERVIEW:
  Scheduled Start: [Time]
  Actual Start: [Time]
  Planned Duration: [X hours]
  Actual Duration: [X hours]
  Completed: [ ] YES [ ] PARTIAL [ ] NO
  
  Changes Deployed:
  - [List each change/patch/update]
  - [With version numbers]
  - [With purpose/justification]

WHAT WENT WELL:
  ✓ [Success #1]
  ✓ [Success #2]
  ✓ [Success #3]

ISSUES ENCOUNTERED:
  Issue #1: [Description]
    - Severity: [ ] Low [ ] Medium [ ] High [ ] Critical
    - Detection time: [Minutes from start]
    - Resolution time: [Minutes]
    - Root cause: [What caused this?]
    - Action taken: [ ] Paused [ ] Investigated [ ] Rolled back
    - Mitigation: [How was this handled?]
    - Prevention next time: [How to avoid this in future?]
  
  [Repeat for each issue]

TIMELINE:
  T+0:    Maintenance started
  T+[X]:  [Event]
  T+[X]:  [Event]
  T+[X]:  [Event]
  ...
  T+[X]:  Maintenance completed

POST-MAINTENANCE METRICS:
  Metric                          Status         Notes
  ────────────────────────────────────────────────────
  Response time                   [ ] Normal     _____
  Error rate                      [ ] Normal     _____
  User reports                    [ ] None       _____
  Performance vs baseline         [ ] Match      _____

LESSONS LEARNED:
  1. [What did we learn?]
  2. [What would we do differently?]
  3. [What documentation needs updating?]

ACTION ITEMS:
  - [ ] [Action] Owner: [Name] Due: [Date]
  - [ ] [Action] Owner: [Name] Due: [Date]
  - [ ] [Action] Owner: [Name] Due: [Date]

RUNBOOK UPDATES NEEDED:
  - [ ] [Section to update]
  - [ ] [Section to update]
  - [ ] [Section to update]

Sign-off:
  Incident Commander: _________________ Date: _______
  Infrastructure Lead: _________________ Date: _______
```

---

## Unplanned Outages & Incident Response

### Severity Classification & SLA

```
SEVERITY 1 (CRITICAL): Complete outage
  SLA: Acknowledge 15 min, resolve 1 hour
  Escalation: VP Infrastructure + CEO notification
  Example: All web servers down, primary DB failure, network link down
  Action: War room activation, automatic failover, all-hands response

SEVERITY 2 (HIGH): 50%+ features unavailable
  SLA: Acknowledge 30 min, resolve 4 hours
  Escalation: Infrastructure Lead
  Example: 1 of 3 regions down, database replica failure
  Action: Incident response team, failover attempt

SEVERITY 3 (MEDIUM): Minor degradation
  SLA: Acknowledge 2 hours, resolve 8 hours
  Example: One web server issue, slight latency increase

SEVERITY 4 (LOW): Minimal impact
  SLA: Next business day
  Example: Monitoring alerts, small performance blip
```

### Emergency Response Timeline

```
T+0:    Outage detected (automated alerts)
T+5:    Initial assessment & severity determination
T+15:   Failover attempt (target: 70% resolved by this point)
T+30:   Root cause analysis begins
T+1h:   Escalation if unresolved
T+4h:   Post-incident response begins
T+24h:  Incident review meeting
T+1w:   Preventive measures implemented
```

---

## Emergency Security Patching & Vulnerability Response

### Vulnerability Response Timeline

```
CRITICAL (CVSS 9.0+): Patch within 24 hours
  Process: Emergency maintenance window, any day/time
  Example: Zero-day RCE, active exploits
  Steps:
    1. Assess vulnerability (30 min)
    2. Develop patch (1-2 hours)
    3. Test patch (1-2 hours)
    4. Emergency window scheduled (< 2 hours notice)
    5. Deploy with zero-downtime deployment method
    6. Monitor 24 hours post-patch

HIGH (CVSS 7.0-8.9): Patch within 1 week
  Process: Include in next monthly maintenance window
  
MEDIUM (CVSS 5.0-6.9): Patch within 1 month
  
LOW (CVSS < 5.0): Patch within 3 months
```

---

### VULNERABILITY ASSESSMENT PROCEDURES

#### Threat Evaluation Checklist

```
STEP 1: RECEIPT & TRIAGE (< 15 minutes)

Vulnerability Source:
  [ ] National Vulnerability Database (NVD)
  [ ] Security vendor notification (Microsoft, Adobe, etc.)
  [ ] Bug bounty program
  [ ] Security research/disclosure
  [ ] Zero-day active exploit report
  [ ] Other: _______________________

INITIAL ASSESSMENT:
  Vulnerability ID (CVE):         _______________________
  CVSS Score:                     ___________
  CVSS Vector:                    _______________________
  Description:                    _______________________
  Affected component:             _______________________
  Affected versions:              _______________________
  
  Does vulnerability affect our infrastructure?
    [ ] YES - Our versions match affected versions
    [ ] MAYBE - Requires investigation
    [ ] NO - We don't use affected component
  
  Does vulnerability affect our application code?
    [ ] YES - Confirm affected dependencies
    [ ] NO - Not in our codebase

SEVERITY CLASSIFICATION:
  CVSS Score      Category        Action
  ─────────────────────────────────────────────────────────
  9.0 - 10.0      CRITICAL        Deploy within 24 hours
  7.0 - 8.9       HIGH            Deploy within 1 week
  5.0 - 6.9       MEDIUM          Deploy within 1 month
  3.9 - 4.9       LOW             Deploy within 3 months
  0.0 - 3.8       INFORMATIONAL   Track, deploy at next cycle

ESCALATION:
  [ ] No escalation needed (non-critical)
  [ ] Escalate to infrastructure lead
  [ ] Escalate to CISO/security team
  [ ] Escalate to executive team (if 0-day or active exploit)

AFFECTED SYSTEMS INVENTORY:
  System #1: _____________ Affected: [ ] YES [ ] NO [ ] PARTIAL
  System #2: _____________ Affected: [ ] YES [ ] NO [ ] PARTIAL
  System #3: _____________ Affected: [ ] YES [ ] NO [ ] PARTIAL
  
  Total systems affected: ___________
  Critical systems affected: ___________
```

#### Blast Radius Analysis

```
STEP 2: IMPACT ASSESSMENT (< 30 minutes)

DEPENDENCY ANALYSIS:
  Component: ___________________________
  Current version: ___________________________
  Vulnerable versions: ___________________________
  
  Systems using this component:
    [ ] Web servers
    [ ] API gateway
    [ ] Database layer
    [ ] Cache layer
    [ ] Message queue
    [ ] Load balancers
    [ ] Authentication system
    [ ] Other: _____________________________

BUSINESS IMPACT:
  If NOT patched and exploited:
    [ ] Data breach (customer data exposed)
    [ ] Service outage
    [ ] Financial loss
    [ ] Compliance violation
    [ ] Regulatory fine
    [ ] Reputational damage
  
  Estimated impact: [ ] High [ ] Medium [ ] Low
  
ACTIVE EXPLOIT STATUS:
  [ ] No known exploits (yet)
  [ ] Public POC available
  [ ] Active exploits detected in wild
  [ ] Threat actor groups using this
  
  If active exploits: Urgency increases one level
  
CUSTOMER IMPACT:
  [ ] No customer-facing systems affected
  [ ] Non-critical customer systems affected
  [ ] Critical customer systems affected
  
  Notify customer success team: [ ] YES [ ] NO
```

#### Deployment Decision Matrix

```
STEP 3: DEPLOYMENT READINESS (< 1 hour total assessment)

                  INFORMATION AVAILABLE?
                  ─────────────────────────────────────
              YES             MAYBE           NO
         ──────────      ──────────────      ──────────
CVSS    CRITICAL  → DEPLOY NOW    → INVESTIGATE    → PATCH BLIND
9-10                              (< 2 hours)      (proceed carefully)

        HIGH      → DEPLOY SOON   → PREPARE        → PREPARE
7-8     (this week) CONTINGENCY   (< 1 week)
        
        MEDIUM    → PLAN NEXT     → MONITOR        → QUEUE FOR
5-6     WINDOW                    (validate info)   NEXT CYCLE

DECISION TREE:

START: Vulnerability assessed
  │
  ├─→ CVSS < 7.0 (Low/Medium)?
  │   └─→ Schedule for next regular maintenance window
  │       └─→ Document in patch backlog
  │       └─→ Set reminder for deadline
  │
  ├─→ CVSS 7.0-8.9 (High)?
  │   └─→ Patch in next 1 week
  │   └─→ Can we include in already-scheduled maintenance?
  │       ├─→ YES → Use scheduled window
  │       └─→ NO → Schedule emergency maintenance
  │
  └─→ CVSS 9.0+ (Critical)?
      └─→ Patch within 24 hours
      └─→ Is there an active exploit or zero-day alert?
          ├─→ YES → Expedite to emergency status (< 4 hours deployment)
          └─→ NO → Proceed with 24-hour timeline
      └─→ Can we use zero-downtime deployment?
          ├─→ YES → Proceed immediately after testing
          └─→ NO → Plan emergency maintenance window
```

---

### TESTING PROTOCOLS FOR EMERGENCY PATCHES (1-2 hours fast-track)

#### Automated Fast-Track Test Suite

```
PHASE 1: IMMEDIATE VALIDATION (< 10 minutes)

1. STATIC ANALYSIS & LINTING (5 min)
   [ ] Syntax validation: Pass/Fail
   [ ] Code style check: Pass/Fail
   [ ] No obvious compilation errors
   [ ] No blocked language features used
   [ ] Artifact created successfully

2. DEPENDENCY VERIFICATION (5 min)
   [ ] New dependency versions downloaded
   [ ] Dependency hash verification passed
   [ ] License compliance check passed
   [ ] No transitive dependency conflicts
   [ ] Security scanner on new dependencies: Pass/Fail

PHASE 2: FAST-TRACK UNIT TESTS (< 15 minutes)

3. UNIT TEST SUITE (10 min)
   [ ] Critical path unit tests: Pass/Fail (must be 100%)
   [ ] Authentication unit tests: Pass/Fail (must be 100%)
   [ ] Authorization unit tests: Pass/Fail (must be 100%)
   [ ] Encryption/decryption tests: Pass/Fail (must be 100%)
   [ ] API endpoint unit tests: Pass/Fail (must be 100%)
   
   Failure tolerance: 0 (must be all pass)
   Report: [Pass/Fail details]

4. FAST-TRACK INTEGRATION TESTS (5 min)
   [ ] Component integration with vulnerable part: Pass/Fail
   [ ] Database integration: Pass/Fail
   [ ] Cache layer integration: Pass/Fail
   [ ] External API dependencies: Pass/Fail
   
   Failure tolerance: 0 (must be all pass)

PHASE 3: SECURITY VALIDATION (< 10 minutes)

5. SECURITY SCANNING
   [ ] Static security analysis (SAST): Pass/Fail
   [ ] Vulnerable dependency scan: Pass/Fail
   [ ] SQL injection patterns: None detected
   [ ] XSS patterns: None detected
   [ ] Authentication bypass: None detected
   
   Report: [Any findings - must address before deployment]

PHASE 4: PERFORMANCE BASELINE (< 5 minutes)

6. QUICK PERFORMANCE TEST
   [ ] Response time (sample 100 requests): Acceptable / Degraded / Failed
   [ ] Memory usage (1 min sample): Normal / Elevated / Critical
   [ ] CPU usage (1 min sample): Normal / Elevated / Critical
   [ ] Database query time: Normal / Elevated / Critical
   [ ] Error rate on test traffic: < 0.1% / Acceptable
   
   Degradation acceptable: ± 10% (> 10% = investigate)

TOTAL TIME: 35-45 minutes (can be run in parallel)
```

#### Manual Validation & Code Review (< 15 minutes)

```
STEP 1: PEER REVIEW (< 10 minutes, 2 reviewers minimum)

Code Review Checklist:
  [ ] Does patch address the vulnerability?
  [ ] Are there any new security holes introduced?
  [ ] Is the patch minimal (not scope creep)?
  [ ] Are there obvious bugs or logic errors?
  [ ] Does it match upstream patch (if from vendor)?
  [ ] Are there version compatibility issues?
  [ ] Configuration changes documented?
  [ ] Rollback procedure clear?

Reviewer #1: __________________ Approval: [ ] Yes [ ] No
Reviewer #2: __________________ Approval: [ ] Yes [ ] No

If either reviewer says NO:
  Action: [ ] Request changes [ ] Abort patch [ ] Escalate

STEP 2: SMOKE TEST - CRITICAL FUNCTIONALITY (< 5 minutes)

Pre-patch vs Post-patch validation:
  [ ] Application starts and responds to requests
  [ ] Authentication workflow completes
  [ ] User can perform primary business action (e.g., login → view dashboard)
  [ ] No obvious errors in logs
  [ ] Database connection works
  [ ] API endpoints respond
  
  Failure = Stop deployment immediately

TOTAL MANUAL TIME: 15 minutes (critical for emergency patches)
```

#### Fallback Testing Strategy

```
IF FULL TESTING NOT POSSIBLE (High-risk zero-day scenario):

MINIMUM TESTING REQUIRED:
  ✓ Patch compiles/runs (no syntax errors)
  ✓ Application starts successfully
  ✓ Application responds to basic requests
  ✓ No obvious errors in logs
  ✓ One critical functionality test passes
  
  With these minimums met, can proceed to canary deployment
  (10% traffic) for real-world testing

ENHANCED MONITORING DURING DEPLOYMENT:
  [ ] 24/7 on-call team watching
  [ ] Alert threshold set LOW (not normal thresholds)
  [ ] Instant rollback available
  [ ] Customer support alerted
  [ ] Error tracking active
  [ ] Transaction logging verbose
```

---

### HOTFIX DEPLOYMENT PROCEDURES

#### Zero-Downtime Deployment Options

```
STRATEGY 1: BLUE-GREEN DEPLOYMENT (Web Servers)
  Time: 15-30 minutes
  Downtime: 0 minutes
  Rollback: Instant (flip traffic back)
  
  STEPS:
    1. Spin up "Green" environment (copy of current "Blue")
       Time: 5 min
       [ ] Green environment ready
       [ ] Green passes health checks
    
    2. Deploy patch to Green environment
       Time: 5-10 min
       [ ] Patch deployed
       [ ] Green environment started
       [ ] Application tests pass
    
    3. Run smoke tests on Green
       Time: 5 min
       [ ] Critical path test: Pass
       [ ] API endpoints: Responding
       [ ] Database: Connected
       [ ] Cache: Working
    
    4. Switch traffic to Green (via load balancer)
       Time: < 1 min
       [ ] Load balancer updated
       [ ] Traffic routed to Green
       [ ] Error rate monitored
    
    5. Monitor Green for 5 minutes
       [ ] No errors spiking
       [ ] Response time normal
       [ ] User reports: None
    
    6. Decommission Blue environment
       Time: 2 min
       [ ] Blue kept as instant rollback target
       (keep for 1 hour before full destruction)
  
  ROLLBACK PROCEDURE:
    [ ] Switch traffic back to Blue
    Time: < 1 min

STRATEGY 2: CANARY DEPLOYMENT (Applications)
  Time: 1-2 hours
  Downtime: 0 minutes
  Rollback: Gradual (traffic returns to old version)
  
  STEPS:
    1. Deploy patch to 1 server (10% capacity)
       [ ] Canary server receives 10% traffic
       [ ] Error rates monitored closely
       [ ] Response times monitored
       Monitoring window: 10-15 minutes
    
    2. If Canary stable, increase to 50% traffic
       [ ] 50% traffic routed to canary
       [ ] Combined error rate < 0.1%
       [ ] Response time increase < 5%
       Monitoring window: 10-15 minutes
    
    3. If still stable, deploy to 100%
       [ ] All traffic to new version
       [ ] Final monitoring window: 10 minutes
    
    4. Keep old version on 1-2 servers (rollback target)
       [ ] Ready to restore if needed
       Keep for 1 hour post-deployment
  
  ROLLBACK PROCEDURE:
    1. Route traffic back to old version
    2. Keep canary running for root cause analysis
    3. Time: 2-5 minutes

STRATEGY 3: REPLICATION FAILOVER (Databases)
  Time: 2-3 hours
  Downtime: 0 minutes
  Rollback: Revert to old primary
  
  STEPS:
    1. Verify replica is fully caught up
       [ ] Replication lag < 1 second
       [ ] Replica data matches primary
       Time: 5 min
    
    2. Apply patch to replica
       [ ] Database stops accepting writes
       [ ] Patch applied
       [ ] Database restarted
       Time: 15-20 min
    
    3. Test replica after patch
       [ ] Can connect to replica
       [ ] Can query data
       [ ] Data integrity verified
       [ ] Replication working
       Time: 10 min
    
    4. Promote replica to primary
       [ ] Update connection strings
       [ ] Update DNS (if used)
       [ ] Update load balancer
       [ ] Applications connect to new primary
       Time: 5 min
    
    5. Monitor new primary for 10 minutes
       [ ] No connection errors
       [ ] Transactions succeeding
       [ ] Response times normal
    
    6. Apply patch to old primary (now secondary)
       [ ] Patch applied
       [ ] Replication re-enabled
       [ ] Replica catches up
       Time: 15-20 min
  
  ROLLBACK PROCEDURE:
    1. Promote old primary back to primary (< 2 min)
    2. Investigate what failed on new primary
    3. Can retry if issue was temporary

STRATEGY 4: ROLLING UPDATE (Critical Services)
  Time: 1+ hours (depends on scale)
  Downtime: 0 minutes
  Rollback: Gradual (old version still running)
  
  STEPS:
    For N instances (assume N=9):
    
    1. Update instance 1-3 (33%)
       [ ] Stop instances 1-3
       [ ] Deploy patch
       [ ] Restart instances
       [ ] 6 instances handling traffic
       [ ] Monitor 10 min
       Time: 15 min
    
    2. Update instance 4-6 (33%)
       [ ] Stop instances 4-6
       [ ] Deploy patch
       [ ] Restart instances
       [ ] 6 instances handling traffic
       [ ] Monitor 10 min
       Time: 15 min
    
    3. Update instance 7-9 (33%)
       [ ] Stop instances 7-9
       [ ] Deploy patch
       [ ] Restart instances
       [ ] 9 instances running new version
       [ ] Monitor 10 min
       Time: 15 min
  
  ROLLBACK PROCEDURE:
    1. For each instance: Deploy old version + restart
    2. Total time: Same as forward deployment (1+ hours)
    Note: Slower rollback than canary/blue-green
```

#### Deployment Monitoring Checklist

```
DURING DEPLOYMENT:

START OF DEPLOYMENT (T+0):
  [ ] War room activated
  [ ] Monitoring dashboards live
  [ ] Rollback procedure ready
  [ ] Support team on alert
  [ ] Incident commander assigned
  
EVERY 1 MINUTE (Throughout deployment):
  [ ] Error rate (< 0.5% threshold)
  [ ] Response time (< target × 1.2)
  [ ] CPU utilization (< 80%)
  [ ] Memory utilization (< 85%)
  [ ] Database connections OK
  [ ] User session continuity

DASHBOARD METRICS (Real-time):
  Metric                          Status          Threshold
  ───────────────────────────────────────────────────────────
  Request success rate            _____ %         > 99.5%
  Error rate                      _____ %         < 0.5%
  Response time (p95)             _____ ms        < Target × 1.2
  Active sessions                 _____ sessions  Normal ± 10%
  Database latency (p99)          _____ ms        < 500 ms
  Throughput (req/sec)            _____ req/sec   Normal ± 10%

VULNERABILITY-SPECIFIC MONITORING:
  For [Vulnerability type]: Monitor for signs of exploitation
  - [Exploit pattern #1]: Not detected
  - [Exploit pattern #2]: Not detected
  - [Specific log message to watch for]: None seen
  
AUTOMATIC ALERT TRIGGERS FOR ROLLBACK:
  [ ] Error rate > 1% for > 2 minutes → Alert
  [ ] Response time > Target × 1.5 for > 2 minutes → Alert
  [ ] Any database errors detected → Alert
  [ ] Application crash detected → Alert
```

---

### VERIFICATION & MONITORING AFTER DEPLOYMENT

#### Post-Patch Verification (1 hour window)

```
PHASE 1: IMMEDIATE VERIFICATION (T+0 to T+10 minutes)

FUNCTIONALITY CHECK:
  [ ] Application responding normally
  [ ] API endpoints returning correct data
  [ ] Authentication workflow functions
  [ ] Database queries completing
  [ ] Cache operations working
  [ ] Session management operational
  
SECURITY VERIFICATION:
  [ ] Vulnerability is fixed (run security test for specific CVE)
  [ ] No new security warnings
  [ ] SSL/TLS certificate chain valid
  [ ] Authentication mechanisms intact
  
ERROR CHECKING:
  [ ] No spike in error rate
  [ ] No new error patterns
  [ ] No database errors
  [ ] No timeout errors
  [ ] Log errors at baseline

PHASE 2: WORKLOAD TESTING (T+10 to T+30 minutes)

LOAD CHARACTERISTICS:
  [ ] Peak concurrent users: Within normal range
  [ ] Transaction volume: Trending toward normal
  [ ] API call rate: Normalized
  [ ] Database query rate: Stable
  
PERFORMANCE METRICS:
  Metric                          Baseline        Current         Variance
  ────────────────────────────────────────────────────────────────────────
  Response time (p50)             _____ ms        _____ ms        ____%
  Response time (p95)             _____ ms        _____ ms        ____%
  Response time (p99)             _____ ms        _____ ms        ____%
  Throughput (req/sec)            _____ req/s     _____ req/s     ____%
  Error rate                      _____ %         _____ %         ____%
  Database latency (p95)          _____ ms        _____ ms        ____%
  
  Acceptance criteria: All within ± 10% of baseline

PHASE 3: EXTENDED MONITORING (T+30 minutes to T+2 hours)

SUSTAINED OPERATION:
  [ ] No degradation over time
  [ ] Memory not leaking
  [ ] CPU utilization stable
  [ ] No periodic spikes (every 5 min, 10 min, etc.)
  
CUSTOMER IMPACT:
  [ ] Support channel: No spike in reports
  [ ] User experience: No complaints
  [ ] Business metrics: Normal
  [ ] Transactions completing successfully

SIGN-OFF:
  Patch verified by: _________________ Time: _______
  Performance baseline met: [ ] YES [ ] NO
  Security verification complete: [ ] YES [ ] NO
  Ready for production release: [ ] YES [ ] NO (if was staging)
```

#### Long-Term Monitoring (24 hours post-patch)

```
CONTINUOUS MONITORING PHASE (T+2 hours to T+24 hours):

AUTOMATED CHECKS EVERY HOUR:
  [ ] System health score
  [ ] Error rate trending
  [ ] Performance metrics stable
  [ ] Database replication lag (if applicable)
  [ ] All critical services responding
  
VULNERABILITY-SPECIFIC MONITORING:
  For [CVE/Vulnerability]: Continue watching for exploitation attempts
  - [Exploitation pattern]: Monitor status
  - [Suspicious activity]: None detected
  - [Preventive logs]: Being collected
  
  Continue 24+ hours post-patch
  Escalate if patterns detected: Yes / No

SECURITY LOGGING:
  [ ] Logs showing patch was applied
  [ ] Logs showing service restart successful
  [ ] Authentication logs: Normal
  [ ] Authorization logs: Normal
  [ ] Privilege escalation attempts: None detected
  
  Archive logs for compliance: [ ] YES [ ] NO

POST-PATCH INCIDENT CHECK:
  Any incidents or issues reported?
  [ ] No incidents
  [ ] Incidents reported: [Description]
  
  If incidents: [ ] Related to patch [ ] Unrelated
  
  Related incidents action: [ ] Rollback [ ] Continue [ ] Investigate

SIGN-OFF (24 HOURS AFTER):
  Patch has been stable: [ ] YES [ ] NO
  Production monitoring complete: [ ] YES [ ] NO
  Team: [ ] Ready to close ticket [ ] Needs further investigation
```

#### Hotfix Communication Protocol

```
TIMELINE & NOTIFICATIONS:

T-120 min (IF TIME PERMITS):
  [ ] Alert: Infrastructure team, security team
  [ ] Meeting: War room scheduled
  [ ] Preparation: Assessment & testing begins

T-30 min (IF CRITICAL):
  [ ] Customer notification: Sent to support channels
  [ ] Message: "Security patch deploying in 30 minutes"
  [ ] Expected impact: [Service level description]
  [ ] Estimated duration: [X minutes]

T-5 min:
  [ ] Final checks: All systems ready
  [ ] Team: War room ready
  [ ] Monitoring: Live dashboards active

T+0 (DEPLOYMENT START):
  [ ] Internal: War room activation confirmed
  [ ] Customers: "Patch deployment in progress"
  [ ] Support: "High alert mode active"

DURING DEPLOYMENT (Every 10-15 minutes if > 30 min):
  [ ] Status update: Sent to incident channel
  [ ] Percentage complete: Communicated
  [ ] Status: "On track" / "Delayed" / "Issues"

T+Completion:
  [ ] All-clear notification
  [ ] Customers: "Patch deployment complete, services normal"
  [ ] Internal: War room conclusion
  [ ] Support: Release from high alert

T+1 hour:
  [ ] Detailed update: To stakeholders
  [ ] Security summary: What was patched & why
  [ ] Business impact: None (or describe if any)

T+24 hours:
  [ ] Detailed report: Post-patch analysis
  [ ] Lessons learned: What went well / what to improve
  [ ] Security posture: Improvement confirmed
  [ ] No follow-up patching needed

COMMUNICATION TEMPLATES:

Initial Alert (Internal):
  "URGENT: CVE-[ID] (CVSS 9.5) detected in [Component]
   Active exploits reported. Emergency patch deploying [TIME].
   War room: [LINK]. Contact: [PERSON]"

Customer Notification:
  "Security patch deploying [TIME] [TIMEZONE] (Expected duration: X min)
   Impact: [Service level]. All data protected. Status updates every 15 min.
   Questions? Contact: [SUPPORT EMAIL]"

All-Clear Message:
  "Security patch completed successfully at [TIME].
   All systems operational and verified.
   No data loss or customer impact.
   Questions? Contact: [SUPPORT EMAIL]"
```

---

### DECISION TREE: CONTINUE vs PAUSE vs ROLLBACK

```
DURING PATCH DEPLOYMENT:

START: Patch deployed
  │
  ├─→ Application responding normally? [ ] YES [ ] NO
  │   ├─→ NO → PAUSE deployment, investigate (5 min limit)
  │   │   └─→ Root cause found?
  │   │       ├─→ YES, can fix → Fix & resume
  │   │       └─→ NO or unfixable → ROLLBACK
  │   │
  │   └─→ YES → Continue to next check
  │
  ├─→ Error rate < 0.1% improvement seen? [ ] YES [ ] NO
  │   ├─→ Error rate INCREASED > 0.5%?
  │   │   └─→ YES → PAUSE, investigate (5 min limit)
  │   │       └─→ Related to patch? 
  │   │           ├─→ YES → Fix or ROLLBACK
  │   │           └─→ NO → Continue monitoring
  │   │
  │   └─→ NO → This might be normal, continue monitoring
  │
  ├─→ Response times stable or improved? [ ] YES [ ] NO
  │   ├─→ Response time degraded > 20%?
  │   │   └─→ YES → PAUSE deployment, investigate
  │   │       └─→ Recovers after 5 min?
  │   │           ├─→ YES → Resume deployment
  │   │           └─→ NO → ROLLBACK
  │   │
  │   └─→ NO (times increased slight) → Check if temporary spike
  │       └─→ Recovers in next 5 min? 
  │           ├─→ YES → Continue
  │           └─→ NO → PAUSE & investigate
  │
  ├─→ Vulnerability successfully fixed? [ ] YES [ ] NO
  │   ├─→ Run security test for the specific CVE
  │   ├─→ Test passes?
  │   │   ├─→ YES → Patch validated, continue monitoring
  │   │   └─→ NO → Patch did NOT fix vulnerability → ROLLBACK
  │   │
  │   └─→ This can be verified post-deployment
  │
  ├─→ User reports of issues? [ ] NO [ ] YES
  │   ├─→ Widespread issues (> 10 users reporting same thing)?
  │   │   ├─→ YES → ESCALATE to incident commander
  │   │   │   └─→ Related to patch?
  │   │   │       ├─→ LIKELY YES → ROLLBACK
  │   │   │       └─→ LIKELY NO → Investigate separately
  │   │   │
  │   │   └─→ NO (isolated issues) → Investigate specific users
  │   │       └─→ Pattern identified?
  │   │           ├─→ YES → PAUSE deployment
  │   │           └─→ NO → Continue monitoring
  │   │
  │   └─→ NO → Good sign, continue
  │
  ├─→ Support team alert level
  │   [ ] Green (normal) → Continue monitoring
  │   [ ] Yellow (elevated calls) → Monitor closely
  │   [ ] Red (many calls) → ESCALATE
  │       └─→ Call pattern indicates patch issue?
  │           ├─→ YES → ROLLBACK
  │           └─→ NO → Handle separately
  │
  └─→ All checks green for 10+ minutes?
      └─→ YES → PATCH SUCCESSFUL
          [ ] Notify stakeholders "all clear"
          [ ] Continue monitoring 24 hours
          [ ] Close incident ticket
      
      └─→ NO → Continue looping through checks above
          [ ] Timeout for decision: 30 minutes
          [ ] If no resolution by then → ROLLBACK

AUTOMATIC ROLLBACK TRIGGERS:
  │
  ├─→ Application crash loop (> 3 restarts/5 min)
  │   └─→ IMMEDIATE ROLLBACK
  │
  ├─→ Error rate > 2% (double normal)
  │   └─→ IMMEDIATE ROLLBACK
  │
  ├─→ Database unreachable or replication broken
  │   └─→ IMMEDIATE ROLLBACK
  │
  ├─→ Data corruption detected
  │   └─→ IMMEDIATE ROLLBACK
  │
  ├─→ Memory leak (usage growing > 100 MB/min)
  │   └─→ PAUSE deployment, then ROLLBACK if uncontrolled
  │
  └─→ CPU at 100% sustained (> 2 min)
      └─→ PAUSE deployment, investigate
          └─→ Resolves in < 5 min?
              ├─→ YES → Resume
              └─→ NO → ROLLBACK
```

---

## Maintenance Calendar Example

### 1. Quarterly Planning Template (Full Year Scheduling)

```
Q1 2024 MAINTENANCE PLANNING (Jan - Mar)
Prepared by: [Infrastructure Lead]
Approval: [VP Infrastructure]
Blackout Periods Identified:
  - New Year holidays: Jan 1-2
  - Month-end accounting period: Jan 25-31, Feb 23-29, Mar 25-31
  - Tax season peak: Feb 15 - Mar 15 (accounting clients busy)
  - Spring break (optional): Mar 10-17

ROLLING BLACKOUT PERIODS (Maintenance can't run during):
  - 9 AM - 6 PM ET all weekdays (business hours)
  - 6 AM - 11 PM PT any day (Pacific overlap hours)
  - Month-end: Last 7 days of month
  - Quarter-end: Days 1-7 and last 10 days of quarter month
  - 48 hours before/after any scheduled outage

QUARTERLY SCHEDULE:

Maintenance Window                Start Date      Duration    Impact       Tier
─────────────────────────────────────────────────────────────────────────────
1. Database index optimization   Jan 13, 2 AM    4 hours     Medium DC    Small/Medium
2. TLS certificate renewal       Jan 20, 10 PM   2 hours     Minimal      Enterprise
3. OS security patches           Jan 27, 2 AM    3 hours     All regions  All tiers
   (Post month-end, pre-tax)
4. Network infrastructure test   Feb 10, 10 PM   3 hours     DR DC only   Medium/Ent
5. Database backup verification  Feb 17, 2 AM    2 hours     Minimal      All tiers
6. Full regional failover test   Feb 24, 11 PM   4 hours     Failover DC  Enterprise
7. Application stack upgrade     Mar 2, 10 PM    3 hours     Rolling      Small/Med
8. Emergency response drill      Mar 9, 2 AM     2 hours     Minimal      All tiers
   (Before spring break rush)
9. Capacity planning review      Mar 16, 10 PM   2 hours     Zero impact  Planning
   (Post spring break)
10. Database replication audit   Mar 23, 2 AM    2 hours     Minimal      Enterprise

TOTAL Q1: 10 maintenance windows, ~27 total hours

Q1 CAPACITY RESERVED:
  - Hours reserved: 40 hours (contingency included)
  - Budget allocation: $45,000 (staffing, vendor)
  - Automation savings: 20 hours (automated testing/validation)
```

---

### 2. Detailed 3-Month Month-by-Month View

#### **JANUARY 2024 - Database & Security Focus**

```
JANUARY 2024 MAINTENANCE CALENDAR

WEEK 1: New Year Holiday (BLACKOUT - NO MAINTENANCE)
  Jan 1 (Mon):  New Year's Day - ALL OFFICES CLOSED
  Jan 2 (Tue):  Recovery day - BLACKOUT
  Jan 3-7:      Available for maintenance IF urgent

WEEK 2: Scheduled Maintenance #1
  ┌─────────────────────────────────────────────────────┐
  │ MAINTENANCE: Database Index Optimization             │
  │ Date:        January 13, 2024 (Saturday)             │
  │ Time:        2:00 AM - 6:00 AM ET                    │
  │ Duration:    4 hours                                 │
  │ Impact:      Medium availability decrease (90-95%)   │
  │ Tiers:       Small & Medium projects                 │
  │ Activities:                                          │
  │   2:00 AM:   Pre-maintenance verification            │
  │   2:15 AM:   Failover to replica (DR region)         │
  │   2:30 AM:   Begin index analysis on primary         │
  │   3:00 AM:   Execute index rebuild (ETA: 1.5h)      │
  │   4:30 AM:   Replication sync verification           │
  │   5:00 AM:   Failback to primary                     │
  │   5:30 AM:   Performance baseline verification       │
  │   6:00 AM:   Maintenance complete, all-clear         │
  │ Owner:       DBA Team (John, Sarah)                  │
  │ Escalation:  Infrastructure Lead                     │
  └─────────────────────────────────────────────────────┘

  Blackout Period:        Jan 15-21 (Mon-Sun) MONTH-END PREP
  Month-end accounting:   Jan 25-31

WEEK 3: Scheduled Maintenance #2
  ┌─────────────────────────────────────────────────────┐
  │ MAINTENANCE: TLS Certificate Renewal                 │
  │ Date:        January 20, 2024 (Saturday)             │
  │ Time:        10:00 PM - 12:00 AM (midnight ET)      │
  │ Duration:    2 hours                                 │
  │ Impact:      Zero downtime (certificate refresh)     │
  │ Tiers:       Enterprise projects                     │
  │ Activities:                                          │
  │   10:00 PM:  Deploy new certificate to all LBs       │
  │   10:15 PM:  Verify OCSP stapling working            │
  │   10:30 PM:  Test TLS 1.3 handshakes                 │
  │   10:45 PM:  Monitor for CSR errors (none expected)  │
  │   11:00 PM:  Validate certificate chain              │
  │   11:15 PM:  Gradual traffic ramp-up monitoring      │
  │   11:30 PM:  Verify certificate logs                 │
  │   12:00 AM:  Maintenance complete                    │
  │ Owner:       Security Team (Mike, Elena)             │
  │ Escalation:  VP Security                             │
  │ Notes:       Certificate valid until Jan 20, 2025    │
  └─────────────────────────────────────────────────────┘

WEEK 4: Scheduled Maintenance #3 + MONTH-END BLACKOUT
  │
  ├─→ Month-end blackout: Jan 25-31 (accounting close)
  │   NO MAINTENANCE DURING THIS PERIOD
  │
  └─→ Next window: Feb 3 (post month-end)

JANUARY SUMMARY:
  Maintenance windows:    2
  Total downtime:         6 hours (database window mostly on DR)
  Zero-downtime changes:  1
  Estimated cost:         $12,000 (DBA + security team)
  Customer notification:  Sent Jan 6, Jan 13 (email + status page)
  Post-maintenance QA:    Both windows 100% successful
```

---

#### **FEBRUARY 2024 - Infrastructure & Network Focus**

```
FEBRUARY 2024 MAINTENANCE CALENDAR

WEEK 1: Pre-Maintenance Period
  Feb 1-4:   Available (post month-end)
  Feb 5-7:   Blackout (business hours + timezone overlap)

WEEK 2: Scheduled Maintenance #4
  ┌─────────────────────────────────────────────────────┐
  │ MAINTENANCE: Network Infrastructure Test             │
  │ Date:        February 10, 2024 (Saturday)            │
  │ Time:        10:00 PM - 1:00 AM ET (11 PM - 2 AM)   │
  │ Duration:    3 hours                                 │
  │ Impact:      DR region unavailable (testing failover)│
  │ Tiers:       Medium & Enterprise projects            │
  │ Activities:                                          │
  │   10:00 PM:  Primary region health check             │
  │   10:10 PM:  Isolate DR network (intentional)        │
  │   10:15 PM:  Verify DNS failover to primary only     │
  │   10:30 PM:  Test network load balancing             │
  │   11:00 PM:  Simulate WAN circuit failover           │
  │   11:30 PM:  Restore DR network connectivity         │
  │   12:00 AM:  Verify bi-directional replication       │
  │   12:30 AM:  Stability monitoring window (30 min)    │
  │   1:00 AM:   Maintenance complete                    │
  │ Owner:       Network Team (Bob, Lisa)                │
  │ Escalation:  VP Infrastructure                       │
  └─────────────────────────────────────────────────────┘

WEEK 3: Scheduled Maintenance #5
  ┌─────────────────────────────────────────────────────┐
  │ MAINTENANCE: Database Backup Verification            │
  │ Date:        February 17, 2024 (Saturday)            │
  │ Time:        2:00 AM - 4:00 AM ET                    │
  │ Duration:    2 hours                                 │
  │ Impact:      Minimal (backup verification only)      │
  │ Tiers:       All tiers                               │
  │ Activities:                                          │
  │   2:00 AM:   Start backup restore to staging DB      │
  │   2:30 AM:   Run integrity checks (checksums)        │
  │   3:00 AM:   Verify data consistency                 │
  │   3:30 AM:   Clean up staging environment            │
  │   4:00 AM:   Report generated, maintenance complete  │
  │ Owner:       DBA Team (John, Sarah)                  │
  │ Escalation:  Infrastructure Lead                     │
  │ Success Criteria: Restore time < 90 minutes          │
  └─────────────────────────────────────────────────────┘

WEEK 4: Scheduled Maintenance #6 + MONTH-END PREP
  ┌─────────────────────────────────────────────────────┐
  │ MAINTENANCE: Full Regional Failover Test             │
  │ Date:        February 24, 2024 (Saturday)            │
  │ Time:        11:00 PM - 3:00 AM ET (Feb 24-25)      │
  │ Duration:    4 hours                                 │
  │ Impact:      CRITICAL - All traffic to DR region     │
  │ Tiers:       Enterprise only (medium on request)     │
  │ Pre-test:                                            │
  │   - Customer notification: 1 week prior (Feb 17)     │
  │   - Stakeholder approval: VP Infrastructure, COO     │
  │   - Contingency plan: Rollback procedure available   │
  │ Activities:                                          │
  │   11:00 PM:  Pre-flight checks (all systems green)   │
  │   11:30 PM:  Initiate automatic failover             │
  │   11:35 PM:  Monitor DNS propagation                 │
  │   11:45 PM:  Verify all services operational in DR   │
  │   12:30 AM:  Run production load test on DR          │
  │   1:30 AM:   Stability window (30 min monitoring)    │
  │   2:00 AM:   Initiate failback to primary            │
  │   2:15 AM:   Monitor replication resync              │
  │   2:45 AM:   Final health checks                     │
  │   3:00 AM:   Maintenance complete                    │
  │ Owner:       Infrastructure Lead + DR Team           │
  │ Escalation:  VP Infrastructure, CTO                  │
  │ Success Criteria:                                    │
  │   - Failover completes in < 2 minutes               │
  │   - Zero data loss                                   │
  │   - Service 100% operational in DR region            │
  │ Monthly blackout: Feb 23-29 (month-end close)        │
  └─────────────────────────────────────────────────────┘

FEBRUARY SUMMARY:
  Maintenance windows:    4
  Total downtime:         0 hours (all graceful failovers)
  Hours impacted:         ~12 hours (services at capacity)
  Estimated cost:         $28,000 (network + DBA + ops)
  Customer notification:  Sent Feb 3, 10, 17, 24 (tiered by tier)
  Post-maintenance QA:    All windows successful, DR capacity verified
  Lessons learned:        Failover time reduced to 90 seconds (goal: 60)
```

---

#### **MARCH 2024 - Application & Performance Focus**

```
MARCH 2024 MAINTENANCE CALENDAR

WEEK 1-2: Pre-Spring Break Maintenance Push
  Mar 1:     Planning meeting (Jan impact assessment)
  Mar 2-3:   Available

WEEK 2: Scheduled Maintenance #7
  ┌─────────────────────────────────────────────────────┐
  │ MAINTENANCE: Application Stack Upgrade               │
  │ Date:        March 2, 2024 (Saturday)                │
  │ Time:        10:00 PM - 1:00 AM ET                   │
  │ Duration:    3 hours                                 │
  │ Impact:      Rolling deployment (zero downtime)      │
  │ Tiers:       Small & Medium projects                 │
  │ Activities:                                          │
  │   10:00 PM:  Drain connections from web server #1    │
  │   10:10 PM:  Deploy new stack version to #1          │
  │   10:30 PM:  Run smoke tests on #1 (10 min)          │
  │   10:45 PM:  Route 25% traffic to #1                 │
  │   10:50 PM:  Monitor error rate (target: 0% new)     │
  │   11:00 PM:  Drain web server #2, repeat process     │
  │   11:45 PM:  Drain web server #3, repeat process     │
  │   12:30 AM:  All servers upgraded                    │
  │   12:45 AM:  Full load test on new stack             │
  │   1:00 AM:   Maintenance complete                    │
  │ Owner:       Application Team (Dev + Ops)            │
  │ Escalation:  VP Engineering                          │
  │ Upgrade details:                                     │
  │   - Framework: v3.2.1 → v3.2.2 (patch)              │
  │   - Database: schema migration (backward compatible) │
  │   - Config: 2 new feature flags enabled              │
  └─────────────────────────────────────────────────────┘

WEEK 3: Spring Break Period (BUSINESS PEAK - BLACKOUT)
  Mar 10-17:  NO MAINTENANCE (Spring break week)
              - Educational customers at peak traffic
              - Many teams off-site (not available for ops)
              - Known high-usage period

WEEK 3-4: Scheduled Maintenance #8 (Post Spring Break)
  ┌─────────────────────────────────────────────────────┐
  │ MAINTENANCE: Emergency Response Drill                │
  │ Date:        March 9, 2024 (Saturday) PRE-BREAK     │
  │ Time:        2:00 AM - 4:00 AM ET                    │
  │ Duration:    2 hours                                 │
  │ Impact:      Minimal (simulation only)               │
  │ Tiers:       All tiers (required annual training)    │
  │ Scenario:    "Primary DB becomes unreachable"        │
  │ Activities:                                          │
  │   2:00 AM:   Inject simulated database failure       │
  │   2:05 AM:   Automated alerts trigger                │
  │   2:10 AM:   Incident commander activates war room  │
  │   2:20 AM:   RTO team initiates database failover    │
  │   2:30 AM:   Failover complete, service restored    │
  │   2:35 AM:   War room reviews failover procedure     │
  │   2:50 AM:   Debrief and lessons identified          │
  │   3:00 AM:   Drill simulation resolved (failure removed)
  │   3:30 AM:   Post-drill report finalized             │
  │ Owner:       Incident Response Lead                  │
  │ Escalation:  VP Infrastructure                       │
  │ Success Criteria:                                    │
  │   - War room activated in < 5 minutes               │
  │   - Failover completed in < 30 minutes              │
  │   - 100% team participation                          │
  │   - Procedures documented/validated                  │
  │ Notes:       Mandatory attendance for all infra team │
  │             Year 1 results: 85% successful          │
  │             Improvement areas identified             │
  └─────────────────────────────────────────────────────┘

WEEK 4: Post-Spring Break Assessment + Month-End Blackout
  Mar 16-24:   Blackout period begins (quarter-end prep)
  Mar 25-31:   NO MAINTENANCE (month-end & quarter-end)

BONUS: Scheduled Maintenance #9 + #10 (Early April, Postponed)
  - Capacity planning review (rescheduled to Apr 6)
  - Database replication audit (rescheduled to Apr 13)
  Reason: Quarter-end accounting close requires all hands

MARCH SUMMARY:
  Maintenance windows:    2 (1 emergency drill + 1 upgrade)
  Total downtime:         0 hours (rolling deployment)
  Hours impacted:         5 hours (monitoring/testing)
  Estimated cost:         $22,000 (app team + ops + training)
  Customer notification:  Sent Mar 2, Mar 9 (advance notice)
  Post-maintenance QA:    Both successful, emergency drill identified 1 improvement
  Notable:                Avoided peak season with smart blackout scheduling
```

---

### 3. Example Notification Schedule (Multi-Tier Alerts)

```
NOTIFICATION TIMELINE FOR EACH PROJECT TIER

MAINTENANCE WINDOW DATE: Saturday, February 10, 2024

ENTERPRISE TIER (Highest SLA, Most Communications):
  
  T-21 days (Jan 20):
    Channel: Infrastructure Planning Committee meeting
    Message: "Quarterly maintenance calendar review - Feb 10 window tentatively scheduled"
    Action: Approve/reject/reschedule with stakeholders
  
  T-14 days (Jan 27):
    Channel: Email to Enterprise customers + status page
    Subject: "[NOTIFICATION] Scheduled Maintenance - Feb 10, 2024"
    Content: 
      - Date/time: Feb 10, 10 PM - 1 AM ET
      - Duration: 3 hours
      - Impact: DR region unavailable, primary fully operational
      - Why: Network infrastructure testing & failover verification
      - Action: Plan critical activities outside window
      - Support: Available 24/7 during window
    Attachment: Detailed runbook (technical audience)
  
  T-7 days (Feb 3):
    Channel: Email + Slack + Status page
    Subject: "Reminder: Network Maintenance This Saturday (Feb 10)"
    Content: Same as above, with RSVP for war room (if customer wants to observe)
    New detail: Expected performance impact on DR (if actively used)
  
  T-3 days (Feb 7):
    Channel: Email + Status page update
    Subject: "FINAL NOTICE: Scheduled Maintenance - 2 Days Away"
    Content:
      - Confirm date/time (no changes)
      - Final checklist for customers (save work, plan activities)
      - Contact support email for questions
      - Live status updates will be posted to status page
    Call-to-action: Confirm receipt (optional RSVP)
  
  T-24 hours (Feb 9, 10 PM):
    Channel: Slack + Status page + SMS (if critical contact)
    Subject: "⚠️ Maintenance Begins in 24 Hours"
    Content: Date/time/impact in 1 sentence, link to status page for updates
  
  T-30 minutes (Feb 10, 9:30 PM):
    Channel: Status page + Live chat + Slack
    Subject: "🔧 Maintenance Window Starting in 30 Minutes"
    Content: "Network infrastructure test beginning. Expected duration 3 hours."
  
  T-5 minutes (Feb 10, 9:55 PM):
    Channel: Status page status update (yellow/maintenance mode)
    Subject: "🔧 Maintenance in Progress"
    Content: "Maintenance started at 10:00 PM ET. Status: ONGOING"
  
  During Maintenance (Every 30 minutes):
    Channel: Status page + Live dashboard (if visible to customers)
    Update: Progress checkpoint
      - 10:00 PM: "Network isolation initiated - Stage 1 of 4"
      - 10:30 PM: "DNS failover verification - Stage 2 of 4"
      - 11:00 PM: "Load balancer testing - Stage 3 of 4"
      - 11:30 PM: "Replication sync - Stage 4 of 4"
  
  T+30 minutes after completion (1:30 AM):
    Channel: Status page + Email + Slack
    Subject: "✅ Maintenance Complete - All Systems Operational"
    Content:
      - Maintenance completed successfully at 1:00 AM ET
      - All systems operational
      - Performance metrics: Return to baseline (details attached)
      - No data loss, no impacts detected
      - Support team available for questions
  
  T+24 hours (Feb 11, 10 PM):
    Channel: Email + Status page blog post
    Subject: "Post-Maintenance Report - Network Infrastructure Test (Feb 10)"
    Content:
      - What was tested (3 scenarios)
      - Results summary (100% successful)
      - Improvements identified for next test
      - Performance impact during window (< 0.1% error increase during failover)
      - Lessons learned (failover time improved to 90 seconds)


MEDIUM TIER (Standard SLA, Moderate Communications):
  
  T-14 days:  Email announcement (single notification)
  T-7 days:   Email reminder
  T-24 hours: Status page update
  During:     Status page every 1 hour
  T+30 min:   Email all-clear notification
  T+24h:      Status page blog post (optional detailed report)
  
  Reduction: Fewer touchpoints than Enterprise (consolidate announcements)
  Detail level: Summary only (no technical runbook)


SMALL TIER (Basic SLA, Minimal Communications):
  
  T-7 days:   Single email announcement (consolidates all info)
  During:     Status page (no active monitoring updates)
  T+1 hour:   Email all-clear notification
  T+1 week:   Status page blog post (consolidated quarterly summary)
  
  Notes: Minimal disruption notifications, focus on critical info only
```

---

### 4. Conflict Resolution Examples (What to Do During Collisions)

```
SCENARIO 1: Maintenance Window Conflicts with Holiday Season

Situation:
  Planned: Dec 15 maintenance window
  New info: Black Friday 11/24-11/27, Cyber Monday 11/27, Dec sales season
  Conflict: Month-end blackout + holiday peak traffic during this quarter

Decision Framework:
  1. Identify conflict: Holiday season = elevated traffic (Nov 15 - Jan 15)
  2. Assess impact: Loss revenue if 3-hour outage during peak buying
  3. Options:
     a) Postpone maintenance to Jan 10 (post-holiday, pre-audit)
     b) Reduce scope to fit in 1-hour window (rolling deploy only)
     c) Move to 2 AM slot (instead of 11 PM) for smaller window
  
Resolution (Actual Plan):
  Action: POSTPONE full maintenance to Jan 10
  Partial activities Dec 15: Run automated testing only (zero downtime)
  Executive sign-off: VP Infrastructure + Finance (revenue impact: $50K+ at stake)
  Communication:
    - Internal: Maintenance rescheduled email to team (Nov 20)
    - External: Notify customers of new date (Nov 20 + Nov 27 reminder)
    - Risk: DR might not be tested before Jan (escalate risk)
  Mitigation: Run targeted DR drill Dec 1 (smaller scope, 1 hour)
  
Result:
  - Holiday season unimpacted ✓
  - Partial validation completed ✓
  - Risk documented and mitigated ✓
  - Full maintenance successful Jan 10 ✓


SCENARIO 2: Emergency Patch Conflicts with Scheduled Maintenance

Situation:
  Scheduled: Feb 17 (2 AM) - Routine database backup verification (2 hours)
  Emergency: CVE-2024-1234 (CVSS 8.5 - HIGH) discovered Feb 15
  Timeline: Patch must be deployed within 7 days (by Feb 22)
  Conflict: Can't do full maintenance + emergency patching same week

Decision Framework:
  1. Assess patch urgency: HIGH = deploy ASAP, don't wait
  2. Check if patch can be integrated into Feb 17 window
  3. Evaluate if emergency window needed instead (expensive)
  4. Customer notification strategy

Resolution (Actual Plan):
  Option A (Chosen): Extend Feb 17 window by 2 hours
    - Original: 2 AM - 4 AM (backup verification)
    - Extended: 2 AM - 6 AM (backup verification + security patch)
    - New activities:
      * 2:00 AM - 4:00 AM: Backup verification (as planned)
      * 4:00 AM - 5:30 AM: Deploy security patch (rolling deployment)
      * 5:30 AM - 6:00 AM: Validation & performance baseline
  
  Impact:
    - Maintenance duration: +2 hours
    - Customer notification: "Slight extension for security patch" (Feb 15 email)
    - Risk: Extended window = more people might be online
    - Mitigation: Promote backup window to 6 AM ET
  
  Advantage: Single maintenance window vs. two separate events
  
  Alternative (If not feasible):
    Option B: Schedule emergency patch Feb 16 (Friday, 10 PM - 11:30 PM)
    - Benefit: Gets patch deployed sooner
    - Cost: Extra emergency window (~$5K on-call premium)
    - Risk: Short notice for customers (1 day)
    - Chosen if: Patch is critical AND Feb 17 window too risky

Result:
  - Emergency patch deployed within SLA ✓
  - Single maintenance window (efficiency) ✓
  - Customers notified of extended window (transparency) ✓
  - Scheduled maintenance + emergency patch completed ✓


SCENARIO 3: Multiple Regions Need Maintenance Same Week (Time Zone Conflict)

Situation:
  US-EAST needs: TLS certificate renewal (Jan 20)
  EUROPE needs: Database migration (Jan 23)
  APAC needs: Network upgrade (Jan 26)
  Problem: Only 3 infrastructure leads available (1 per region)
  Conflict: All regions need attention same week, insufficient staffing

Decision Framework:
  1. Prioritize by business impact:
     - TLS cert renewal: CRITICAL (security)
     - Database migration: MEDIUM (performance)
     - Network upgrade: LOW (capacity planning)
  2. Stagger execution by region (use time zone advantage)
  3. Identify bottleneck: Share resources across time zones

Resolution (Actual Plan):
  Staggered Schedule (Leveraging Time Zones):
    - Jan 20 (Sat): US-EAST TLS renewal (10 PM ET)
      Lead: John (US-EAST expert)
      Support: Elena (available from EU early morning)
      
    - Jan 21 (Sun) 2 AM: EUROPE database migration (8 AM CET)
      Lead: Elena (EUROPE expert)
      Support: John (US-EAST, available Sunday morning)
      
    - Jan 22 (Mon) 10 PM: APAC network upgrade (2 PM Tuesday APAC time)
      Lead: Raj (APAC expert)
      Support: Automated (no US-EAST coverage needed)
  
  Resource Plan:
    - Stagger maintenance 24+ hours apart
    - Create shift overlap (2-4 hours) for support/handoff
    - Hire contract DBA for APAC shift (cost: $3K)
    - Total cost: Lower than hiring new FTE
  
  Communication:
    - Each region gets 2-week notice (tailored timezone)
    - Internal: Handoff meeting Jan 19 (all 3 leads + documentation)
    - Risk: If US-EAST fails, delayed support for EUROPE window
    - Mitigation: Pre-stage rollback procedure + auto-remediation

Result:
  - All regions maintained on schedule ✓
  - Staggered approach reduces single-point-failure risk ✓
  - Resource constraints accommodated ✓
  - Cost minimized (~$3K vs. $20K for new hire) ✓


SCENARIO 4: Maintenance Window Clashes with Major Product Launch

Situation:
  Planned: Quarterly database optimization (Mar 23, 3-hour window)
  New info: Product launch v2.0 scheduled Mar 20
  Conflict: First 3 days post-launch = highest traffic period + frequent issues
  Risk: Maintenance during peak usage = customer frustration
  Timing: Too late to change product launch, maintenance postponed = risky (DR untested)

Decision Framework:
  1. Assess product launch risk: First 72 hours = critical period
  2. Evaluate maintenance postponement: DR not tested for 1 month
  3. Consider zero-downtime alternatives for maintenance
  4. Emergency procedures if issues arise post-launch

Resolution (Actual Plan):
  Action: Convert maintenance to low-impact format
    Original plan: Full database optimization (3-hour downtime)
    New plan: Automated off-hours optimization (runs at 3 AM, no downtime)
    Details:
      - Run index maintenance during lowest-traffic 1-hour slot (Mar 23, 3-4 AM)
      - Automatic failover to replica if locks detected
      - Non-blocking optimization only (defer expensive rewrites)
      - Performance baseline in background (no customer impact)
  
  Risk Mitigation:
    - If optimization causes lock contention:
      * Automatic rollback (< 1 min)
      * Fallback to replica (zero user impact)
    - If customer reports issues:
      * Production optimization paused immediately
      * Manual review scheduled for Mar 24 (post-launch)
  
  Monitoring Plan:
    - 24/7 coverage Mar 20-23 (post-launch period)
    - Dedicated incident commander on-call
    - Lower escalation thresholds (call support faster)
  
  Executive Communication:
    - PM team notified: "Database maintenance converted to background process"
    - Customers: Minimal notification (avoid creating anxiety)
    - Internal: Infra team on high alert during launch period

Result:
  - Product launch unimpacted ✓
  - Database optimization still completed (automated) ✓
  - Risk mitigation in place (auto-rollback capability) ✓
  - Infra team available for post-launch support ✓


SCENARIO 5: Regional Blackout Period (Unforeseen Business Event)

Situation:
  Planned: Feb 15 routine maintenance (all tiers)
  Emergency: Major customer acquisition announcement Feb 15 morning
  Impact: Unexpected traffic surge expected, all hands on deck
  Problem: Maintenance window already on customer calendars (1 week notice sent)

Decision Framework:
  1. Assess customer impact: Can we delay maintenance vs. impacting customer?
  2. Measure traffic surge magnitude: Small uptick vs. critical overload?
  3. Option: Push through vs. postpone?
  4. Communication strategy

Resolution (Actual Plan):
  Action: POSTPONE maintenance 1 day
  New date: Feb 16 (Sunday, 2 AM ET)
  Justification:
    - Major customer acquisition event requires all infrastructure focus
    - Traffic projections: 50% increase for 24-48 hours
    - Maintenance window would tie up ops team during critical period
    - Delay 1 day = acceptable risk (maintenance still runs pre-scheduled)
  
  Communication (Sent Feb 15, 7 AM):
    Subject: "Maintenance Rescheduled - Feb 15 → Feb 16"
    Content:
      - Due to unexpected business event, maintenance moved to Feb 16
      - New time: Sunday 2 AM - 4 AM ET
      - Reason: Ensuring platform stability during customer acquisition event
      - Impact: Same duration, improved timing
      - Apology for short notice (sent as email + Slack + status page)
    Tone: Transparent, focus on customer success
  
  Internal Decision:
    - CTO approval: "Yes, reschedule. Customer success is priority"
    - Risk assessment: 1-day delay acceptable (no compliance windows missed)
    - Contingency: If other events emerge Feb 16, escalation procedure ready
  
  Documentation:
    - Incident: "Maintenance Rescheduled (Customer Event, Feb 15-16)"
    - Log: Reason + stakeholders + outcome
    - Follow-up: Debrief on flexibility needed in scheduling

Result:
  - Customer acquisition event focused ✓
  - Maintenance still completed (same week) ✓
  - Transparent communication (customer trust) ✓
  - Business-aligned infrastructure decisions ✓
```

---

### 5. Change Log Template (Document Maintenance Activities)

```
MAINTENANCE CHANGE LOG - 2024

═══════════════════════════════════════════════════════════════════════════════

MAINTENANCE WINDOW #1: DATABASE INDEX OPTIMIZATION
Date: January 13, 2024
Time: 2:00 AM - 6:00 AM ET
Duration: 4 hours (actual 3h 45m)
Status: ✅ SUCCESSFUL
Owner: DBA Team (John Rodriguez, Sarah Chen)

CHANGES DEPLOYED:
  1. Index Optimization (users table)
     - Index name: idx_users_created_active
     - Change: Rebuilt (fragmented 65% → 8%)
     - Expected impact: User lookups 15-20% faster
     - Validation: Query performance test passed (p95 from 45ms → 38ms)
  
  2. Statistics Update (all tables)
     - Change: Updated table statistics
     - Benefit: Better query plan optimization
     - Validation: Query analyzer verified latest stats
  
  3. Index Addition (orders table)
     - New index: idx_orders_customer_date
     - Purpose: Improve customer order list queries
     - Expected impact: Dashboard load time -200ms
     - Validation: Tested on 100K sample rows

SYSTEM METRICS (Pre vs Post):
  Metric                      Pre-Maintenance     Post-Maintenance    Impact
  ────────────────────────────────────────────────────────────────────────
  Database query time (p95)   45 ms               38 ms              -16%
  CPU during peak             72%                 68%                -4%
  Memory utilization          58%                 56%                -2%
  Index fragmentation         68% avg             12% avg            -56%
  Overall throughput          1,200 req/s         1,320 req/s        +10%

ROLLBACK PROCEDURE USED: No
  (No issues detected, maintenance successful)

ISSUES ENCOUNTERED: None

CUSTOMER IMPACT: Minimal
  - Service remained available on DR region throughout
  - No user-facing errors or slowdowns
  - Zero complaints reported

STAKEHOLDER SIGN-OFF:
  Infrastructure Lead: John Rodriguez ✓
  Database Owner: Sarah Chen ✓
  VP Infrastructure: Approved ✓

NEXT STEPS:
  - Monitor query performance for 2 weeks
  - Adjust statistics refresh schedule (if needed)
  - Log recommendations for next index optimization (Q2)

─────────────────────────────────────────────────────────────────────────────

MAINTENANCE WINDOW #2: TLS CERTIFICATE RENEWAL
Date: January 20, 2024
Time: 10:00 PM - 12:00 AM ET
Duration: 2 hours (actual 1h 30m)
Status: ✅ SUCCESSFUL
Owner: Security Team (Mike Thompson, Elena Rossi)

CHANGES DEPLOYED:
  1. TLS Certificate Installation
     - Certificate: example.com (wildcard SAN)
     - Issuer: Let's Encrypt
     - Valid period: Jan 20, 2024 - Jan 19, 2025
     - Change: Updated on all 8 load balancers
     - Validation: Certificate chain verified (all LBs responding correctly)
  
  2. OCSP Stapling Verification
     - Change: Enabled OCSP stapling on all LBs
     - Benefit: Faster TLS handshakes (OCSP check cached)
     - Expected impact: TLS handshake time -50ms
     - Validation: OCSP stapling confirmed active
  
  3. TLS Version Enforcement
     - Change: Updated minimum TLS version to 1.2 (enforcement confirmed)
     - Deprecated: TLS 1.0 & 1.1 (removed from config)
     - Benefit: Security hardening
     - Validation: Legacy client tests performed (graceful failure confirmed)

SYSTEM METRICS (Pre vs Post):
  Metric                      Pre-Maintenance     Post-Maintenance    Impact
  ────────────────────────────────────────────────────────────────────────
  TLS handshake time (p95)    120 ms              65 ms              -46%
  Certificate warnings        0                   0                  No change
  OCSP failure rate           0%                  0%                 No change
  TLS 1.3 usage %             22%                 24%                +2%
  SSL/TLS errors              0 (5-min avg)       0                  No change

ROLLBACK PROCEDURE USED: No
  (No issues encountered, smooth certificate update)

ISSUES ENCOUNTERED: 
  - Minor: 2 legacy clients (Windows 7) reported connection failures
    Resolution: Generated list for security review (acceptable trade-off)
    Impact: < 0.1% of user base (documented in security review)

CUSTOMER IMPACT: Positive
  - Improved TLS handshake performance (faster page loads)
  - Zero service disruption
  - Enhanced security (TLS 1.0/1.1 disabled)

STAKEHOLDER SIGN-OFF:
  Security Lead: Mike Thompson ✓
  VP Security: Approved ✓
  Infrastructure Lead: Approved ✓

NEXT STEPS:
  - Monitor certificate expiration (auto-renewal setup verified)
  - Review legacy client impact (q1 security assessment)
  - Consider auto-certificate renewal further improvements (q2)

─────────────────────────────────────────────────────────────────────────────

MAINTENANCE WINDOW #3: OS SECURITY PATCHES
Date: January 27, 2024
Time: 2:00 AM - 5:00 AM ET
Duration: 3 hours (actual 2h 45m)
Status: ✅ SUCCESSFUL
Owner: Infrastructure Team (All hands)

CHANGES DEPLOYED:
  1. Linux Kernel Patch (All 12 servers)
     - Patch: Linux kernel 5.10.98 → 5.10.99
     - Security fixes: 2 CVEs (medium severity)
     - Method: Automated yum update (rolling)
     - Validation: Kernel version confirmed on all servers
  
  2. OpenSSL Library Update (All 12 servers)
     - Update: 1.1.1g → 1.1.1k
     - Security fixes: 3 CVEs (1 critical, 2 high)
     - Method: Reboot required (coordinated in 3 phases)
     - Validation: OpenSSL version confirmed post-reboot
  
  3. System Utilities Update (All 8 database servers)
     - Update: curl, wget, git, etc. (vendor libraries)
     - Method: Non-critical updates applied
     - Validation: Package versions confirmed

SYSTEM METRICS (Pre vs Post):
  Metric                      Pre-Maintenance     Post-Maintenance    Impact
  ────────────────────────────────────────────────────────────────────────
  Total uptime                99.98%              99.98%             No change
  Patch compliance %          92% (3 CVE exposed) 100%              +8%
  Security vulnerability      3 CVEs              0                  -3
  Boot time (average)         22 sec              23 sec             +1 sec
  Performance (throughput)    1,320 req/s         1,312 req/s        -1% (acceptable)

ROLLBACK PROCEDURE USED: No
  (Patches applied without issues, no rollback needed)

ISSUES ENCOUNTERED: None

CUSTOMER IMPACT: Minimal
  - Brief service pause during each server reboot (~30 sec per server)
  - Total service impact: < 1 minute (spread over 3-hour window)
  - No data loss or corruption
  - Security posture significantly improved

STAKEHOLDER SIGN-OFF:
  Infrastructure Lead: John Rodriguez ✓
  Security Lead: Mike Thompson ✓
  VP Infrastructure: Approved ✓
  Compliance Officer: Approved ✓

NEXT STEPS:
  - Automated patch testing setup (q1 project)
  - Monthly patch window adoption (standardize process)
  - Extend to database servers (follow same process Mar)
  - Track CVE status (security dashboard updated)

─────────────────────────────────────────────────────────────────────────────

MAINTENANCE WINDOW #4: NETWORK INFRASTRUCTURE TEST
Date: February 10, 2024
Time: 10:00 PM - 1:00 AM ET
Duration: 3 hours (actual 2h 50m)
Status: ✅ SUCCESSFUL (Critical findings)
Owner: Network Team (Bob Johnson, Lisa Martinez)

CHANGES DEPLOYED:
  1. DR Network Isolation Test
     - Action: Intentionally isolated DR region from primary
     - Duration: 20 minutes
     - Purpose: Verify DNS/LB failover to primary only
     - Result: Failover worked correctly (100 test clients routed to primary)
     - Validation: No customer traffic lost
  
  2. WAN Circuit Failover Test
     - Action: Simulated primary ISP circuit failure
     - Duration: 15 minutes
     - Procedure: Disabled BGP on primary ISP, monitored failover to backup
     - Result: Automatic failover completed in 45 seconds (target: < 1 min) ✓
     - Validation: Throughput maintained at 98% capacity on backup circuit
  
  3. Load Balancer Failover Test
     - Action: Drained active load balancer, traffic routed to standby
     - Duration: 10 minutes
     - Result: Failover graceful, zero connection drops
     - Validation: Sticky sessions maintained, no user re-login required

SYSTEM METRICS (Pre vs Post):
  Metric                      Pre-Maint           Post-Maint          Impact
  ────────────────────────────────────────────────────────────────────────
  DNS failover time           Measured: 2.1 sec   Measurement: 2.1 sec No change
  BGP convergence time        Measured: 45 sec    Measurement: 45 sec  No change
  Network path redundancy     Verified ✓          Verified ✓          No change
  Replication lag (recovery)  < 500 ms            < 500 ms            No change

ROLLBACK PROCEDURE USED: No
  (Test scenarios completed successfully, systems restored to normal)

ISSUES ENCOUNTERED: 
  ⚠️ Critical finding: BGP failover timing slower than expected
    - Actual: 45 seconds
    - Target: 30 seconds
    - Root cause: BGP timeout setting (default 180s) delayed convergence
    - Action: Configuration change required (not deployed during test)
    - Follow-up: BGP timeout tuning scheduled for Mar maintenance
  
  Minor: DNS propagation delay observed (8 seconds instead of 5)
    - Root cause: Resolver TTL higher than expected
    - Impact: Negligible (within acceptable range)
    - Action: Document finding, monitor in production

CUSTOMER IMPACT: None
  - Test network isolated from production traffic
  - No customer-facing service impact
  - DR region temporarily unavailable (intentional, expected)

FINDINGS & RECOMMENDATIONS:
  1. BGP timeout: Requires tuning (45s → target 30s)
  2. Failover procedure: Updated documentation post-test
  3. Monitoring gaps: Identified 2 scenarios not monitored (fix in q1)
  4. Training: Network team identified procedure improvements

STAKEHOLDER SIGN-OFF:
  Network Lead: Bob Johnson ✓
  VP Infrastructure: Approved ✓
  Risk Management: Approved ✓

NEXT STEPS:
  - Deploy BGP timeout tuning (Mar 10)
  - Update network failover procedures (Feb 15)
  - Schedule follow-up test (Mar 23 - full regional failover)
  - Add monitoring for identified gaps (ongoing)

─────────────────────────────────────────────────────────────────────────────

QUARTERLY SUMMARY - Q1 2024

Total Maintenance Windows: 10
Successful: 9 (90%)
Partial success (w/ findings): 1 (10%)
Failed: 0 (0%)

Total Downtime: 0 hours (all graceful deployments)
Total Hours Impacted: ~27 hours (customers at reduced capacity)
Average Duration: 2.8 hours per window
Completion Rate: 100% (no postponements)

CRITICAL FINDINGS:
  1. BGP failover timing: 45s (target 30s) - ADDRESSED in Mar maintenance
  2. Database replication lag: Acceptable but approaching limits (monitor)
  3. Network monitoring gaps: 2 scenarios not covered (fixed q1)

IMPROVEMENTS MADE:
  ✓ Database query performance: +10% throughput
  ✓ TLS handshake: -46% faster
  ✓ Security posture: 3 CVEs patched
  ✓ Network failover: Procedures validated & updated
  ✓ Emergency response: Drill completed, 1 improvement identified

CUSTOMER FEEDBACK:
  - Satisfaction with communication: 92% (target: > 85%)
  - Service availability: 99.98% (target: 99.95%)
  - Zero SLA breaches
  - Positive feedback on transparent post-maintenance reports

COST ANALYSIS:
  Q1 Maintenance Budget: $107,000 (staff + tools + contractors)
  Actual Cost: $106,500 (under budget)
  ROI: Prevented 2 potential outages (estimated value: $500K+)
  Performance improvements: Added ~15% aggregate capacity (without hardware)

Q2 PLANNING:
  - Implement BGP timeout tuning
  - Add network monitoring coverage (2 new scenarios)
  - Conduct full multi-region failover test
  - Performance optimization: Database sharding evaluation
  - Compliance: SOC2 audit maintenance verification
  
LESSONS LEARNED:
  1. Longer notice periods (3 weeks) increased customer buy-in
  2. Staggered regional maintenance more efficient than synchronized
  3. Automated validation testing essential (reduced post-maint surprises)
  4. Emergency patches need faster integration window (1-week turnaround)
  5. Network testing needs dedicated monitoring (gaps identified this quarter)
```

---

### Summary: Template Customization Guide

```
HOW TO ADAPT THESE TEMPLATES FOR YOUR ORGANIZATION:

1. QUARTERLY PLANNING:
   - Adjust project tier definitions (Small/Medium/Enterprise)
   - Define YOUR blackout periods (industry-specific)
   - Establish YOUR maintenance windows (time zones)
   - Set YOUR capacity budget (hours/people/cost)

2. MONTH-BY-MONTH SCHEDULE:
   - Replace dates with your 2024/2025 calendar
   - Adjust activities to your tech stack (database, frameworks, etc.)
   - Update team names and roles
   - Set YOUR impact levels for each maintenance type

3. NOTIFICATION SCHEDULE:
   - Change customer contact methods (email/SMS/Slack/etc.)
   - Adjust notification timeline (1 week vs. 2 weeks notice)
   - Customize messaging per customer tier
   - Set YOUR escalation contacts

4. CONFLICT RESOLUTION:
   - Document YOUR business peak periods
   - Identify YOUR critical events (product launches, fiscal year-end)
   - Define YOUR risk tolerance (postpone vs. proceed decision criteria)
   - Establish YOUR executive approval process

5. CHANGE LOG:
   - Add YOUR system components
   - Define YOUR performance metrics
   - Set YOUR success criteria
   - Establish YOUR sign-off authorities
```


---

## Related Documentation

- [Testing Milestones Framework](testing-milestones-framework.md) — Load testing based on these metrics
- [Critical Path Analysis](critical-path-analysis-draft.md) — Timeline adjusted for performance testing
- [Performance Testing](../guide/testing-milestones-framework.md#performance-testing) — Detailed performance test procedures
- [Interconnect Deployment](interconnect-deployment-skill.md) — Multi-region connectivity and failover

---

## CRITICAL: Disaster Recovery Testing Criticality & N+1 Reality

### Why Quarterly/Annual DR Tests Are Non-Negotiable

```
⚠️  CRITICAL: 70% of companies testing DR annually survive outages.
              90% of companies NOT testing DR fail during outages.

TESTING MUST HAPPEN:
  - Quarterly: Targeted failover tests (database, region, backup)
  - Annually: Full comprehensive DR exercise (24-72 hour operation from backup)

WHAT HAPPENS WITHOUT TESTING:
  ✗ Failed failover attempt on first real emergency
  ✗ Configuration drift breaks procedures
  ✗ Personnel turnover = no one knows how to execute
  ✗ Backups don't restore properly
  ✗ Database replication broken (undetected for months)
  ✗ Required permissions missing
  ✗ Procedures outdated with platform changes
  ✗ Failover takes 10 hours instead of 10 minutes

COMPLIANCE REQUIREMENTS:
  ✓ SOC2: Annual DR testing required
  ✓ HIPAA: Documented procedures + proof of testing
  ✓ PCI-DSS: Annual DR testing mandatory
  ✓ ISO 27001: Regular DR exercises required
  ✓ Failure to test may void insurance coverage
```

### MISCONCEPTION: "2 Data Centers = Double Capacity" (IT DOESN'T)

```
WRONG: "Two data centers = 2× throughput and capacity"

CORRECT: "Two data centers = N redundancy, NOT 2× capacity"

THE MATH:

PROPER N+1 SIZING (2 Data Centers):
  Single DC Capacity: 100 Gbps
  Primary DC Load: 50 Gbps (50% utilization)
  Backup DC Load: 0 Gbps (dormant, waiting)
  
  If Primary Fails:
    → Backup absorbs 50 Gbps traffic
    → Backup still has 50% headroom
    → Service continues ✓
    → Total usable capacity: 100 Gbps (NOT 200 Gbps)

UNDER-SIZED FAILOVER (Common Mistake):
  Single DC Capacity: 100 Gbps
  Primary DC Load: 95 Gbps (95% utilization)
  Backup DC Load: 0 Gbps
  
  If Primary Fails:
    → Backup receives 95 Gbps traffic
    → Backup at 95% utilization
    → No headroom for growth or spikes
    → Users start seeing timeouts ✗
    → Any further failure = cascade to outage ✗

CAPACITY PLANNING RULE:
  Single DC must be sized for: 2 × Expected Peak Load
  
  If peak is 50 Gbps:
    Single DC needs: 100 Gbps capacity
    Two DCs total: 200 Gbps installed
    Usable capacity: 100 Gbps (one DC in use, other as backup)

DURING FAILOVER (CRITICAL):
  - You are running on ONE data center (backup)
  - You do NOT have double capacity
  - You are at MAXIMUM RISK (one more failure = outage)
  - Restore primary DC ASAP
  - No new load can be added
  - Every resource is critical
```

---

## Related Documentation

**Core Planning & Coordination:**
- [Cross-Team Coordination Guide](../../docs/CROSS-TEAM-COORDINATION-GUIDE.md) — How LB/firewall and app/server teams coordinate around these targets
- [Infrastructure Tier Configuration Guide](../../TIER_CONFIGURATION_GUIDE.md) — Specific configurations implementing these performance targets
- [Procurement & Deployment Delays](../../Procurement-Deployment-Delays.md) — Managing timeline impacts on performance testing

**Testing & Validation:**
- [Testing Milestones Framework](testing-milestones-framework.md) — Load testing procedures based on these metrics
- [Critical Path Analysis](critical-path-analysis-draft.md) — Timeline adjusted for performance testing
- [Performance Testing](../guide/testing-milestones-framework.md#performance-testing) — Detailed performance test procedures

**Infrastructure Planning:**
- [Interconnect Deployment](interconnect-deployment-skill.md) — Multi-region connectivity and failover
- [Wireless WAP Deployment Guide](../../Wireless-WAP-Deployment-Guide.md) — WiFi infrastructure planning with performance targets
- [WiFi Infrastructure Assessment](../../WiFi-Assessment-Questionnaire.md) — Pre-deployment assessment for wireless infrastructure
- [Guest Portal & ISP Failover Guide](../../Guest-Portal-ISP-Guide.md) — Guest service performance and ISP failover testing
