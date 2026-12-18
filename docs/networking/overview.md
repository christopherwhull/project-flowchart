# Networking Infrastructure & Vendor Selection

For IT infrastructure projects focused on **networking**, the Project Flowchart skill includes comprehensive vendor evaluation and selection guidance.

## Why Vendor Selection Matters

Choosing the right networking vendor impacts:
- **Cost** — 3-5 year total cost of ownership (TCO)
- **Performance** — Throughput, latency, scalability
- **Operations** — Training, support, management complexity
- **Future** — Vendor lock-in, migration costs, technology roadmap

## Device Categories

### 1. Routing
**Purpose:** Direct traffic between networks
**Vendors:** Cisco ASR/IOS-XE, Juniper MX/SRX, Arista DCS, Fortinet FortiGate

**Key Decisions:**
- Protocol support (BGP, OSPF, MPLS)
- SD-WAN capabilities
- Throughput requirements
- HA/redundancy strategy

### 2. Switching
**Purpose:** Connect devices on the same network
**Vendors:** Cisco Catalyst/Nexus, Juniper EX/QFX, Arista DCS, Extreme Networks

**Key Decisions:**
- Port density
- PoE capabilities
- VLAN/VxLAN support
- Cloud integration

### 3. Load Balancing / Application Delivery
**Purpose:** Distribute traffic across servers
**Vendors:** F5, Citrix NetScaler, A10 Networks, Fortinet FortiADC

**Key Decisions:**
- Throughput and connections
- Protocol support (HTTP/2, QUIC)
- DDoS/WAF capabilities
- Kubernetes support

### 4. Firewalls
**Purpose:** Protect networks from threats
**Vendors:** Palo Alto Networks, Fortinet, Cisco, Juniper, Check Point

**Key Decisions:**
- Threat prevention level
- SSL inspection
- VPN capabilities
- Compliance reporting

### 5. Wireless
**Purpose:** Provide Wi-Fi connectivity
**Vendors:** Cisco Meraki, Aruba, Ruckus, Ubiquiti, Extreme

**Key Decisions:**
- Wi-Fi standard (802.11ax, Wi-Fi 6/6E)
- Mesh vs. controller-based
- Cloud vs. on-prem management

### 6. Network Management
**Purpose:** Manage and monitor all devices
**Vendors:** Cisco DNA Center, Juniper Mist, Arista CloudVision, Extreme Management Center

**Key Decisions:**
- Multi-vendor support
- Intent-based networking (IBN)
- Automation capabilities
- Reporting and analytics

## Vendor Evaluation Process

### Phase 1: Govern & Design
1. **Define requirements** — What devices do you need?
2. **List must-haves** — Required features, protocols, performance
3. **Conduct RFI** — Request for Information from 3+ vendors
4. **Evaluate references** — Check similar deployments

### Phase 2: Authorize Change
1. **Shortlist vendors** — Typically 2-3 finalists
2. **Request RFP** — Request for Proposal with technical details
3. **Technical PoC** — Small proof-of-concept if needed
4. **Contract negotiation** — Support, warranty, pricing

### Phase 3: Implement & Validate
1. **Pilot deployment** — Non-critical segment first
2. **Load/failover testing** — Verify performance and HA
3. **User testing** — Confirm ease of management
4. **Documentation** — Configurations, runbooks, procedures

### Phase 4: Transition & Improve
1. **Full deployment** — Roll out to remaining segments
2. **Support handover** — Train internal teams
3. **Performance baseline** — Document baseline metrics
4. **Future planning** — Roadmap for next phase

## Vendor Comparison

### Tier-1 (Enterprise)
| Vendor | Strength | Weakness | Best For |
|--------|----------|----------|----------|
| **Cisco** | Largest ecosystem; most expertise | Premium pricing; complex | Enterprise with existing Cisco |
| **Juniper** | High performance; carrier-grade | Premium pricing; smaller ecosystem | Performance-critical networks |
| **Palo Alto** | Security-focused; integrated | Premium pricing; learning curve | Security-critical environments |

### Tier-2 (Mid-Market)
| Vendor | Strength | Weakness | Best For |
|--------|----------|----------|----------|
| **Fortinet** | Good price/performance; rising | Smaller support ecosystem | SMB/mid-market; cost-conscious |
| **Arista** | Cloud-native; modern | Limited branch support | Hyperscale data centers |
| **Extreme** | Branch/campus focus; good support | Less enterprise adoption | Branch offices; SMB |

### Tier-3 (Branch/SMB)
| Vendor | Strength | Weakness | Best For |
|--------|----------|----------|----------|
| **Ubiquiti** | Very cost-effective; self-managed | Limited enterprise support | Branch offices; SMB; self-managed |
| **Meraki** | Cloud-managed; easy | Subscription model; less powerful | SMB; branch offices; ease of use |

## Vendor Lock-In Risk

**High Risk Factors:**
- Proprietary protocols or features
- Vendor-specific configuration formats
- Limited third-party integrations
- Single-vendor dependency

**Mitigation Strategies:**
- Choose standards-based protocols (BGP, OSPF, VLAN)
- Require exportable configurations
- Demand API access for automation
- Plan multi-vendor approach where possible
- Include exit clauses in contracts

## Common Mistakes to Avoid

❌ **Selecting based on price alone**
→ Consider 3-5 year TCO including support and training

❌ **Ignoring vendor ecosystem**
→ Check integrations with your existing tools

❌ **Overlooking support requirements**
→ 24/7 support costs extra but may be critical

❌ **Not planning for growth**
→ Ensure vendor can scale with your business

❌ **Assuming all vendors are the same**
→ They have different strengths; evaluate fairly

## Integration with Project Flowchart

The Project Flowchart skill includes:
- **Vendor Evaluation Matrix** — Scoring framework
- **Device Category Guidance** — What to consider
- **Vendor Lock-In Assessment** — Risk framework
- **Deployment Checklist** — Pre/post implementation
- **Cost Analysis Template** — 3-year TCO

Use this in combination with the full project planning features.

## Next Steps

- **[Device Categories](device-categories.md)** — Detailed vendor options per category
- **[Vendor Comparison](vendor-comparison.md)** — Side-by-side vendor evaluation
- **[Deployment Checklist](deployment-checklist.md)** — Implementation planning
- **[Examples](../examples/citrix-vdi.md)** — Real-world projects

---

**Ready to evaluate vendors?** Use the Project Flowchart skill with: "Help us select networking vendors for our infrastructure refresh"
