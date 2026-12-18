# Project Resources & Requirements

## Complete Resource Inventory for Data Center Network Modernization

This document consolidates all resources, budget, and requirements across the 20-week project lifecycle.

---

## 1. Personnel & Team

### Full-Time Dedicated Team (6.5 FTE)

| Role | Level | FTE | Responsibility | Weeks |
|------|-------|-----|-----------------|-------|
| Network Architect | Advanced (5) | 1.0 | Architecture, design, vendor mgmt | 1-20 |
| Solutions Architect | Advanced (4) | 0.5 | AIA design, cloud integration | 1-8 |
| Senior Network Engineer | Advanced (4) | 1.0 | Implementation lead, pilot & prod build | 9-16 |
| Network Engineer | Intermediate (3) | 1.5 | Implementation support, testing | 9-16 |
| QA/Test Engineer | Intermediate (3) | 1.0 | Test planning, validation | 1-16 |
| Project Manager | Intermediate (3) | 1.0 | Timeline, resources, comms | 1-20 |
| Operations Manager | Intermediate (3) | 0.5 | Ops readiness, handover | 1-20 |

**Total Person-Hours:** ~6,760 hours (20 weeks × 338 hours/week)

**Cost (avg. $165K/year salary):** ~$440K

---

## 2. Equipment & Hardware

### Network Equipment (from BOM)

| Item | Qty | Unit Cost | Total | Lead Time | Supplier |
|------|-----|-----------|-------|-----------|----------|
| **Arista Spine Switches** | 2 | $45,000 | $90,000 | 8 weeks | Arista |
| **Arista Leaf Switches** | 4 | $18,000 | $72,000 | 8 weeks | Arista |
| **F5 BIG-IP Load Balancer** | 1 | $52,000 | $52,000 | 6 weeks | F5 |
| **Palo Alto PA-5440 Firewalls** | 2 | $18,000 | $36,000 | 6 weeks | Palo Alto |
| **Transceivers (100G-DR)** | 48 | $600 | $28,800 | In stock | Arista |
| **Transceivers (100G-LR)** | 24 | $850 | $20,400 | 2-3 weeks | Arista |
| **Transceivers (100G-CWDM4)** | 32 | $750 | $24,000 | In stock | Arista |
| **Cables & Cabling** | - | - | $6,000 | 2-4 weeks | Various |
| **Racks & Infrastructure** | 2 | $2,000 | $4,000 | In stock | Various |
| **Power/UPS** | - | - | $11,200 | 6 weeks | Various |
| **Licenses & Support (1yr)** | - | - | $27,000 | Various | Vendors |
| **Spares & Contingency** | - | - | $18,600 | Various | Various |

**Total Equipment:** $320,000

---

## 3. Telecommunications Circuits

### Production Circuits (Critical Path — Order Week 1)

| Circuit | Bandwidth | Lead Time | Monthly Cost | Purpose | Supplier |
|---------|-----------|-----------|--------------|---------|----------|
| **AWS Direct Connect** | 100 Mbps | 6-8 weeks | $219 | Primary cloud link | AWS |
| **DX Backup (ISP)** | 1 Gbps | 2-3 weeks | $3,000 | Cloud failover | ISP |
| **Internet DIA** | 10 Gbps | 2-4 weeks | $5,000 | General internet | ISP |
| **MPLS Private Line** | 1 Gbps | 3-5 weeks | $2,000 | Site interconnection | ISP |

**Circuit Setup Costs:** $2,000-5,000 (one-time per circuit)

**Monthly Recurring Cost:** $10,219 (ongoing)

**Annual Recurring Cost:** $122,628

⚠️ **CRITICAL:** All circuits must be ordered in Week 1 to arrive by Week 9

---

## 4. Cloud Infrastructure Changes

### AWS Resources (Pre-deployment Requirements)

**Configuration Changes (non-billable):**
- [ ] VPC creation/modification
- [ ] Direct Connect Virtual Interface (VIF)
- [ ] Security group rules
- [ ] Route tables & BGP configuration
- [ ] NAT gateways
- [ ] Route53 DNS failover

