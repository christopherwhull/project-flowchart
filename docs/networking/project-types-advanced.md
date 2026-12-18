# Advanced Network Project Types: AIA, LLD, DMZ, VPN, Branch

This guide covers specialized network project types with realistic cost and timeline allocation based on your organization's experience.

## Project Type Classification Matrix

| Project Type | Timeline Factor | Cost Factor | Complexity | Key Skills |
|--------------|---|---|---|---|
| **AIA Development** | 100% | 100% | High | Architecture, Design |
| **LLD Development** | 80% | 85% | High | Detailed Design, Testing |
| **Network Upgrade** | 100% | 100% | High | Implementation, Validation |
| **DMZ Setup** | 80% | 80% | High | Security, Segmentation |
| **VPN Implementation** | 80% | 80% | High | Encryption, Security |
| **New Branch** | 50% | 50% | Medium | WAN, Access, Basic Security |

---

## 1. AIA Development (Application Integration Architecture)

### Project Scope
Design and document how applications will communicate across networks (on-prem, cloud, branch)

### Timeline & Cost Analysis

**Base Project:** 16 weeks, $500K (full network upgrade)

**AIA Project:**
- Timeline: 16 weeks (100%)
- Cost: $500K (100%)
- Effort: Design-heavy (40% design, 20% testing, 20% documentation, 20% approval)

### Key Phases

**Phase 1: Govern & Design (40% of project - 6-7 weeks)**

| Activity | Timeline | Team | Cost |
|----------|----------|------|------|
| Application assessment | 2w | Solutions Architect | $20K |
| Network topology design | 2w | Network Architect | $25K |
| Data flow mapping | 1.5w | Solutions Architect | $15K |
| API/Integration points definition | 1.5w | Integration Engineer | $20K |
| Security architecture | 1w | Security Architect | $15K |
| **Phase 1 Subtotal** | **6-7w** | **5-6 people** | **$95K** |

**Phase 2: Authorize Change (10% of project - 1.5 weeks)**
- RFC preparation with technical details
- Change review board presentations
- Architecture sign-off
- Cost: $25K

**Phase 3: Implement & Validate (30% of project - 5 weeks)**
- Configuration per AIA specifications
- Application testing at integration points
- Network connectivity validation
- Performance testing (throughput, latency)
- Cost: $200K

**Phase 4: Transition & Improve (20% of project - 3 weeks)**
- Application team handover
- Operations documentation (runbooks for app connectivity)
- Support team training on AIA model
- Cost: $155K

### Skills Required

| Role | Level | Responsibility | Effort |
|------|-------|---|---|
| Solutions Architect | Advanced | Lead AIA design, app integration | 300 hours |
| Network Architect | Advanced | Network implications, design | 250 hours |
| Integration Engineer | Advanced | API/data flow, security | 200 hours |
| Security Architect | Advanced | Encryption, authentication, segmentation | 180 hours |
| Network Engineer | Intermediate | Implementation, testing | 200 hours |
| Application Engineer | Intermediate | App connectivity validation | 150 hours |

**Total Effort:** 1,280 hours (~9-10 FTE months)

### Cost Breakdown

```
Personnel (70%):        $350K
  - Solutions Architect:  $80K
  - Network Architect:    $70K
  - Integration Engineer: $60K
  - Security Architect:   $50K
  - Network Engineer:     $50K
  - Application Engineer: $40K

Consulting (15%):        $75K
  - Security assessment:  $25K
  - Application integration review: $25K
  - Best practices:       $25K

Tools & Testing (10%):   $50K
  - Design tools:        $15K
  - Testing tools:       $20K
  - Monitoring tools:    $15K

Documentation (5%):      $25K

**TOTAL:                $500K**
```

### Key Deliverables

✅ AIA Document (network architecture for applications)
✅ Data Flow Diagram (apps and networks)
✅ Security Architecture (encryption, auth, segmentation)
✅ Integration Points Specification
✅ Implementation Guide
✅ Support Runbooks
✅ Performance Baselines

### Critical Success Factors

- **Early application involvement** (Week 1, not Week 15)
- **Clear integration points** defined before implementation
- **Security review** completes before build
- **Testing includes real applications** (not just network)
- **Application team trained** on AIA model

---

## 2. LLD Development (Low Level Design)

### Project Scope
Detailed technical specifications for specific network components/segments

### Timeline & Cost Analysis

