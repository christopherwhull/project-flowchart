# Organizational Change Flowchart Template

For: Process redesign, tool rollout, training programs, compliance initiatives, organizational restructuring

## Mermaid Diagram (Abbreviated)

```mermaid
flowchart TD
    START([START]) --> SPONSOR["Secure Executive Sponsorship<br/>Sponsor • scope • success criteria • change management budget"]
    SPONSOR --> APPROVED{Approved &<br/>Funded?}
    APPROVED -->|No| REWORK["Rework Proposal<br/>Adjust scope, timeline, or business case"]
    REWORK --> SPONSOR
    
    APPROVED -->|Yes| ASSESS["Assess Current State<br/>Process mapping • stakeholder interviews • pain points<br/>Organizational readiness • capability gaps"]
    ASSESS --> DESIGN["Design Future State<br/>New process/tool • roles and responsibilities<br/>Training approach • success metrics • resistance mitigation"]
    DESIGN --> PILOT{Pilot with<br/>early adopters?}
    
    PILOT -->|Yes| PILOT_GROUP["Pilot with Early Adopters<br/>Select team • 2-4 week trial • gather feedback<br/>Refine process and training materials"]
    PILOT_GROUP --> PILOT_OK{Pilot<br/>successful?}
    PILOT_OK -->|No| ITERATE["Iterate Process<br/>Address feedback, redesign, re-pilot"]
    ITERATE --> PILOT_GROUP
    PILOT_OK -->|Yes| STAKEHOLDER_ALIGN
    
    PILOT -->|No| STAKEHOLDER_ALIGN["Stakeholder Alignment<br/>Leadership buy-in • communication plan<br/>Rollout timeline • support model confirmed"]
    STAKEHOLDER_ALIGN --> COMMS_PLAN["Communication Kickoff<br/>Announce change • explain why • address concerns<br/>Share vision and timeline"]
    
    COMMS_PLAN --> TRAINING["Training & Enablement<br/>Workshops • documentation • job aids • champions network<br/>Train-the-trainer program"]
    TRAINING --> TRAINED{Training<br/>complete & understood?}
    TRAINED -->|No| RETRAIN["Additional Training<br/>One-on-ones, follow-up sessions"]
    RETRAIN --> TRAINING
    
    TRAINED -->|Yes| READINESS["Readiness Gate<br/>Support team trained • communication complete<br/>Help desk briefed • escalation path clear"]
    READINESS --> READY{Ready?}
    READY -->|No| GAPS["Close Gaps<br/>Complete outstanding items"]
    GAPS --> READINESS
    
    READY -->|Yes| LAUNCH["Go-Live / Rollout<br/>Phased or big-bang • monitor adoption<br/>Log feedback and issues"]
    LAUNCH --> SUPPORT["Active Support Phase<br/>Help desk available • champions field questions<br/>Collect feedback, fix issues quickly"]
    SUPPORT --> ADOPTION{Adoption &<br/>satisfaction OK?}
    
    ADOPTION -->|Issues| ESCALATE["Manage Issues<br/>Major blockers → escalate to sponsor<br/>Process adjustments, additional training"]
    ESCALATE --> SUPPORT
    
    ADOPTION -->|Yes| HANDOVER["Handover to Business<br/>Document new process • update procedures<br/>Train sustainment team • establish support model"]
    HANDOVER --> CLOSE["Close Change & Celebrate<br/>Document lessons learned<br/>Acknowledge contributors"]
    
    CLOSE --> IMPROVE["Continuous Improvement<br/>Monitor adoption metrics • gather feedback<br/>Plan enhancements for future"]
    IMPROVE --> END_SUCCESS([END - Change Embedded])
    
    style START fill:#2d9d78
    style END_SUCCESS fill:#2d9d78
    style ESCALATE fill:#d4a574
    style ITERATE fill:#d4a574
    style RETRAIN fill:#d4a574
    style GAPS fill:#d4a574
    style REWORK fill:#d4a574
    style SPONSOR fill:#4a7c9e
    style ASSESS fill:#4a7c9e
    style DESIGN fill:#4a7c9e
    style PILOT_GROUP fill:#4a7c9e
    style STAKEHOLDER_ALIGN fill:#4a7c9e
    style COMMS_PLAN fill:#4a7c9e
    style TRAINING fill:#4a7c9e
    style READINESS fill:#4a7c9e
    style LAUNCH fill:#4a7c9e
    style SUPPORT fill:#4a7c9e
    style HANDOVER fill:#4a7c9e
    style CLOSE fill:#4a7c9e
```

