# LLD (Low Level Design) Skill Set Development

Low Level Design is the discipline of translating high-level architecture into detailed, vendor-specific, and implementation-ready technical specifications.

**📍 Project Flowchart Phases:**
- **Phase 1 (Govern & Design)** — Weeks 1-4: LLD development (45% effort), detailed specifications, testing procedures
- **Phase 2 (Authorize Change)** — Weeks 5-6: Design review and RFC approval
- **Phase 3 (Implement & Validate)** — Weeks 7-14: Configuration implementation, testing, optimization
- **Phase 4 (Transition & Improve)** — Weeks 15-16: Documentation and handover

👉 **[See Phase Mapping Guide](../guide/phase-mapping-guide.md)** for complete project flowchart cross-reference

## LLD Competency Levels

### Level 1: Foundation (0-1 year)
**Entry-level, hands-on networking experience**

**Knowledge:**
- Basic network device configuration (routers, switches, firewalls)
- Understanding of IP addressing, VLANs, and basic routing
- Familiar with device CLIs (Cisco, Juniper, Palo Alto)
- Can execute pre-written configurations
- Understands basic interface and service configurations

**Skills:**
- Apply configuration templates
- Configure individual network devices (single vendor)
- Document basic device settings
- Follow runbooks and procedures
- Identify obvious configuration errors

**Certifications:**
- Cisco CCNA (or equivalent)
- Juniper JNCIA
- Palo Alto Networks PCNSA

**Roles:**
- Junior Network Engineer
- Configuration Technician
- Network Support Engineer (Tier 2)

**Example Task:**
"Configure VLAN 100 on switches S1-S4 per the provided template, test connectivity, and document the final config"

---

### Level 2: Intermediate (1-3 years)
**Experienced with multiple vendors and design translation**

**Knowledge:**
- Multiple vendor platforms (Cisco, Juniper, Arista, Palo Alto)
- Advanced routing (BGP, OSPF, static routing trade-offs)
- VLAN design and segmentation strategies
- Firewall policy design and ACL optimization
- QoS and traffic engineering basics
- Capacity planning for components
- Design trade-off analysis (performance vs. cost)

**Skills:**
- Translate high-level design into detailed configs
- Size network components (bandwidth, throughput, connections)
- Design IP addressing schemes
- Create detailed device configuration specs
- Design test cases for configurations
- Document configuration rationale
- Identify and resolve vendor-specific implementation gaps
- Mentor Level 1 engineers

**Certifications:**
- Cisco CCNP (Routing/Switching track)
- Juniper JNCIP
- Palo Alto Networks PCNSE

**Roles:**
- Network Engineer (specialized)
- Design Engineer
- LLD Specialist
- Senior Support Engineer

**Example Task:**
"Detailed design for branch office network: IP addressing scheme, VLAN allocation, firewall policies, QoS rules, with equipment bill of materials and configuration templates per vendor"

---

### Level 3: Advanced (3-7 years)
**Expert in complex multi-vendor LLD and optimization**

**Knowledge:**
- Deep expertise across vendor platforms
- Complex routing scenarios (MPLS, SD-WAN, traffic engineering)
- Enterprise firewall architecture and advanced features
- Performance optimization and tuning
- Security hardening at component level
- Design for redundancy, failover, and disaster recovery
- Compliance integration into designs
- Cost optimization strategies
- Emerging technologies (segment routing, intent-based networking)

**Skills:**
- Lead complex multi-site LLD projects
- Design for enterprise scale (100+ devices)
- Optimize designs for cost, performance, and security
- Handle complex vendor integrations
- Design and validate automation playbooks
- Create reusable design templates and frameworks
- Quality assurance for LLD work
- Review and improve junior engineer designs
- Mentor Level 1-2 engineers

**Certifications:**
- Multiple CCNP tracks or Cisco Certified Architect
- Juniper Certified Internet Expert
- Palo Alto Networks Certified Enterprise Architect
- Vendor specialist certifications (advanced level)

