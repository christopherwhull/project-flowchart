# Bill of Materials & Procurement Plan

## Data Center Network Modernization Project

**Project:** Data Center Network Modernization  
**Timeline:** 20 weeks  
**Total Equipment Budget:** $320,000  
**Contingency (10%):** $32,000  
**Total Project Budget:** $600,000

---

## Procurement Overview

| Metric | Value |
|--------|-------|
| **Equipment Line Items** | 12 major items |
| **Number of Vendors** | 4+ |
| **Lead Time (Longest)** | 8-12 weeks |
| **Procurement Start** | Week 1 |
| **Equipment Arrival Target** | Week 9 |
| **Procurement Risk** | Medium-High |

---

## Bill of Materials by Category

### 1. Core Switching (Arista Networks) — $180,000

| Item | Model | Qty | Unit Cost | Total | Lead Time |
|------|-------|-----|-----------|-------|-----------|
| Core Spine Switch | DCS-7280SE48.6 | 2 | $45,000 | $90,000 | 8 weeks |
| Leaf Switch | DCS-7050SX3-48YC8 | 4 | $18,000 | $72,000 | 8 weeks |
| QSFP28 Transceivers | QSFP28-100G-DR | 24 | $600 | $14,400 | In stock |
| High-Speed Cables | QSFP28 AOC 100m bundle | 12 | $500 | $6,000 | 4 weeks |
| **Subtotal** | | | | **$180,000** | |

**Procurement Notes:**
- Arista typically requires 50% deposit at order
- Request Net 45 payment terms (standard is Net 30)
- Confirm component availability before PO issuance
- Schedule vendor training 4 weeks before pilot

---

### 2. Load Balancing (F5 Networks) — $85,000

| Item | Model | Qty | Unit Cost | Total | Lead Time |
|------|-------|-----|-----------|-------|-----------|
| BIG-IP 12800 vCMP | F5-12800 | 1 | $52,000 | $52,000 | 6 weeks |
| HA Module License | HA License | 1 | $8,000 | $8,000 | Available |
| ATP Subscription (1yr) | ATP License 1yr | 1 | $18,000 | $18,000 | Available |
| Support & Maintenance (1yr) | Standard Support | 1 | $7,000 | $7,000 | Available |
| **Subtotal** | | | | **$85,000** | |

**Procurement Notes:**
- 30% deposit required at order
- Maintenance included with purchase (1 year)
- Request F5 TAM (Technical Account Manager) engagement
- Confirm license activation codes at delivery

---

### 3. Firewall & Security (Palo Alto Networks) — $55,000

| Item | Model | Qty | Unit Cost | Total | Lead Time |
|------|-------|-----|-----------|-------|-----------|
| PA-5440 Firewall | PA-5440 | 2 | $18,000 | $36,000 | 6 weeks |
| Threat Prevention Sub (1yr) | Threat Pkg | 2 | $6,000 | $12,000 | Available |
| HA License | HA License | 2 | $2,500 | $5,000 | Available |
| Support & Maintenance (1yr) | Premium Support | 1 | $2,000 | $2,000 | Available |
| **Subtotal** | | | | **$55,000** | |

**Procurement Notes:**
- 50% deposit requested for HA pair deployment
- Threat Prevention licenses ship with hardware
- Request Palo Alto SE (Solutions Engineer) design review
- Coordinate with security team on content updates

---

### 4. Infrastructure & Cabling — $20,000

| Item | Specifications | Qty | Unit Cost | Total | Lead Time |
|------|---|-----|-----------|-------|-----------|
| Server Racks (42U) | EIA 19" Compliant | 2 | $2,000 | $4,000 | In stock |
| Fiber Optic Cable (OM4) | 1km spool | 2 | $1,500 | $3,000 | 2 weeks |
| Copper Patch Cables (Cat 6A) | 100m bundle | 3 | $600 | $1,800 | 1 week |
| Power Distribution Units | 3-Phase 48A | 2 | $3,500 | $7,000 | 4 weeks |
| UPS Battery Backup | 120kVA 30min | 1 | $4,200 | $4,200 | 6 weeks |
| **Subtotal** | | | | **$20,000** | |

**Procurement Notes:**
- Racks available from internal inventory (reduce lead time)
- Fiber and copper cables can be ordered same-week
- UPS has 6-week lead time — order immediately in Week 1
- Coordinate with facilities team on installation

