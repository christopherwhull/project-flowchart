# Network Spares & Inventory Management Skill

## Comprehensive Guide to Network Equipment Inventory Planning

Network equipment inventory management is critical for operational continuity. This guide covers switchport planning, optics spares strategy, and procurement best practices.

---

## 1. Switchport Planning & Capacity Management

### Understanding Switchport Architecture

**Spine-Leaf Topology:**
- **Spine switches:** High-port-count core switches (48-96 ports/switch)
- **Leaf switches:** Access/aggregation switches (48 ports/switch)
- **Port speed:** Typically 100G (can be 25G, 40G, or 400G)
- **Total ports:** Sum of all switch ports across the fabric

### Capacity Planning Formula

```
Total Ports = (Spine Ports × Num Spines) + (Leaf Ports × Num Leaves) + (Other)
Available Ports = Total Ports - Deployed - Reserved Buffer
Reserved Buffer = Total Ports × 10-15%
Utilization % = (Deployed / Available Ports) × 100%
```

### Recommended Port Allocation

| Allocation | % of Total | Purpose |
|-----------|-----------|---------|
| **Deployed** | 50-70% | Current production links |
| **Reserved** | 10-15% | Growth buffer (3-6 months) |
| **Strategic** | 5-10% | Future projects or contingency |
| **Available** | 10-20% | Emergency/unplanned expansion |

### Warning Thresholds

- **🟢 GREEN (< 70%):** Healthy. Plan next expansion at 70%
- **🟡 YELLOW (70-80%):** At capacity. Begin planning immediately
- **🔴 RED (> 80%):** Critical. Restrict new connections

### Capacity Growth Planning

**At current 8% quarterly growth:**

| Month | Current % | Action Required |
|-------|-----------|-----------------|
| Month 0 | 50% | Monitor |
| Month 3 | 58% | Monitor |
| Month 6 | 66% | Begin planning expansion |
| Month 9 | 74% | YELLOW - Procurement starts |
| Month 12 | 83% | RED - Deploy expansion equipment |
| Month 15 | 92% | CRITICAL - Expedite expansion |

---

## 2. Optics Spares Strategy

### Transceiver Types & Selection

#### 100G Transceivers (Primary Deployment)

| Type | Model | Range | Use Case | Failure Rate | Cost |
|------|-------|-------|----------|--------------|------|
| **Short Range (DR)** | 100G-DR | 500m | Rack-to-rack | 0.8%/yr | $600 |
| **Long Range (LR)** | 100G-LR | 10km | Building-to-building | 0.6%/yr | $850 |
| **Multi-Mode (CWDM4)** | 100G-CWDM4 | 2km | Fiber diversity | 0.5%/yr | $750 |

#### 25G Transceivers (Growth/Future)

| Type | Model | Range | Use Case | Failure Rate | Cost |
|------|-------|-------|----------|--------------|------|
| **Short Range (SR)** | 25G-SR | 100m | Access layer | 0.4%/yr | $200 |
| **Long Range (LR)** | 25G-LR | 10km | Extended links | 0.4%/yr | $300 |

### Spares Stock Calculation

**Formula:**
```
Required Spares = (Deployed Units × Failure Rate × Months/12) × Safety Factor

Where:
- Deployed Units = Number of live transceivers
- Failure Rate = Annual failure rate (0.4-0.8%)
- Months = Months of coverage (typically 12)
- Safety Factor = 2-3x (for critical redundancy)
```

**Example for 96× 100G-DR at 0.8% failure rate:**
```
Spare = (96 × 0.008 × 12) × 2.5
      = (96 × 0.096) × 2.5
      = 9.2 × 2.5
      = 23 units recommended
```

### Failure Patterns & MTBF

**Mean Time Between Failures (MTBF) by Type:**

| Transceiver | MTBF Hours | Annual Rate | Expected Failures/192 Units |
|-------------|-----------|-------------|---------------------------|
| 100G-DR | 125,000 | 0.8% | 1.5 |
| 100G-LR | 166,000 | 0.6% | 1.2 |
| 100G-CWDM4 | 200,000 | 0.5% | 1.0 |
| 25G-SR | 250,000 | 0.4% | 0.8 |

**Failure contributors:**
- Temperature cycling (most common)
- Dust/contamination in fiber
- Component age
- Manufacturing defects (rare)

### Strategic Stock Levels

**Tier 1 (Critical):** 20-30% of deployed
- Maintains operations during failures
- Prevents emergency procurement
- Example: 192 deployed = 38-57 spares