**LLD Project:**
- Timeline: 13 weeks (80% of 16 weeks)
- Cost: $425K (85% of $500K)
- Effort: Highly detailed, more implementation-focused

### LLD vs. AIA

| Aspect | AIA | LLD |
|--------|-----|-----|
| **Scope** | End-to-end application architecture | Specific segment or component |
| **Detail Level** | High-level design | Very detailed specifications |
| **Implementation Focus** | Application connectivity | Equipment configuration |
| **Testing** | Application-layer testing | Equipment-layer testing |
| **Example** | "Apps in DC, Branch, Cloud need to communicate" | "Router interfaces, VLANs, ACLs for Branch office" |

### Phase Breakdown

**Phase 1: Govern & Design (45% - 6 weeks)**
- Requirements gathering (detailed)
- Component selection and sizing
- Detailed configuration specifications
- Testing strategy definition
- Cost: $150K

**Phase 2: Authorize Change (10% - 1-2 weeks)**
- RFC with detailed specifications
- Equipment procurement approval
- Timeline confirmation
- Cost: $25K

**Phase 3: Implement & Validate (35% - 4-5 weeks)**
- Configure per LLD specifications
- Component-level testing
- Integration testing
- Acceptance testing
- Cost: $200K

**Phase 4: Transition & Improve (10% - 1-2 weeks)**
- Operations handover
- Support documentation
- Performance baselines
- Cost: $50K

### Skills Required

| Role | Level | Effort |
|------|-------|--------|
| Network Architect | Advanced | 250 hours |
| Senior Network Engineer | Advanced | 300 hours |
| Network Engineer | Intermediate | 200 hours |
| Test Engineer | Intermediate | 150 hours |
| Security Engineer | Intermediate | 100 hours |

**Total:** 1,000 hours (~7 FTE months)

### Cost Breakdown

```
Personnel (75%):        $318K
  - Network Architect:    $70K
  - Senior Engineer:      $80K
  - Network Engineer:     $60K
  - Test Engineer:        $50K
  - Security Engineer:    $30K

Equipment (10%):         $43K
  - Lab equipment:       $43K

Tools & Testing (10%):   $43K

Documentation (5%):      $21K

**TOTAL:                $425K**
```

### Key Deliverables

✅ Detailed Design Document (interface configs, IP addressing, etc.)
✅ Equipment Bill of Materials (BoM)
✅ Configuration Templates
✅ Test Plan and Results
✅ Implementation Checklist
✅ Support Documentation
✅ As-Built Diagram

---

## 3. New Branch Implementation (50% Timeline & Cost)

### Project Scope
Add new branch office with WAN, security, and access

### Timeline & Cost Analysis

**Branch Project:**
- Timeline: 8 weeks (50% of 16 weeks)
- Cost: $250K (50% of $500K)
- Effort: Well-defined scope, repeatable process

### Why Only 50%?

**Reasons for Lower Timeline/Cost:**
- ✅ Design already exists (use corporate standard)
- ✅ Equipment already procured (branch kit)
- ✅ Configuration templates ready
- ✅ Smaller scope (1 branch vs. entire network)
- ✅ Less design/approval cycles needed
- ✅ Support simpler (fewer devices)

### Phase Breakdown

**Phase 1: Govern & Design (20% - 1.5 weeks)**
- Customize corporate standard for location
- Site survey and requirements
- Simple design review
- Cost: $30K

**Phase 2: Authorize Change (10% - 0.5 weeks)**
- Quick RFC (standard format)
- Minimal review (no architecture review needed)
- Cost: $10K

**Phase 3: Implement & Validate (50% - 4 weeks)**
- Site deployment (2-3 days on-site)
- Configuration and testing
- Application connectivity verification
- Cost: $150K

**Phase 4: Transition & Improve (20% - 1-2 weeks)**
- Branch support team training
- Monitoring setup
- Support documentation
- Cost: $60K

### Skills Required

| Role | Level | Effort |
|------|-------|--------|
| Network Engineer | Intermediate | 150 hours |
| Field Technician | Foundation | 100 hours |
| Support Engineer | Intermediate | 50 hours |

**Total:** 300 hours (~2 FTE months)

### Cost Breakdown

```
Personnel (60%):        $150K
  - Network Engineer:    $70K
  - Field Tech:          $40K
  - Support:             $20K
  - Project Manager:     $20K

Equipment (25%):        $62K
  - Router, switch, firewall, WiFi

Installation (10%):     $25K
  - Site prep, cabling, labor

Documentation (5%):     $12K

**TOTAL:                $250K**
```