## Key Decision Gates

| Gate | Purpose |
|------|---------|
| **Approved & Funded?** | Ensures executive sponsorship and budget allocated |
| **Pilot successful?** | De-risks rollout; validates process and training approach |
| **Training complete?** | Ensures people understand new process before go-live |
| **Adoption & satisfaction OK?** | Confirms change is working; determines if adjustments needed |

## Rollout Strategies

### Big-Bang Rollout
- Everyone goes live same day/week
- Faster completion
- Higher risk (more people affected simultaneously)
- Best for: Small organizations, low-complexity changes

### Phased Rollout
- Migrate by department, region, or user group
- Lower risk per phase
- Longer overall timeline
- Best for: Large organizations, complex changes

### Pilot-First Approach
- Small group first (early adopters)
- Gather feedback, refine
- Full rollout after validation
- Reduces resistance and surprises

## Phase Descriptions

### Phase 1: Sponsor & Design (3-6 weeks)
- Secure executive sponsor and budget
- Assess current state and pain points
- Design future state and success metrics
- Develop training and support plan
- Pilot with early adopters if appropriate

**Outputs**: Change vision, design document, pilot report (if applicable)

### Phase 2: Stakeholder Alignment (1-2 weeks)
- Get leadership buy-in
- Create communication plan
- Brief support/help desk teams
- Share vision, timeline, and FAQ

**Outputs**: Communication plan, FAQ, support briefing materials

### Phase 3: Training & Preparation (2-4 weeks)
- Run training workshops
- Distribute job aids and documentation
- Establish "change champions" network
- Conduct train-the-trainer for support staff
- Confirm readiness

**Outputs**: Training materials, trained support staff, readiness sign-off

### Phase 4: Go-Live & Stabilization (1-4 weeks)
- Execute rollout (phased or big-bang)
- Run active support during stabilization period
- Collect feedback and fix issues quickly
- Monitor adoption metrics

**Outputs**: Adoption metrics, feedback summary, issue resolution log

### Phase 5: Handover & Improvement (Ongoing)
- Document new process in procedures
- Train sustainment team
- Establish ongoing support model
- Gather lessons learned
- Plan enhancements

**Outputs**: Updated procedures, lessons learned doc, improvement backlog

## Example: HR System Implementation
1. **Sponsor**: CFO approves budget, VP HR is sponsor, timeline = 12 weeks
2. **Design**: Current state = spreadsheets, future state = integrated HR platform
3. **Pilot**: Finance team pilots for 3 weeks, feedback drives training improvements
4. **Stakeholder Alignment**: All-hands announcement, explain automation benefits and timeline
5. **Training**: Workshops for HR staff, managers, employees; job aids for time entry, benefits
6. **Go-Live**: Phased by department over 4 weeks; help desk available; daily standups
7. **Support**: Active support for 2 weeks post-launch; champions answer common questions
8. **Handover**: HR procedures updated, HR coordinator handles day-to-day support
9. **Improvement**: Monitor ticket volume, gather feedback, plan Phase 2 enhancements

## Example: Quality Process Redesign
1. **Sponsor**: COO sponsors, goal = reduce defect escape rate from 2% to 0.5%
2. **Design**: Introduce peer review and automated testing
3. **Pilot**: Dev team A pilots for 4 weeks, reduces defects by 65%
4. **Alignment**: Share pilot results, explain process benefits to all dev teams
5. **Training**: Code review workshops, automated test training, pair programming mentoring
6. **Go-Live**: Roll out to Dev team B, then C (phased monthly)
7. **Support**: QA lead available for questions; pair programming sessions
8. **Handover**: Document review guidelines, merge into engineering handbook
9. **Improvement**: Monitor defect metrics, refine process based on team feedback
