# Networking Infrastructure Vendor/Manufacturer Selection Guide

For IT infrastructure projects focused on networking, use this guide to evaluate and select vendors/manufacturers.

## Networking Device Categories

### 1. Routing (Core, Distribution, Edge)
**Common Vendors:** Cisco ASR/IOS-XE, Juniper MX/SRX, Arista DCS, Fortinet FortiGate

**Evaluation Criteria:**
- Throughput and latency performance
- Protocol support (BGP, OSPF, MPLS, SD-WAN)
- Security features (DPI, threat prevention)
- Scalability (number of ports, VRF instances)
- Support for redundancy and high availability
- Integration with management platforms

**Key Questions:**
- What routing protocols are required?
- Do you need SD-WAN capabilities?
- What's the required throughput (Gbps)?
- Is BGP multipath support needed?
- What's the HA/redundancy strategy?

---

### 2. Switching (Access, Distribution, Core)
**Common Vendors:** Cisco Catalyst/Nexus, Juniper EX/QFX, Arista DCS, Extreme Networks

**Evaluation Criteria:**
- Port density and performance
- VLAN/VxLAN support
- PoE capabilities and budget
- Stacking vs. modular architecture
- Management interface (CLI, GUI, API)
- Upgrade/downtime procedures
- Power consumption and cooling

**Key Questions:**
- What's your port density requirement?
- Do you need modular or fixed-configuration?
- Is PoE required? What wattage per port?
- Do you need native cloud integration?
- What's your preferred management interface?

---

### 3. Load Balancing / Application Delivery
**Common Vendors:** F5, Citrix NetScaler, A10 Networks, Fortinet FortiADC, Kemp Technologies

**Evaluation Criteria:**
- Throughput and concurrent connections
- SSL/TLS offload capabilities
- Protocol support (HTTP/2, QUIC, gRPC)
- Health check and failover mechanisms
- DDoS and WAF capabilities
- API for automation
- Cloud-native support (Kubernetes, containers)

**Key Questions:**
- What's the required transaction throughput?
- Do you need WAF/DDoS protection?
- Is API-driven automation required?
- Do you need multi-cloud support?
- What's the SSL certificate management strategy?

---

### 4. Firewalls (Next-Generation / Stateful)
**Common Vendors:** Palo Alto Networks, Fortinet FortiGate, Cisco ASA/Firepower, Juniper SRX, Check Point

**Evaluation Criteria:**
- Threat prevention engine (IPS/IDS)
- Application control and visibility
- Encrypted traffic inspection
- Throughput and latency
- High availability / clustering
- Cloud connectivity (VPN, IPSec)
- Compliance reporting (PCI-DSS, SOC2)

**Key Questions:**
- Do you need advanced threat prevention (ATP)?
- Is SSL inspection required?
- What's the required throughput?
- Do you need site-to-site or remote VPN?
- Are there compliance reporting requirements?

---

### 5. Wireless Access Points & Controllers
**Common Vendors:** Cisco Meraki, Aruba Networks, Ruckus Wireless, Ubiquiti, Extreme Networks

**Evaluation Criteria:**
- 802.11 standards (Wi-Fi 5/6/6E)
- Mesh vs. controller-based architecture
- Coverage area and throughput per AP
- Cloud management vs. on-prem
- PoE power requirements
- Integration with existing network
- Roaming and hand-off performance

**Key Questions:**
- What Wi-Fi standard is required (802.11ax, Wi-Fi 6)?
- Do you need mesh networking?
- Is cloud-based management acceptable?
- What's the coverage area?
- Do you need guest network segmentation?

---

### 6. Network Management & Monitoring
**Common Vendors:** Cisco DNA Center, Juniper Mist, Arista CloudVision, Extreme Management Center, SolarWinds

**Evaluation Criteria:**
- Device inventory and topology visualization
- Configuration management and compliance
- Monitoring and alerting capabilities
- Automation/orchestration platform
- API extensibility
- Reporting and analytics
- Multi-vendor support

**Key Questions:**
- Do you need multi-vendor management?
- Is intent-based networking (IBN) required?
- What's the scale (number of devices)?
- Do you need automated remediation?
- Is API-driven automation critical?

---

## Vendor Evaluation Matrix

### Template: Scoring Table

| Criteria | Weight | Vendor A | Vendor B | Vendor C | Notes |
|----------|--------|----------|----------|----------|-------|
| **Performance** |
| Throughput (Gbps) | 20% | 9/10 | 8/10 | 7/10 | Measured at max config |
| Latency | 15% | 9/10 | 9/10 | 8/10 | <1ms preferred |
| **Features** |
| Required Protocols | 15% | 10/10 | 9/10 | 8/10 | BGP, OSPF, MPLS support |
| Security/Threat Prevention | 15% | 9/10 | 8/10 | 7/10 | DPI, IPS/IDS, AV |
| **Operational** |
| Ease of Management | 10% | 8/10 | 9/10 | 7/10 | CLI, GUI, API |
| HA/Redundancy | 10% | 9/10 | 9/10 | 8/10 | Active-active, N+1 |
| **Business** |
| Cost (3-year TCO) | 10% | 7/10 | 9/10 | 10/10 | Lower is better |
| Support & Training | 5% | 8/10 | 8/10 | 7/10 | 24/7, SLA, training |
| **TOTAL SCORE** | 100% | **8.4** | **8.5** | **7.7** | Vendor B recommended |

---

## Common IT Infrastructure Networking Vendors