### Key Deliverables

✅ Site deployment checklist
✅ Configuration (copy of corporate standard)
✅ Physical & logical diagrams
✅ Support runbook
✅ Monitoring setup
✅ User connectivity guide

---

## 4. DMZ Implementation (80% Timeline & Cost)

### Project Scope
Design and implement Demilitarized Zone for external-facing applications/servers

### Timeline & Cost Analysis

**DMZ Project:**
- Timeline: 13 weeks (80% of 16 weeks)
- Cost: $400K (80% of $500K)
- Effort: High security focus, complex design

### Why 80%?

**Reasons for Higher Timeline/Cost:**
- ⚠️ Security architecture is complex
- ⚠️ Multiple security reviews required
- ⚠️ Compliance requirements (PCI-DSS, etc.)
- ⚠️ Detailed ACL design
- ⚠️ Extensive testing (security + application)
- ⚠️ Operational procedures critical

### Phase Breakdown

**Phase 1: Govern & Design (40% - 5-6 weeks)**
- Security requirements analysis
- Network segmentation design
- Firewall rule specification (detailed)
- Application server design
- Compliance validation
- Cost: $160K

**Phase 2: Authorize Change (15% - 2 weeks)**
- Security review (detailed)
- Compliance approval
- Risk assessment
- Multiple approval cycles
- Cost: $50K

**Phase 3: Implement & Validate (30% - 4 weeks)**
- DMZ network build
- Firewall rules implementation
- Application server deployment
- Security testing
- Penetration testing
- Cost: $120K

**Phase 4: Transition & Improve (15% - 2 weeks)**
- Security ops team training
- Monitoring and alerting setup
- Incident response procedures
- Cost: $70K

### Skills Required

| Role | Level | Effort |
|------|-------|--------|
| Security Architect | Advanced | 250 hours |
| Network Architect | Advanced | 150 hours |
| Security Engineer | Advanced | 200 hours |
| Network Engineer | Intermediate | 100 hours |
| Penetration Tester | Advanced | 100 hours |

**Total:** 800 hours (~5-6 FTE months)

### Cost Breakdown

```
Personnel (60%):        $240K
  - Security Architect:   $70K
  - Network Architect:    $40K
  - Security Engineer:    $60K
  - Network Engineer:     $30K
  - Penetration Tester:   $40K

Compliance/Assessment (20%): $80K
  - Compliance review:    $30K
  - Penetration testing:  $40K
  - Audit:                $10K

Equipment (10%):        $40K
  - Firewalls, monitoring, logging

Documentation (10%):    $40K

**TOTAL:                $400K**
```

### Key Deliverables

✅ Security Architecture Document
✅ Network Segmentation Diagram
✅ Firewall Rule Set (documented)
✅ Compliance Documentation
✅ Penetration Test Results
✅ Security Operations Procedures
✅ Incident Response Plan

---

## 5. VPN Implementation (80% Timeline & Cost)

### Project Scope
Implement site-to-site or remote-access VPN infrastructure

### Timeline & Cost Analysis

**VPN Project:**
- Timeline: 13 weeks (80% of 16 weeks)
- Cost: $400K (80% of $500K)
- Effort: Encryption and security-critical

### Why 80%?

**Reasons for Higher Timeline/Cost:**
- ⚠️ Cryptography expertise needed
- ⚠️ Certificate management complex
- ⚠️ Security reviews detailed
- ⚠️ Performance testing critical (encryption overhead)
- ⚠️ Extensive troubleshooting needed (VPN is complex)
- ⚠️ Disaster recovery testing

### Phase Breakdown

**Phase 1: Govern & Design (40% - 5-6 weeks)**
- Encryption standards selection
- Key exchange protocol design
- Certificate management strategy
- Performance requirements
- Disaster recovery design
- Cost: $160K

**Phase 2: Authorize Change (10% - 1-2 weeks)**
- Security review (cryptography)
- Change approval
- Timeline confirmation
- Cost: $40K

**Phase 3: Implement & Validate (35% - 4-5 weeks)**
- VPN infrastructure build
- Encryption configuration
- Certificate deployment
- Performance testing (throughput, latency)
- Failover testing
- Cost: $140K

**Phase 4: Transition & Improve (15% - 2 weeks)**
- Support team training (VPN troubleshooting)
- Monitoring setup (VPN tunnel status)
- Disaster recovery procedures
- Cost: $60K