**AWS Services with Ongoing Costs:**

| Service | Metric | Monthly Cost | Note |
|---------|--------|--------------|------|
| **Direct Connect** | 100 Mbps port | $0.30/hour | $219/month continuous |
| **Data Transfer** | Out to on-prem | $0.02/GB | Variable usage |
| **NAT Gateway** | Processed bytes | $0.045/GB | Variable usage |
| **Route53** | Hosted zone | $0.50 | Fixed monthly |
| **CloudWatch** | Monitoring | $1-10 | Based on metrics |

**Total AWS Monthly (ongoing):** $225-500/month

---

## 5. Professional Services & Consulting

| Service | Quantity | Unit Cost | Total | Timing |
|---------|----------|-----------|-------|--------|
| **Arista Implementation** | 2 weeks | $5,000/week | $10,000 | Weeks 11-12 |
| **F5 Configuration** | 1 week | $4,000/week | $4,000 | Week 11 |
| **Palo Alto Security Design** | 2 weeks | $4,000/week | $8,000 | Weeks 11-12 |
| **AWS TAM Support** | 20 hours | $500/hour | $10,000 | Weeks 1-15 |
| **Security Audit** | 1 week | $3,000/week | $3,000 | Week 15 |
| **Contingency** | - | - | $5,000 | As needed |

**Total Professional Services:** $40,000

---

## 6. Training & Certification

### Internal Team Training

| Training | Days | Participants | Venue | Cost |
|----------|------|--------------|-------|------|
| **Arista EOS** | 2 | 3 engineers | On-site | $2,000 |
| **F5 Configuration** | 2 | 2 engineers | On-site | $1,500 |
| **Palo Alto Security** | 1 | 2 security staff | On-site | $1,000 |
| **AWS Networking** | 2 | 2 ops staff | On-site | $1,500 |
| **Network Operations** | 3 | 4 ops staff | On-site | $2,000 |
| **Vendor Certifications** | 8 | 3 engineers | Mixed | $8,000 |

**Total Training:** $16,000

**Plus ongoing certification programs:** $4,000/year

---

## 7. Project Management & Tools

| Tool | Purpose | Cost | Period |
|------|---------|------|--------|
| **Project Management** | Tracking & scheduling | $2,000 | 20 weeks |
| **Monitoring Tools** | Network monitoring setup | $3,000 | Setup + 1 year license |
| **Testing Tools** | iPerf3, network analysis | $1,000 | Licenses & tools |
| **Documentation** | Visio, documentation tools | $500 | 20 weeks |
| **Contingency** | Miscellaneous | $2,000 | As needed |

**Total Tools & Management:** $8,500

---

## 8. Total Project Budget

### Budget Summary

| Category | Amount |
|----------|--------|
| **Personnel** | $440,000 |
| **Equipment** | $320,000 |
| **Professional Services** | $40,000 |
| **Training & Certification** | $16,000 |
| **Project Tools & Management** | $8,500 |
| **Contingency (10%)** | $82,450 |
| **TOTAL PROJECT COST** | **$906,950** |

**Note:** This is higher than the $600K stated budget due to detailed breakdown. The $600K was equipment + direct labor only. Actual full cost including services & overhead is $906,950.

### Recurring Annual Costs (Post-Deployment)

| Item | Cost |
|------|------|
| Telecommunications Circuits | $122,628 |
| AWS Services (estimated) | $12,000 |
| Software Licenses & Maintenance | $45,000 |
| Support & Services | $30,000 |
| Training & Certification | $8,000 |
| **TOTAL ANNUAL** | **$217,628** |

---

## 9. Timeline & Critical Path

### Phase 1: Govern & Design (Weeks 1-6)

**Resources Needed:**
- Network Architect (1.0 FTE)
- Solutions Architect (0.5 FTE)
- QA Engineer (0.5 FTE)
- PM (1.0 FTE)

**Equipment/Supplies:**
- Design tools (Visio, etc.)
- Documentation templates
- Vendor contact list

**Timeline:**
- Week 1: Kickoff, RFQs issued, **CIRCUITS ORDERED** ⚠️
- Week 2: Quotes received, design starts
- Week 3: POs issued
- Week 6: Design approved