**Roles:**
- Senior Network Engineer
- LLD Lead
- Design Architect
- Technical Lead

**Example Task:**
"Lead multi-country network LLD including 50+ sites with varying vendors, design failover strategies, optimize for cost and performance, establish design standards, mentor junior team members"

---

### Level 4: Expert (7+ years)
**Subject matter expert and thought leader in LLD**

**Knowledge:**
- Mastery across all major vendors and emerging platforms
- Industry best practices and standards (RFC, IEEE)
- Enterprise architecture patterns
- Security and compliance at scale
- Global network design considerations
- Business impact of technical decisions
- Change management and risk mitigation
- Training and certification development
- Process improvement and automation

**Skills:**
- Define LLD standards and best practices for organization
- Lead critical complex projects across all network types
- Design for digital transformation initiatives
- Mentor and develop LLD specialists (Levels 1-3)
- Create LLD frameworks and methodologies
- Build assessment and training programs
- Consult on enterprise architecture decisions
- Contribute to industry standards and best practices
- Troubleshoot and resolve complex multi-vendor issues

**Certifications:**
- Multiple advanced certifications across vendors
- Instructor certifications
- Industry thought leadership

**Roles:**
- Principal Network Architect
- LLD Practice Lead
- Chief Network Architect
- Consulting Subject Matter Expert

---

## LLD Competency Framework by Activity

### IP Addressing & Subnetting

| Level | Capability |
|-------|-----------|
| 1 | Apply provided IP addressing scheme; understand CIDR notation |
| 2 | Design IP addressing for small-medium networks (10-50 devices) |
| 3 | Design hierarchical IP addressing for enterprise (100+ devices) across multiple vendors |
| 4 | Design IP addressing for global networks, cloud integration, IoT scale |

### VLAN Design

| Level | Capability |
|-------|-----------|
| 1 | Configure VLANs per template; understand VLAN purpose |
| 2 | Design VLAN scheme for access layer (10-30 VLANs); design VLAN trunking |
| 3 | Design hierarchical VLAN strategy (access/distribution/core); QoS per VLAN |
| 4 | Design VLAN strategy for campus, data center, branch; segment for security |

### Routing Design

| Level | Capability |
|-------|-----------|
| 1 | Configure basic static and dynamic routing; understand OSPF/BGP concepts |
| 2 | Design OSPF deployment for single area or multi-area; BGP for single AS |
| 3 | Design complex OSPF/BGP (multi-area, multiple AS, traffic engineering); SD-WAN routing |
| 4 | Design routing for global networks; emerging routing technologies; business-driven routing design |

### Firewall & Security Policy Design

| Level | Capability |
|-------|-----------|
| 1 | Apply firewall policies per template; understand ACL concepts |
| 2 | Design firewall policies for small-medium deployments; NAT strategies |
| 3 | Design security architecture (defense-in-depth); complex policies; threat prevention |
| 4 | Design enterprise security architecture; compliance-driven design; emerging threats |

### Design Documentation

| Level | Capability |
|-------|-----------|
| 1 | Follow documentation templates; capture basic configuration details |
| 2 | Create comprehensive device specs; document design decisions and rationale |
| 3 | Create detailed LLD documents; design for different audiences (ops, security, executives) |
| 4 | Develop LLD documentation standards; create reusable templates; audit documentation quality |

---

## LLD Project Delivery Methodologies

### Design Phase Methodology

**Step 1: Gather Detailed Requirements** (20% of design effort)
- Interview stakeholders (operations, security, applications, business)
- Collect existing network diagrams and configurations
- Determine constraints (vendor, budget, timeline, skill level)
- Identify compliance and security requirements
- Document success criteria

**Step 2: Assess Current State** (15% of design effort)
- Audit existing infrastructure
- Identify bottlenecks and issues
- Assess team skills for implementation
- Determine what can be reused