### Skills Required

| Role | Level | Effort |
|------|-------|--------|
| Security Architect | Advanced | 200 hours |
| VPN/Encryption Specialist | Advanced | 150 hours |
| Network Engineer | Intermediate | 150 hours |
| Support Engineer | Intermediate | 100 hours |

**Total:** 600 hours (~4 FTE months)

### Cost Breakdown

```
Personnel (65%):        $260K
  - Security Architect:   $60K
  - VPN Specialist:       $70K
  - Network Engineer:     $50K
  - Support Engineer:     $40K
  - Project Manager:      $40K

Consulting (15%):       $60K
  - Cryptography review:  $30K
  - Performance validation: $30K

Tools (10%):            $40K
  - VPN appliances:      $20K
  - Certificate mgmt:    $10K
  - Monitoring:          $10K

Documentation (10%):    $40K

**TOTAL:                $400K**
```

### Key Deliverables

✅ VPN Architecture Document
✅ Encryption Standards Document
✅ Certificate Management Procedures
✅ Configuration Templates
✅ Performance Baseline Report
✅ Disaster Recovery Procedures
✅ Support Troubleshooting Guide

---

## Comparative Cost Analysis

### Full Projects (100% baseline = $500K, 16 weeks)

```
AIA Development:        $500K  |████████████████| 100%  16 weeks
LLD Development:        $425K  |██████████████  | 85%   13 weeks
Network Upgrade:        $500K  |████████████████| 100%  16 weeks
DMZ Implementation:     $400K  |██████████████  | 80%   13 weeks
VPN Implementation:     $400K  |██████████████  | 80%   13 weeks
New Branch:             $250K  |████████        | 50%   8 weeks
```

---

## Project Selection & Planning

### Quick Reference Matrix

| Project Type | Timeline | Cost | Complexity | When to Use |
|--------------|----------|------|-----------|------------|
| **AIA** | 16w | $500K | Highest | Multiple apps need network connectivity |
| **LLD** | 13w | $425K | High | Need detailed component specifications |
| **Upgrade** | 16w | $500K | High | Replace/modernize existing infrastructure |
| **DMZ** | 13w | $400K | High | Deploy external-facing services |
| **VPN** | 13w | $400K | High | Need secure remote/site-to-site connectivity |
| **Branch** | 8w | $250K | Medium | Add new office (use corporate standard) |

---

## Combined Project Scenarios

### Scenario 1: New Branch with VPN
**Goal:** Add branch office with secure connectivity to HQ

- Phase 1: Design (branch + VPN architecture)
- Phase 2: Approve (single RFC, combined review)
- Phase 3: Implement (branch equipment + VPN setup)
- Phase 4: Handover (operations training)

**Timeline:** 11 weeks (50% branch + 80% VPN, some overlap)
**Cost:** $350K (combined)
**Team:** 6-8 people

### Scenario 2: DMZ + Application Architecture
**Goal:** Deploy external applications with proper segmentation

**Approach:**
1. AIA phase (understand app architecture)
2. DMZ design (network segmentation)
3. Combined implementation
4. Single approval/handover

**Timeline:** 18 weeks (some parallel work)
**Cost:** $700K (combined)
**Team:** 10-12 people

---

## Tips for Cost Management

### Reduce Timeline/Cost

✅ Use corporate standards (not custom design)
✅ Reuse existing equipment where possible
✅ Parallel approval processes
✅ Leverage existing team skills
✅ Minimize changes to production network

### When to Invest (Higher Cost OK)

✅ Security is critical (DMZ, VPN, AIA)
✅ Affects multiple applications
✅ Compliance requirements
✅ High availability needed
✅ Performance sensitive

### Cost Estimation Steps

1. Identify project type (AIA, DMZ, Branch, etc.)
2. Use timeline/cost factor (50-100%)
3. Adjust for team skills (more junior = longer)
4. Add contingency (10-20%)
5. Present to leadership

---

## Next Steps

1. **Identify your project type** from above
2. **Use the cost breakdown** as estimate
3. **Assess team skills** (do you have needed expertise?)
4. **Plan training** if skills gaps exist
5. **Schedule work** per phase breakdown
6. **Track against baselines** (adjust as needed)

---

**Related:**
- [Network Skills Framework](skills-framework.md)
- [Skills Integration with Flowchart](skills-and-flowchart.md)
- [Project Flowchart ITIL 4](../reference/itil-framework.md)