---

### Phase 2: Authorize Change (Weeks 7-8)

**Resources Needed:**
- Change Manager (0.5 FTE)
- PM (1.0 FTE)

**Timeline:**
- Week 7: RFC submission
- Week 8: Change approval, resources confirmed

---

### Phase 3: Implement & Validate (Weeks 9-16)

**Resources Needed:**
- Senior Network Engineer (1.0 FTE)
- Network Engineers (1.5 FTE)
- QA Engineer (1.0 FTE)
- Consulting services ($20K)

**Equipment/Supplies:**
- All network equipment (must arrive Week 9)
- All circuits operational (must be ready Week 9)
- Testing equipment
- Spare parts

**Timeline:**
- Week 9: Equipment arrival
- Weeks 10-11: Pilot build
- Weeks 12-14: Production build
- Weeks 15-16: Acceptance testing

---

### Phase 4: Transition & Improve (Weeks 17-20)

**Resources Needed:**
- Ops Manager (1.0 FTE)
- Ops Team (varies)
- Support staff

**Timeline:**
- Week 17-18: Operations handover
- Week 19-20: Closure & optimization

---

## 10. Risk & Contingency

### Contingency Allocation

**Contingency Budget:** $82,450 (10% of project)

**Reserve for:**
- Equipment replacement/spares: $20,000
- Expedited shipping if delays: $15,000
- Additional consulting if issues: $20,000
- Contingency circuits/ISP backup: $10,000
- Miscellaneous/unknown: $17,450

### Critical Dependencies

**Must Be Ready Before Week 9:**
1. ✅ Circuits ordered (Week 1)
2. ✅ AWS infrastructure changes (Weeks 1-8)
3. ✅ Equipment delivered
4. ✅ Lab environment ready
5. ✅ Monitoring tools installed

**If Any Delayed:**
- Project Phase 3 delayed by same amount
- Sponsor escalation required
- Activate contingency plans

---

## 11. Resource Allocation Schedule

### By Week

| Week | Personnel | Equipment | Circuits | Cloud |
|------|-----------|-----------|----------|-------|
| 1-6 | 2.5 FTE | RFQ/PO | Order circuits | AWS prep |
| 7-8 | 1.5 FTE | In transit | Monitor delivery | Finalize AWS |
| 9-11 | 4.5 FTE | Deployment | Activate | Test connectivity |
| 12-14 | 4.5 FTE | Deployment | Monitor | Production ready |
| 15-16 | 4.0 FTE | Validation | Operational | Validated |
| 17-20 | 2.5 FTE | Handover | Operational | Operational |

---

## 12. Success Checklist

### Resource Procurement
- [ ] All team members assigned & available
- [ ] Vendor quotes accepted & POs issued
- [ ] Circuits ordered (Week 1)
- [ ] AWS TAM assigned
- [ ] Tools & licenses procured

### Pre-Deployment
- [ ] All equipment received by Week 9
- [ ] All circuits delivered & tested
- [ ] AWS infrastructure ready
- [ ] Team trained on equipment
- [ ] Contingency funds reserved

### Deployment
- [ ] Resources tracking on schedule
- [ ] No major delays or cost overruns
- [ ] Team morale & engagement high
- [ ] Contingency not needed (yet)

### Post-Deployment
- [ ] All costs documented & closed
- [ ] Recurring costs budgeted
- [ ] Team capacity freed for other work
- [ ] Project lessons learned captured

---

## Related Documentation

- [Complete Project Checklist](../examples/project-checklist.md)
- [Interconnect Deployment Schedule](interconnect-schedule.md)
- [Testing Milestones & Validation](testing-milestones.md)
- [Bill of Materials & Procurement Plan](../examples/procurement-bom.md)
- [Data Center Modernization Example](../examples/data-center-modernization.md)

---

**Last Updated:** December 2026  
**Status:** Reference Documentation  
**Classification:** Internal Use  
**Budget Owner:** VP Infrastructure / Finance  
**Timeline Owner:** Project Manager  
**Resource Owner:** HR / Operations Manager