**Step 3: Design Major Components** (40% of design effort)
- IP addressing strategy
- VLAN/segmentation design
- Routing design
- Firewall/security design
- Redundancy and failover strategy

**Step 4: Detail Device Specifications** (20% of design effort)
- Interface configuration per device
- Routing protocol per device
- Security policies per device
- Performance settings and tuning
- Monitoring and alerting rules

**Step 5: Create Implementation Guide** (5% of design effort)
- Sequencing (which devices first?)
- Risk mitigation steps
- Testing plan per step
- Rollback procedures

### Quality Assurance for LLD

**Design Review Checklist:**

✅ **Completeness**
- [ ] All network devices documented
- [ ] All interfaces specified
- [ ] All routing protocols configured
- [ ] All security policies defined
- [ ] Redundancy and failover documented

✅ **Correctness**
- [ ] IP addressing verified (no overlaps, proper subnetting)
- [ ] Routing protocols configured correctly per design intent
- [ ] Firewall policies match security requirements
- [ ] No unintended configuration conflicts
- [ ] Performance targets documented and achievable

✅ **Consistency**
- [ ] Naming standards followed throughout
- [ ] Configuration templates consistent
- [ ] Security policies consistent across devices
- [ ] Documentation format consistent

✅ **Feasibility**
- [ ] Configurations can be deployed with available team skills
- [ ] Timeline realistic for implementation
- [ ] Equipment specs verified available
- [ ] Vendor support available for all technologies
- [ ] No unknown risks or dependencies

✅ **Testability**
- [ ] Clear test cases defined per configuration
- [ ] Success criteria measurable
- [ ] Rollback procedures documented
- [ ] Performance validation possible

### LLD Validation & Testing

**Pre-Implementation Validation**

| Activity | Purpose | Owner |
|----------|---------|-------|
| Design walk-through | Catch design gaps before implementation | LLD Lead + Team |
| Security review | Validate security controls | Security Architect |
| Performance modeling | Confirm targets achievable | LLD + Ops |
| Bill of materials review | Verify equipment available | Procurement |
| Team readiness review | Confirm team can execute | Project Manager |

**Configuration Validation**

| Test | Description | Success Criteria |
|------|-------------|------------------|
| Syntax check | Verify configs parse correctly | No syntax errors |
| Lab validation | Test configs on equipment | Devices boot and connect |
| Integration test | Test inter-device connectivity | All expected routes/policies work |
| Performance test | Verify throughput/latency | Meets design targets |
| Failover test | Test redundancy | Failover works as designed |
| Security test | Verify policies block/allow correctly | Only intended traffic passes |

---

## LLD Certifications & Training Paths

### Foundation Path (Level 1) - 3-4 months

**Certifications:**
- Cisco CCNA or equivalent
- Juniper JNCIA or Palo Alto PCNSA

**Training:**
1. Online courses (Udemy, Pluralsight) - 60 hours
2. Hands-on labs (GNS3, vendor lab) - 40 hours
3. On-the-job training - 60 hours
4. Exam prep and certification - 20 hours

**Cost:** $2,000-3,500

**Employer Investment:**
- Lab environment access
- Mentoring (5-10 hours/week)
- Study time (20-25% of work time)

---

### Intermediate Path (Level 2) - 6-9 months

**Prerequisites:** Level 1 foundation + 1-2 years hands-on experience

**Certifications:**
- Cisco CCNP (Routing & Switching) or equivalent
- Juniper JNCIP or Palo Alto PCNSE
- Vendor-specific advanced training

**Training:**
1. Advanced vendor courses - 80 hours
2. Advanced labs and design exercises - 100 hours
3. Project participation and design practice - 200 hours
4. Exam prep - 40 hours

**Cost:** $5,000-8,000 (certifications + courses)