**Tier 2 (Healthy):** 10-20% of deployed
- Adequate for normal operations
- Acceptable lead time for reorders
- Example: 192 deployed = 19-38 spares

**Tier 3 (At Risk):** < 10% of deployed
- Vulnerable to supply chain delays
- May require expedited orders
- Risk of downtime if multiple failures

---

## 3. Lead Time & Procurement Strategy

### Lead Times by Vendor & Item

| Vendor | Item | Lead Time | Min Order | Expedite Cost |
|--------|------|-----------|-----------|---------------|
| Arista | 100G-DR | 1-2 days | 1 unit | $0 (in stock) |
| Arista | 100G-LR | 2-3 weeks | 4 units | +$500/unit |
| F5 | 100G Module | 4-6 weeks | 1 unit | +$2,000 |
| Palo Alto | 100G Card | 3-4 weeks | 1 unit | +$1,500 |

### Procurement Timeline

**Strategic Purchasing:**

```
Month 1: Order spares for 12-month coverage
Month 3: Replenish critical items (100G-DR)
Month 6: Review inventory, adjust based on failure patterns
Month 9: Order for next 12-month cycle
Month 12: Annual inventory audit & replanning
```

**Emergency Purchasing:**

```
Scenario: 100G-LR transceiver fails
Normal lead time: 2-3 weeks
Expedited: 3-5 days (additional $500)
Next-day delivery: 1 day (additional $1,500 + air freight)
```

### Vendor Relationships

**Establish with each major vendor:**
- Primary & backup sales contact
- Technical support for troubleshooting
- Priority ordering arrangements
- RMA (Return Merchandise Authorization) process
- Consignment stock options (hold inventory, pay on use)

---

## 4. Inventory Audit & Tracking

### Monthly Inventory Checklist

- [ ] Count physical spares (reconcile to system)
- [ ] Check expiration dates on optics
- [ ] Review failure logs (trends?)
- [ ] Update spare stock forecast
- [ ] Verify vendor inventory for critical items
- [ ] Assess reorder needs

### Tracking Metrics

**Key Performance Indicators (KPIs):**

| Metric | Target | Red Line | Action |
|--------|--------|----------|--------|
| Spare Pool Size | 20-30% | < 10% | Order immediately |
| Average Failure Rate | ≤ 0.8%/yr | > 1.5%/yr | Investigate root cause |
| Mean Time to Replace | ≤ 4 hours | > 8 hours | Improve processes |
| Procurement Lead Time | ≤ 2 weeks | > 4 weeks | Pre-order next time |
| Inventory Accuracy | 99%+ | < 95% | Audit & recount |

### Failure Analysis Template

```
Date: ___________
Port: ___________
Transceiver Type: ___________
Serial Number: ___________
Symptoms: ___________
Root Cause: ___________
Resolution: ___________
Time to Replace: ___________
Replacement Spare Used: ___________
```

---

## 5. Breakout Cable Strategy (Future Growth)

### Breakout Configuration Options

**100G to 25G Breakout:**
```
1 × 100G port → 4 × 25G ports (via breakout cable)
Cost: $200-300 per breakout cable
Benefit: Extend switch life without full replacement
```

**Use Cases:**
- Server density increase (need more 25G connections)
- Future upgrade to 25G access layer
- Cost-effective capacity extension (vs. new switch)

### Implementation Planning

**Phase 1 (Month 6-9):**
- Install breakout cables on pilot switches (Leaf-01, Leaf-02)
- Monitor performance & stability
- Train operations team

**Phase 2 (Month 12-15):**
- Expand to all leaf switches
- Decommission legacy 10G connections
- Increase server connections by 50%

**Phase 3 (Month 18+):**
- Plan 25G leaf deployment
- Migrate to native 25G transceivers
- Decommission breakout cables

---

## 6. Emergency Response Procedures

### Transceiver Failure Response

**When a transceiver fails:**

```
Immediate (0-15 min):
  1. Confirm failure (optical power loss > 30%)
  2. Document port & transceiver info
  3. Alert peer links (may auto-failover)
  4. Check spare pool

Short-term (15 min - 1 hour):
  1. If spare available: Replace immediately
  2. If no spare: Check vendor stock/lead time
  3. Consider traffic redirection
  4. Notify stakeholders if impact

Action (1-24 hours):
  1. Repair/RMA failed transceiver
  2. Replenish spare pool
  3. Order replacement from vendor
  4. Document incident & lessons learned
```

### Emergency Ordering Process