---

## Procurement Timeline

### Week 1: RFQ Issue (PROJECT START)
- [ ] Issue RFQs to Arista, F5, Palo Alto Networks
- [ ] Issue RFQs to infrastructure/cabling vendors
- [ ] Establish primary vendor contacts
- [ ] Confirm PO approval authority and limits
- [ ] Notify receiving department of incoming shipments
- [ ] Reserve storage space for equipment

**Deliverable:** RFQs issued to all vendors

---

### Week 2: Quotes Received & Reviewed
- [ ] Receive and review all vendor quotes
- [ ] Analyze pricing and terms
- [ ] Conduct competitor benchmarking
- [ ] Negotiate volume discounts and payment terms
- [ ] Request references from vendor accounts
- [ ] Get finance approval on total spend

**Deliverable:** Quote analysis complete, finance approval obtained

---

### Week 3: Purchase Orders Issued
- [ ] Issue POs to all vendors with confirmed specs
- [ ] Confirm lead times in writing
- [ ] Establish delivery dates and addresses
- [ ] Arrange shipping/logistics coordination
- [ ] Request vendor progress updates schedule
- [ ] File POs and payment terms documentation

**Deliverable:** All POs issued, vendor confirmations received

---

### Weeks 4-8: Manufacturing & Shipment Tracking
- [ ] Weekly vendor status calls (Monday mornings)
- [ ] Confirm component sourcing and availability
- [ ] Request mid-point shipment notifications
- [ ] Prepare receiving area and inspection checklist
- [ ] Notify IT ops of estimated arrival dates
- [ ] Arrange for vendor technical support during install

**Deliverable:** Weekly status reports, tracking numbers confirmed

---

### Week 9: Equipment Arrival & Inspection
- [ ] Receive all equipment shipments
- [ ] Unbox and visually inspect for damage
- [ ] Verify part counts against POs
- [ ] Check serial numbers and warranty cards
- [ ] Test equipment for DOA (Dead On Arrival)
- [ ] Store securely until pilot phase

**Deliverable:** Receiving report, inspection checklist completed, inventory recorded

---

## Vendor Management Strategy

### Primary Contacts
| Vendor | Sales Engineer | Account Manager | Support |
|--------|---|---|---|
| Arista Networks | TBD (Week 2) | TBD (Week 2) | +1-800-997-4383 |
| F5 Networks | TBD (Week 2) | TBD (Week 2) | +1-888-882-3123 |
| Palo Alto Networks | TBD (Week 2) | TBD (Week 2) | +1-866-320-4788 |

### Payment Terms Negotiation

| Vendor | Standard Terms | Target Terms | Deposit |
|--------|---|---|---|
| Arista | Net 30 | Net 45 | 50% at order |
| F5 | Net 30 | Net 30 | 30% at order |
| Palo Alto | Net 30 | Net 45 | 50% at order |

**Payment Timing:**
- Week 3: Issue POs with 50% advance payment
- Week 9: Balance due upon delivery/invoice
- Target: Maximize cash flow by pushing payments to 45 days where possible

---

## Risk Mitigation

### Delivery Risk
**Risk:** Global supply chain delays extend equipment lead time  
**Probability:** HIGH  
**Impact:** Project delays, timeline slips to Week 10-11  
**Mitigation:**
- Order in Week 1 (not Week 2 or later)
- Identify backup vendors for critical components
- Request expedited shipping (extra $5K cost if needed)
- Monitor vendor progress weekly with escalation path
- Pre-arrange alternative sourcing if delays detected

### Specification Risk
**Risk:** Incorrect part numbers ordered, receive wrong equipment  
**Probability:** MEDIUM  
**Impact:** Return and replacement, 2-4 week delay  
**Mitigation:**
- Cross-check all SKUs and part numbers with product datasheets
- Have architecture team verify specs before PO issuance
- Request vendor confirmation of exact model/revision
- Include clear rejection criteria in PO
- Document all specifications in writing

### Budget Risk
**Risk:** Equipment costs exceed quote (price fluctuations, expedite fees)  
**Probability:** MEDIUM  
**Impact:** Budget overrun, finance/sponsor escalation  
**Mitigation:**
- Lock pricing in PO (request no-change guarantee)
- Reserve $32K contingency (10%) for price increases
- Negotiate bulk discounts for multiple units
- Avoid expedited shipping unless absolutely necessary
- Track actual spend vs. budget weekly