**Employer Investment:**
- Project assignment (design lead for small projects)
- Mentoring from Level 3+ engineer
- Design review cycles with feedback

---

### Advanced Path (Level 3) - 1-2 years from Level 2

**Prerequisites:** Level 2 + 3-5 years experience + multiple large projects

**Certifications:**
- Multiple CCNP tracks or Cisco Certified Architect
- Juniper Certified Internet Expert
- Palo Alto Networks Certified Enterprise Architect
- Vendor-specific architecture certification

**Training:**
1. Architect-level courses - 100 hours
2. Complex project leadership - 400+ hours
3. Industry conference attendance - 40 hours
4. Thought leadership (blogging, presentations) - ongoing

**Cost:** $3,000-6,000/year (ongoing certifications + conferences)

**Employer Investment:**
- Lead complex multi-vendor projects
- Mentor development program for Levels 1-2
- Sabbatical/research time for emerging technologies
- Conference/training budget

---

## LLD Training Program for Organizations

### Curriculum: LLD Fundamentals (40 hours)

**Module 1: Foundations (8 hours)**
- OSI model and TCP/IP stack
- Ethernet and switching
- Routing fundamentals
- Network design principles

**Module 2: IP Addressing (8 hours)**
- CIDR and subnetting
- Hierarchical addressing design
- IPv4 and IPv6
- Private addressing and NAT

**Module 3: Switching & VLANs (8 hours)**
- VLAN concepts and design
- Spanning tree protocol
- VLAN trunking
- Access layer design patterns

**Module 4: Routing (8 hours)**
- Static routing
- OSPF fundamentals and design
- BGP fundamentals and design
- Routing design patterns

**Module 5: Security & Firewalls (8 hours)**
- Firewall concepts and policies
- ACL design
- VPN and encryption
- Defense-in-depth architecture

**Total:** 40 hours
**Duration:** 2 weeks (full-time) or 8 weeks (part-time)
**Cost:** $2,000-4,000

---

### Curriculum: LLD Advanced (40 hours)

**Module 1: Enterprise Design Patterns (8 hours)**
- Campus network design
- Data center network design
- Branch office design
- Multi-site designs

**Module 2: Advanced Routing (8 hours)**
- Multi-area OSPF
- BGP route manipulation
- MPLS and traffic engineering
- SD-WAN routing

**Module 3: Advanced Security (8 hours)**
- Stateful firewall design
- Zero trust architecture
- Threat prevention integration
- Compliance-driven design

**Module 4: Performance & Optimization (8 hours)**
- QoS design and implementation
- Performance monitoring
- Capacity planning
- Optimization techniques

**Module 5: Design Projects (8 hours)**
- Design review practice
- Documentation standards
- Quality assurance
- Project delivery

**Total:** 40 hours
**Duration:** 2 weeks (full-time) or 8 weeks (part-time)
**Cost:** $3,000-5,000

---

## LLD Project Templates & Checklists

### LLD Project Checklist

**Phase 1: Govern & Design (45% effort)**

Requirements Gathering:
- [ ] Stakeholder interviews completed
- [ ] Current state assessment done
- [ ] Constraints and compliance needs documented
- [ ] Success criteria defined with business owners
- [ ] Approve project scope and timeline

Design Development:
- [ ] IP addressing strategy defined and documented
- [ ] VLAN design completed per site/segment
- [ ] Routing design per platform
- [ ] Security architecture designed
- [ ] Redundancy/failover strategy defined

Detailed Specifications:
- [ ] Device configuration templates created (per vendor)
- [ ] Interface specifications documented
- [ ] Routing protocol configs per device
- [ ] Firewall policies specified
- [ ] QoS rules defined
- [ ] Bill of materials created with part numbers

Documentation:
- [ ] LLD document complete and comprehensive
- [ ] Design diagrams (logical and physical)
- [ ] Configuration change summary
- [ ] Implementation guide drafted