**Authority levels:**
- < $5K: Ops manager (immediate approval)
- $5K-$20K: Director approval (2-hour target)
- > $20K: VP approval (escalation)

**Express procurement:**
```
Call vendor sales: "Emergency order"
  → Authorize expedited shipping
  → Provide credit card for immediate charges
  → Request next-day or same-day delivery
  → Confirm tracking number

Expected cost premium:
  Standard shipping: $0
  Overnight: +$300-500
  Next-day AM: +$1,000-1,500
  Same-day local: +$2,000+
```

---

## 7. Vendor Qualification & Testing

### Pre-Deployment Validation

Before deploying new optics:

1. **Manufacturer verification**
   - Check packaging & serial numbers
   - Verify authenticity (counterfeit check)

2. **Power compliance testing**
   - Optical power output within spec
   - Receiver sensitivity acceptable

3. **Link testing**
   - Connect test pair on bench
   - Verify BER (Bit Error Rate) < 1e-12
   - Run 1-hour stability test

4. **Documentation**
   - Record serial numbers
   - Log test results
   - File warranty information

### Authorized Resellers vs. Gray Market

**Recommended:**
- Purchase from manufacturer directly (warranty honored)
- Authorized resellers (vendor approved, warranty valid)
- Major distributors (Ingram, Arrow, Tech Data)

**Avoid:**
- eBay/marketplace sellers (counterfeit risk)
- Unknown resellers (warranty issues)
- Salvage/refurbished without verification

---

## 8. Cost Optimization

### Bulk Purchase Discounts

**Typical optics pricing (100-unit order):**

| Type | Unit (1-10) | Bulk (100+) | Savings |
|------|------------|-----------|---------|
| 100G-DR | $600 | $450 | 25% |
| 100G-LR | $850 | $600 | 29% |
| 100G-CWDM4 | $750 | $550 | 27% |

**Example savings:**
- Order 50 units × $450 = $22,500
- vs. 50 units × $600 = $30,000
- **Savings: $7,500**

### Volume Agreements

Negotiate with vendors:
- Annual volume commitments (e.g., 200 units/year)
- Tiered pricing (more units = deeper discount)
- Consignment stock arrangements (hold at no cost)
- Priority support & expedite access

---

## 9. Compliance & Warranty

### Warranty & Support Terms

**Standard terms:**
- 1-year warranty (manufacturer defect)
- Technical support: Business hours
- RMA process: 2-4 week turnaround

**Premium terms (negotiate):**
- 3-year warranty
- 24/7 support
- 24-hour replacement
- Advance replacement (ship new before old arrives)

### Documentation Required

Maintain file for each optics batch:
- Purchase order
- Invoice & warranty start date
- Serial numbers
- Test results
- Failure log (if any)
- RMA records

---

## 10. Quick Reference: Stock Level Targets

### By Project Size

**Small Deployment (24-48 units):**
- Spares: 6-12 units (25-50%)
- Budget: $3.6K-7.2K
- Reorder: Monthly

**Medium Deployment (96-192 units):**
- Spares: 19-57 units (20-30%)
- Budget: $11.4K-34.2K
- Reorder: Quarterly

**Large Deployment (384+ units):**
- Spares: 77-115 units (20-30%)
- Budget: $46K-69K
- Reorder: Quarterly

---

## Related Documentation

- [Bill of Materials & Procurement Plan](../examples/procurement-bom.md)
- [Network Switchport & Optics Tracker](https://claude.ai/artifact/6vMHURNeM8NetADkVestq6)
- [Network Skills Framework](skills-framework.md)
- [Project Types (AIA, LLD, DMZ, VPN, Branch)](project-types-advanced.md)

---

## Checklist: Implementing Inventory Management

### Pre-Deployment (Week 1-2)
- [ ] Calculate switchport capacity needs
- [ ] Determine optics spares formula
- [ ] Identify critical vendors
- [ ] Establish procurement authority levels
- [ ] Set up inventory tracking system

### Deployment (Week 3-9)
- [ ] Order spares based on calculations
- [ ] Receive & validate equipment
- [ ] Test all optics before deployment
- [ ] Document serial numbers & warranty
- [ ] Train operations on inventory procedures

### Post-Deployment (Ongoing)
- [ ] Monthly inventory audits
- [ ] Track failure rates & trends
- [ ] Maintain spare pool at 20-30%
- [ ] Quarterly procurement cycle
- [ ] Annual inventory replanning

---

**Last Updated:** December 2026  
**Status:** Reference Documentation  
**Classification:** Internal Use
