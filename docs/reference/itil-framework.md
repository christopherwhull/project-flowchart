# ITIL 4 Framework Reference

This skill uses **ITIL 4** (Information Technology Infrastructure Library 4) as its governance framework. ITIL 4 is the modern approach to IT Service Management.

## What is ITIL 4?

ITIL 4 is a comprehensive framework for managing IT services and infrastructure. It emphasizes:
- **Value** — Focus on customer and user value
- **Co-Creation** — Collaboration with customers and partners
- **Holistic** — Integrated approach (not siloed)
- **Continual Improvement** — Always learning and optimizing

## Four Governance Phases

The Project Flowchart skill uses ITIL 4's core governance model with four phases:

### Phase 1: Govern & Design
**Purpose:** Plan and design the solution

**Key Activities:**
- Define business need and objectives
- Identify stakeholders and success criteria
- Design solution architecture
- Conduct security and compliance review
- Get design approval

**Key Questions:**
- What problem are we solving?
- What are the constraints?
- Is this the right approach?
- Do we have all necessary approvals?

**Output:** Approved design document and project charter

---

### Phase 2: Authorize Change
**Purpose:** Get formal approval and schedule implementation

**Key Activities:**
- Classify the change (emergency vs. normal)
- Prepare RFC (Request for Change)
- Review impacts and dependencies
- Get change approval
- Schedule implementation

**Key Questions:**
- What type of change is this?
- What could go wrong?
- Are there conflicts with other changes?
- Do we have approval and schedule?

**Output:** Approved change record with scheduled window

---

### Phase 3: Implement & Validate
**Purpose:** Execute the change and verify it works

**Key Activities:**
- Verify readiness (all prerequisites met)
- Execute implementation per plan
- Monitor for issues and failures
- Run acceptance tests
- Handle any incidents
- Verify success criteria met

**Key Questions:**
- Are we ready to proceed?
- Did it work as planned?
- Are there any unexpected impacts?
- Do we meet the original requirements?

**Output:** Implementation evidence and acceptance sign-off

---

### Phase 4: Transition & Improve
**Purpose:** Hand off to operations and capture learnings

**Key Activities:**
- Operational handover to support team
- Update documentation and runbooks
- Train support staff
- Close the change
- Conduct post-implementation review
- Identify improvements

**Key Questions:**
- Is the team ready to support this?
- What did we learn?
- What could we improve?
- What's the roadmap for next phases?

**Output:** Lessons learned and improvement backlog

---

## Decision Gates

Each phase includes decision gates that require approval before proceeding:

| Phase | Gate | Requirement |
|-------|------|-------------|
| **Govern & Design** | "Design & Security Approved?" | Architecture review, security sign-off |
| **Authorize Change** | "Authorized & Scheduled?" | Change approval, maintenance window confirmed |
| **Implement & Validate** | "Readiness Gate" | Access, backups, monitoring, support ready |
| **Implement & Validate** | "Criteria Met?" | Acceptance tests pass, success criteria met |
| **Transition & Improve** | "Operational Readiness?" | Support team trained, documentation complete |

## Why ITIL 4?

### Industry Standard
- Used by thousands of organizations worldwide
- Proven framework for 30+ years
- Regularly updated (ITIL 4 is the latest version)

### Risk Mitigation
- Explicit gates prevent surprises
- Approval checkpoints ensure oversight
- Security and compliance built-in

### Operational Excellence
- Clear handoff to support teams
- Documented procedures and runbooks
- Continuous improvement mindset

### Scalability
- Works for small changes and large programs
- Adaptable to any project type
- Can be customized per organization

## ITIL 4 Key Concepts

### Service Value Chain
ITIL 4 emphasizes the Service Value Chain with six activities:
1. **Plan** — Understand needs and design services
2. **Improve** — Continually enhance services
3. **Engage** — Understand stakeholders
4. **Design & Transition** — Design and implement services
5. **Obtain/Build** — Get resources and build solutions
6. **Deliver & Support** — Deliver services and support users

The Project Flowchart skill maps to these activities across its four phases.

### Continual Improvement Model (PDCA)
All four phases follow the **Plan-Do-Check-Act** cycle:
- **Plan** (Govern & Design) — What do we want to achieve?
- **Do** (Authorize & Implement) — How do we do it?
- **Check** (Validate) — Did we achieve what we wanted?
- **Act** (Improve) — How do we do better next time?

## Official ITIL 4 Resources