Quality Assurance:
- [ ] Design reviewed by peer LLD specialist
- [ ] Security team reviewed policies
- [ ] Operations team reviewed feasibility
- [ ] Design walk-through with implementation team

**Phase 2: Authorize Change (10% effort)**
- [ ] RFC prepared with detailed specifications
- [ ] Change review board approval
- [ ] Procurement approval (if new equipment)
- [ ] Security sign-off
- [ ] Timeline and resource commitment confirmed

**Phase 3: Implement & Validate (35% effort)**
- [ ] Configuration templates loaded on devices
- [ ] Interface connectivity verified
- [ ] Routing protocols converged per design
- [ ] Firewall policies tested (block/allow correct)
- [ ] Performance targets validated (throughput, latency)
- [ ] Failover tested and working
- [ ] Integration testing passed
- [ ] User acceptance testing complete

**Phase 4: Transition & Improve (10% effort)**
- [ ] Operations handover and training complete
- [ ] Support documentation (runbooks, troubleshooting)
- [ ] As-built documentation updated
- [ ] Performance baseline established
- [ ] Monitoring and alerting configured
- [ ] Lessons learned documented

---

### LLD Team Composition

**Small LLD Project (1-2 sites, 10-20 devices)**

| Role | Level | Effort | Notes |
|------|-------|--------|-------|
| LLD Lead | Intermediate | 300 hrs | Design + documentation |
| Implementation Eng | Foundation | 200 hrs | Executes design |
| Test Engineer | Foundation | 100 hrs | Test planning and validation |

**Total:** 600 hours (~3-4 FTE months)

---

**Medium LLD Project (5-10 sites, 50-100 devices)**

| Role | Level | Effort | Notes |
|------|-------|--------|-------|
| LLD Architect | Advanced | 300 hrs | Leads design, complex parts |
| Senior LLD Eng | Intermediate | 250 hrs | Detailed design, templates |
| Implementation Eng | Intermediate | 300 hrs | Implements per design |
| Test Engineer | Intermediate | 150 hrs | Test planning and validation |
| Security Eng | Intermediate | 80 hrs | Firewall and security review |

**Total:** 1,080 hours (~7-8 FTE months)

---

**Large LLD Project (20+ sites, 200+ devices, multi-vendor)**

| Role | Level | Effort | Notes |
|------|-------|--------|-------|
| LLD Architect | Advanced | 400 hrs | Leads all design, mentors |
| Senior LLD Eng (Routing) | Advanced | 300 hrs | Routing architecture |
| Senior LLD Eng (Security) | Advanced | 250 hrs | Security and firewall |
| LLD Engineer (Switching) | Intermediate | 250 hrs | Access/distribution design |
| Implementation Lead | Advanced | 400 hrs | Coordinates 2-3 implementation teams |
| Test Lead | Intermediate | 200 hrs | Test coordination across sites |

**Total:** 1,800 hours (~11-12 FTE months)

---

## LLD Integration with Project Flowchart

The LLD skill set integrates into the Project Flowchart methodology:

**When LLD is Needed:**
- Complex network designs with 50+ devices
- Multi-vendor environments
- Detailed performance or security requirements
- Design needs to be reused across multiple sites
- Team lacks detailed implementation expertise

**Project Timeline Impact:**
- Base project: 16 weeks
- With LLD development: 13 weeks (80%)
- LLD adds value: Faster implementation, fewer errors, easier handoff to ops

**Cost Impact:**
- Base project: $500K
- With LLD development: $425K (85%)
- Savings from faster, more accurate implementation

---

## Related Documentation

- [[aia-skill-set]] — Complementary skill set for application architecture
- [Network Skills Framework](skills-framework.md) — General networking skills
- [Skills Integration](skills-and-flowchart.md) — How to integrate skills into projects
- [Project Types Advanced](project-types-advanced.md) — LLD as a project type (80% timeline/cost)
