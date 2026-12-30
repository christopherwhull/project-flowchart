# Bill of Materials & Procurement Plan

## Data Center Network Modernization Project

**Project:** Data Center Network Modernization  
**Timeline:** 20 weeks  
**Total Equipment Budget:** $320,000  
**Contingency (10%):** $32,000  
**Total Project Budget:** $600,000

---

## Procurement Overview

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;overflow-x:auto;">
  <svg viewBox="0 0 960 220" width="100%" style="max-width:960px;display:block;margin:auto;font-family:Roboto,system-ui,sans-serif;">
    <text x="16" y="24" fill="#4ea1ff" font-size="14" font-weight="700">20-Week Procurement &amp; Delivery Timeline</text>
    <text x="16" y="42" fill="#94a3b8" font-size="11">BOM Approval · Vendor POs · 8–12 Week Lead Time · Staging &amp; Acceptance</text>
    <line x1="210" y1="62" x2="940" y2="62" stroke="#1e293b" stroke-width="1"/>
    <text x="210" y="56" fill="#94a3b8" font-size="10">W1</text>
    <text x="392" y="56" fill="#94a3b8" font-size="10">W5</text>
    <text x="575" y="56" fill="#94a3b8" font-size="10">W10</text>
    <text x="757" y="56" fill="#94a3b8" font-size="10">W15</text>
    <text x="920" y="56" fill="#94a3b8" font-size="10">W20</text>

    <text x="16" y="88" fill="#e2e8f0" font-size="11.5">1. BOM &amp; LLD Signoff</text>
    <rect x="210" y="72" width="146" height="22" rx="5" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="283" y="87" text-anchor="middle" fill="#4ea1ff" font-size="10" font-weight="700">W1–W4 (G1/G2)</text>

    <text x="16" y="122" fill="#e2e8f0" font-size="11.5">2. POs &amp; Lead Time</text>
    <rect x="356" y="106" width="292" height="22" rx="5" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="502" y="121" text-anchor="middle" fill="#ffd43b" font-size="10" font-weight="700">W4–W12 (8–12w Vendor Lead)</text>

    <text x="16" y="156" fill="#e2e8f0" font-size="11.5">3. Staging &amp; CAB</text>
    <rect x="611" y="140" width="182" height="22" rx="5" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="702" y="155" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">W11–W16 (Burn-in)</text>

    <text x="16" y="190" fill="#e2e8f0" font-size="11.5">4. Cutover &amp; Close</text>
    <rect x="793" y="174" width="147" height="22" rx="5" fill="#131a2e" stroke="#38d9a9" stroke-width="1.5"/>
    <text x="866" y="189" text-anchor="middle" fill="#38d9a9" font-size="10" font-weight="700">W16–W20 (Acceptance)</text>
  </svg>
</div>

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;overflow-x:auto;">
  <svg viewBox="0 0 1160 330" width="100%" style="max-width:1160px;display:block;margin:auto;font-family:Roboto,system-ui,sans-serif;">
    <defs>
      <marker id="arr-b-bom" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/></marker>
      <marker id="arr-g-bom" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/></marker>
      <marker id="arr-y-bom" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/></marker>
      <marker id="arr-r-bom" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/></marker>
    </defs>
    <rect x="12" y="10" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="30" y="20" fill="#94a3b8" font-size="10.5">Stage / Build</text>
    <polygon points="122,10 130,16 122,22 114,16" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="138" y="20" fill="#94a3b8" font-size="10.5">Decision Gate</text>
    <line x1="230" y1="16" x2="252" y2="16" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-bom)"/>
    <text x="258" y="20" fill="#38d9a9" font-size="10.5">Approve</text>
    <line x1="322" y1="16" x2="344" y2="16" stroke="#ffd43b" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-y-bom)"/>
    <text x="350" y="20" fill="#ffd43b" font-size="10.5">Rework</text>
    <line x1="408" y1="16" x2="430" y2="16" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arr-r-bom)"/>
    <text x="436" y="20" fill="#ff6b6b" font-size="10.5">Reject</text>

    <rect x="10" y="96" width="104" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="62" y="118" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">BOM &amp; Specs</text>
    <text x="62" y="132" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">$320K CapEx</text>
    <text x="62" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">+10% Cont.</text>
    <line x1="114" y1="126" x2="134" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-bom)"/>

    <polygon points="172,90 208,126 172,162 136,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="172" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 0</text>
    <text x="172" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Budget/CapEx</text>
    <line x1="208" y1="126" x2="236" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-bom)"/>
    <text x="222" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 172 90 L 172 60 L 62 60 L 62 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-bom)"/>
    <text x="117" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="172" y1="162" x2="172" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-bom)"/>
    <rect x="132" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="172" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="274,90 310,126 274,162 238,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="274" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G1</text>
    <text x="274" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">BOM / Vendor</text>
    <line x1="310" y1="126" x2="338" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-bom)"/>
    <text x="324" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 274 90 L 274 60 L 194 60 L 194 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-bom)"/>
    <text x="234" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="274" y1="162" x2="274" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-bom)"/>
    <rect x="234" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="274" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="376,90 412,126 376,162 340,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="376" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G2</text>
    <text x="376" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">PO &amp; Lead</text>
    <line x1="412" y1="126" x2="440" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-bom)"/>
    <text x="426" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 376 90 L 376 60 L 296 60 L 296 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-bom)"/>
    <text x="336" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="376" y1="162" x2="376" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-bom)"/>
    <rect x="336" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="376" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <rect x="442" y="96" width="124" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="504" y="116" text-anchor="middle" fill="#4ea1ff" font-size="10" font-weight="700">Staging, Burn-in</text>
    <text x="504" y="130" text-anchor="middle" fill="#e2e8f0" font-size="9">&amp; Owner Testing</text>
    <text x="504" y="144" text-anchor="middle" fill="#94a3b8" font-size="8.5">W11–W16 QA</text>
    <line x1="566" y1="126" x2="588" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-bom)"/>

    <polygon points="626,90 662,126 626,162 590,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="626" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 2</text>
    <text x="626" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">CAB Cutover</text>
    <line x1="662" y1="126" x2="690" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-bom)"/>
    <text x="676" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 626 90 L 626 60 L 504 60 L 504 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-bom)"/>
    <text x="565" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="626" y1="162" x2="626" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-bom)"/>
    <rect x="586" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="626" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <polygon points="728,90 764,126 728,162 692,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="728" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Readiness</text>
    <text x="728" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Spares &amp; RMA</text>
    <line x1="764" y1="126" x2="800" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-bom)"/>
    <text x="782" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 728 90 L 728 60 L 530 60 L 530 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-bom)"/>
    <text x="676" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Rework</text>
    <line x1="728" y1="162" x2="728" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-bom)"/>
    <rect x="688" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="728" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Reject</text>

    <rect x="802" y="96" width="114" height="60" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
    <text x="859" y="118" text-anchor="middle" fill="#38d9a9" font-size="10.5" font-weight="700">Asset Handover</text>
    <text x="859" y="132" text-anchor="middle" fill="#e2e8f0" font-size="9">CMDB &amp; Warranty</text>
    <text x="859" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">W20 Close</text>
  </svg>
</div>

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