### Quality Risk
**Risk:** Equipment arrives damaged or DOA (Dead On Arrival)  
**Probability:** LOW  
**Impact:** Return, testing delay, potential 1-2 week replacement  
**Mitigation:**
- Have vendor package for safe transport
- Inspect immediately upon delivery
- Test equipment before acceptance
- Document any damage with photos
- Obtain rapid RMA (Return Merchandise Authorization)

---

## Budget Summary

### Equipment Investment
- **Arista Switching:** $180,000 (56.3%)
- **F5 Load Balancing:** $85,000 (26.6%)
- **Palo Alto Security:** $55,000 (17.2%)
- **Infrastructure & Cabling:** Included in above
- **Subtotal:** $320,000

### Project Budget Allocation
| Category | Amount | % of Total |
|----------|--------|-----------|
| Equipment (this BOM) | $320,000 | 53% |
| Personnel (20 weeks × team) | $220,000 | 37% |
| Professional Services | $40,000 | 7% |
| Training & Certification | $20,000 | 3% |
| **Total Project Budget** | **$600,000** | **100%** |

### Contingency
- **Reserved Contingency (10%):** $32,000
- **Available For:** Expedited shipping, price adjustments, replacements
- **Authority:** Finance VP approval for use

---

## Integration with Project Plan

### Procurement Dependency Chain

```
Week 1: RFQ Issue
  ↓
Week 2: Quotes Received
  ↓
Week 3: POs Issued ← CRITICAL GATE
  ↓
Weeks 4-8: Manufacturing (Parallel with Design Phase)
  ↓
Week 9: Equipment Arrives ← PHASE 3 START GATE
  ↓
Week 10-11: Pilot Build Begins
  ↓
Week 12-16: Production Build & Testing
  ↓
Week 17-20: Operations Handover
```

### Phase Integration

**Phase 1: Govern & Design (Weeks 1-6)**
- Week 1-3: Procurement activities happening in parallel
- Week 4-6: Design finalized while equipment in manufacturing
- Benefit: No design delays waiting for equipment specs

**Phase 2: Authorize Change (Weeks 7-8)**
- Equipment in transit or arriving
- Change Advisory Board can verify specs with equipment
- Receiving area prepared

**Phase 3: Implement & Validate (Weeks 9-16)**
- Week 9: Equipment arrival triggers Phase 3 start
- Weeks 10-16: Build using actual equipment
- Performance baselines established with real hardware

**Phase 4: Transition & Improve (Weeks 17-20)**
- Week 17-18: Warranty and support handover
- Week 20: Vendor invoices processed, project closed

---

## Procurement Success Metrics

✅ **On-Time Delivery:** Equipment arrives by end of Week 9  
✅ **Budget Adherence:** Total cost ≤ $320,000 (before contingency)  
✅ **Quality:** 100% equipment passes inspection, 0 DOA units  
✅ **Documentation:** All warranties, licenses, and serials documented  
✅ **Vendor Support:** TAMs assigned, training scheduled  
✅ **Knowledge Transfer:** Technical staff trained on equipment before go-live  

---

## Next Steps

### This Week
- [ ] Assign procurement lead
- [ ] Confirm receiving capabilities
- [ ] Prepare RFQ templates with detailed specs

### Week 1
- [ ] Issue all RFQs to vendors
- [ ] Establish vendor contact list
- [ ] Set up procurement tracking spreadsheet

### Week 2
- [ ] Receive and evaluate quotes
- [ ] Negotiate pricing and terms
- [ ] Get finance approval

### Week 3
- [ ] Issue purchase orders to all vendors
- [ ] Confirm lead times and delivery dates
- [ ] Notify receiving department

---

## Related Documentation

- [Data Center Modernization Project Plan](data-center-modernization.md)
- [Project Timeline Chart](timeline-chart.md)
- [ITIL 4 Flowchart Templates](../guide/flowchart-templates.md)
- [Network Skills Framework](../networking/skills-framework.md)

---

## Contact Information

**Procurement Lead:** [Name]  
**Finance Approval:** [VP Finance]  
**Receiving Coordinator:** [Name]  
**Equipment Storage Manager:** [Name]  

---

**Document Status:** Reference Example  
**Last Updated:** December 2026  
**Classification:** Internal Use Only  
**Next Review:** Week 2 (Post-Quote Evaluation)