### Books (Official Publications)
- **ITIL 4 Foundation: Creating and Delivering Value** (2019)
  - Entry-level certification book
  - Best for understanding ITIL 4 fundamentals
  - Published by Axelos
  - [Publisher Link](https://www.axelos.com/certifications/itil-certifications)

- **ITIL 4 Specialist: Create, Deliver and Support**
  - Covers service design and delivery
  - Deeper dive into governance

- **ITIL 4 Leader: Digital and IT Strategy**
  - For leaders and managers
  - Strategic IT management

### Official Websites
- **Axelos Official Site:** https://www.axelos.com/
  - Official ITIL 4 publisher and certification body
  - Certifications, training, resources

- **ITIL Best Practice:** https://www.itil-officialsite.com/
  - Comprehensive ITIL resource hub
  - Guidance and reference materials

- **ITIL Community:** https://www.itilcommunity.com/
  - Community forums and discussions
  - Best practices and case studies

### Training & Certification
- **ITIL 4 Foundation Certification**
  - Entry-level 2-day course
  - Validates understanding of ITIL 4 fundamentals
  - Required for more advanced certifications

- **ITIL 4 Specialist Certifications**
  - Service Design & Transition
  - Service Management Professional (SMP)
  - Deeper expertise in specific areas

- **ITIL 4 Managing Professional (MP)**
  - Intermediate level
  - Demonstrates practical application

- **ITIL 4 Strategic Leader**
  - Advanced level
  - For directors and senior managers

### Learning Resources
- **ITIL 4 Blog:** https://www.axelos.com/resource-hub
  - Latest ITIL 4 articles and insights
  - Best practices and case studies

- **ITIL 4 Certification Path:**
  ```
  Foundation (2 days)
       ↓
  Specialist Certifications (1-2 days each)
       ↓
  Managing Professional (various paths)
       ↓
  Strategic Leader (advanced)
  ```

## Mapping to Project Flowchart

| ITIL 4 Concept | Project Flowchart |
|---|---|
| Service Value Chain Activities | Four phases (Govern, Authorize, Implement, Transition) |
| Plan-Do-Check-Act | Each phase includes these elements |
| Change Management | Authorize Change phase with RFC and gates |
| Risk Management | Risk assessment template and vendor lock-in analysis |
| Compliance | Security & compliance checklist per phase |
| Continual Improvement | Lessons learned and improvement backlog |
| Service Design | Govern & Design phase with architectural review |
| Service Transition | Transition & Improve phase with operational handover |

## Common ITIL 4 Terminology

| Term | Definition | In Project Flowchart |
|------|-----------|-----|
| **Change** | A modification to IT infrastructure or service | The project itself |
| **RFC** | Request for Change; formal request for a change | Included in Authorize Change phase |
| **CAB** | Change Advisory Board; reviews and approves changes | Implicit in approval gates |
| **Service Owner** | Responsible for a service end-to-end | Project sponsor in our model |
| **Change Manager** | Manages the change process | Project manager in our model |
| **Continual Improvement** | Always seeking to optimize | Transition & Improve phase |
| **Service Value** | The benefit delivered to customers | Success criteria in questionnaire |

## How Project Flowchart Uses ITIL 4

### Governance Structure
✅ Uses ITIL 4's proven four-phase model
✅ Includes explicit approval gates per ITIL 4 best practices
✅ Emphasizes service value and customer outcomes
✅ Builds in security, compliance, and risk management

### Best Practices Included
✅ Change classification (emergency vs. normal)
✅ Readiness gates before implementation
✅ Acceptance testing and validation
✅ Operational handover and support training
✅ Lessons learned and continual improvement

### Customization for Your Organization
✅ All templates are editable
✅ Adjust gates per your approval hierarchy
✅ Add organization-specific compliance requirements
✅ Modify phase names and terminology

## References

### Official ITIL 4 Resources
- **Axelos (Official Publisher):** https://www.axelos.com/
- **ITIL Official Community:** https://www.itilcommunity.com/
- **ITIL 4 Certification:** https://www.axelos.com/certifications/itil-certifications

### Recommended Reading
- "ITIL 4 Foundation: Creating and Delivering Value" — Axelos
- "ITIL 4 Service Management as a Practice" — Axelos
- "ITIL 4 Essentials" — Ruth Backwell

### Additional Resources
- ITIL 4 Blog and Articles: https://www.axelos.com/resource-hub
- ITIL 4 Community Forums: https://www.itilcommunity.com/
- Best Practice Guidance: https://www.itil-officialsite.com/

## Questions?

For more information on ITIL 4:
- Take the [ITIL 4 Foundation course](https://www.axelos.com/certifications/itil-certifications)
- Read the official books from Axelos
- Join the [ITIL Community](https://www.itilcommunity.com/)
- Review [Axelos resources](https://www.axelos.com/resource-hub)

---

**Next:** See how the [Project Flowchart skill](../index.md) applies ITIL 4 to your projects.