### Tier-1 (Enterprise Scale)
- **Cisco** — Dominant market share; widest product range; premium pricing
- **Juniper Networks** — High-end performance; strong carrier background; premium pricing
- **Palo Alto Networks** — Security-focused; strong in firewalls; premium pricing

### Tier-2 (Mid-Market)
- **Fortinet** — Good price/performance; strong in SMB/mid-market; rising market share
- **Arista Networks** — Cloud-native networking; strong in hyperscale data centers
- **Extreme Networks** — Branch/campus focus; good pricing; strong support
- **A10 Networks** — Application delivery focus; competitive pricing

### Tier-3 (Branch/SMB)
- **Ubiquiti Networks** — Cost-effective; popular with SMBs/branches; self-managed
- **Ruckus Wireless** — Wireless focus; strong in education; good price/performance
- **Meraki (Cisco subsidiary)** — Cloud-managed; popular with branches; subscription model

---

## Vendor Lock-In Assessment

For each vendor, evaluate:

| Risk Factor | High Risk | Medium Risk | Low Risk |
|-------------|-----------|------------|----------|
| **Proprietary Features** | Unique features; no equivalent | Mostly standard, some unique | Fully standard protocols |
| **Configuration Portability** | Vendor-specific CLI/format | Partial export capability | Full config export (XML/JSON) |
| **Migration Path** | Costly retraining; different UX | Different workflow; some learning curve | Similar workflows; easy transition |
| **Support Ecosystem** | Single vendor; limited partners | Mixed partners; some options | Multi-vendor support available |
| **Escape Cost** | >25% of hardware cost | 10-25% of hardware cost | <10% of hardware cost |

**Mitigation Strategies:**
- Choose standards-based protocols (BGP, OSPF, VLAN, DNS)
- Require exportable configurations (not just backups)
- Demand API access for automation/integration
- Plan multi-vendor approach where possible
- Include exit clauses in vendor contracts

---

## Network Infrastructure Deployment Checklist

### Pre-Selection (Govern & Design)
- [ ] Define network topology and requirements
- [ ] List required features and protocols
- [ ] Identify vendor must-haves vs. nice-to-haves
- [ ] Conduct RFI (Request for Information) with 3+ vendors
- [ ] Evaluate reference customers (similar scale/industry)
- [ ] Cost estimates (3-5 year TCO)
- [ ] Support options and SLAs

### Selection (Authorize & Design)
- [ ] RFP (Request for Proposal) from shortlisted vendors
- [ ] Technical PoC if needed (small test deployment)
- [ ] Vendor final presentations
- [ ] Contract negotiation (support, warranty, terms)
- [ ] Training and professional services planning
- [ ] Get vendor sign-off on requirements

### Implementation (Implement & Validate)
- [ ] Phased rollout (pilot → production)
- [ ] Configuration validation at each stage
- [ ] Load testing and failover testing
- [ ] User acceptance testing
- [ ] Monitoring and alerting setup
- [ ] Documentation and runbook creation

### Post-Implementation (Transition & Improve)
- [ ] Support team handover and training
- [ ] 30/60/90-day health checks
- [ ] Performance baseline documentation
- [ ] Vendor contract renewal planning
- [ ] Lessons learned and future roadmap

---

## Example: Cisco vs. Juniper Network Infrastructure

### Use Case: Enterprise Core/Distribution Network

| Aspect | Cisco | Juniper |
|--------|-------|---------|
| **Hardware Cost** | $$$ | $$$$ |
| **Software Licensing** | Per-device licenses | Perpetual licenses |
| **Ease of Use** | Industry standard; widest training | Steeper learning curve |
| **Performance** | Excellent; proven at scale | Excellent; slightly higher throughput |
| **Support** | Largest ecosystem; 24/7 premium | Strong vendor support; fewer partners |
| **SDN/Automation** | Cisco DNA Center (mature) | Juniper Mist (newer but strong) |
| **Cloud Integration** | Multi-cloud; AWS partner | Multi-cloud; GCP partnership |
| **Recommendation** | Best for breadth; industry standard | Best for performance; network-centric teams |

---

## Integration with Project Flowchart

**Govern & Design Phase:**
- Conduct vendor evaluation (this guide)
- Document selected vendors and rationale
- Get security/compliance approval for vendors

**Authorize Change Phase:**
- Include vendor selection in change record
- Get vendor to confirm SLA and support terms
- Identify any integration risks with existing vendors

**Implement & Validate Phase:**
- Deploy per vendor best practices
- Validate performance and failover
- Test integration with other infrastructure

**Transition & Improve Phase:**
- Document configuration and runbooks
- Train support team on vendor platforms
- Plan for ongoing vendor relationship management

---

## Questions for the Team

When evaluating networking vendors, ask:

1. **Performance:** What's our throughput/latency requirement? Do we have headroom for growth?
2. **Protocols:** Which routing/switching protocols must we support (BGP, OSPF, MPLS, VxLAN)?
3. **Security:** Do we need threat prevention, DPI, SSL inspection?
4. **Scalability:** What's our 3-5 year growth projection? Can the vendor scale with us?
5. **Cost:** What's our total 3-year cost including hardware, software, support, and training?
6. **Support:** What SLA do we need? Can we afford premium 24/7 support?
7. **Automation:** Is API-driven automation critical for our operations?
8. **Lock-in:** What's our risk of vendor lock-in? Can we migrate if needed?
9. **Redundancy:** Do we need active-active or N+1 HA?
10. **Management:** Do we prefer on-premises or cloud-based management?
