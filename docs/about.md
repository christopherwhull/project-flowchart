# About Project Flowchart

## Overview

**Project Flowchart** is a Claude skill for creating end-to-end project plans with ITIL 4-aligned governance flowcharts, milestone tracking, and IT infrastructure vendor selection.

## What It Solves

### Problem
Organizations struggle with:
- **Unclear project governance** — What decisions need approval? When?
- **Scattered documentation** — Questionnaires, flowcharts, checklists all over the place
- **Missed compliance gates** — Security and regulatory requirements overlooked
- **Poor vendor selection** — Choosing IT infrastructure vendors without structured evaluation

### Solution
Project Flowchart provides:
- **One-stop project planning** — Questionnaire, flowchart, milestones, checklists, all in one place
- **Clear governance** — ITIL 4-aligned phases with explicit approval gates
- **Built-in compliance** — Security and risk assessment tied to project phases
- **Vendor evaluation framework** — Comprehensive methodology for infrastructure vendor selection

## Design Principles

### 1. ITIL 4 Alignment
All projects follow the same four-phase governance model:
- **Govern & Design** — Plan and get approval
- **Authorize Change** — Classify change and schedule
- **Implement & Validate** — Execute and verify
- **Transition & Improve** — Handover and learn

This provides consistency and clarity across all projects.

### 2. Template-Based, Not One-Size-Fits-All
Different project types have different needs:
- Infrastructure Deployment (network upgrades, server rollouts)
- Software Development & Release (app launches, deployments)
- Cloud Migration (on-prem to cloud transitions)
- Organizational Change (process redesign, tool rollout)

The skill selects the right template based on your project type.

### 3. Approval-First Governance
Approval gates are explicit:
- "Design & security approved?" — Yes continues, No loops back for fixes
- "Authorized & scheduled?" — Formal approval before spending resources
- "Criteria met?" — Validation that project met original requirements

This prevents surprises and rework.

### 4. Risk-Aware from Day One
Security and compliance are not afterthoughts:
- Security checklist tied to flowchart phases
- Risk assessment for common issues
- Vendor lock-in assessment for infrastructure projects
- Mitigation strategies for identified risks

### 5. Operational Readiness
Projects fail at handoff. We prevent that:
- Implementation runbook with step-by-step procedures
- Pre/post deployment checklists
- Support team training plan
- Monitoring and escalation procedures

### 6. Fully Customizable
One size never fits all. All templates are editable:
- Adjust milestone dates and owners
- Add organization-specific gates
- Modify success criteria
- Extend with additional sections

## Who It's For

### Infrastructure Teams
Plan network upgrades, evaluate vendors, track deployments with clear governance.

### DevOps / Release Teams
Coordinate software releases across multiple environments with approval gates and runbooks.

### Project Managers
Create consistent project plans with risk assessment and stakeholder communication.

### Security & Compliance
Ensure security reviews and compliance requirements are built into every project phase.

### Organizational Leaders
Establish consistent project governance across the entire organization.

## Key Features

✅ **ITIL 4-Aligned** — Industry-standard governance framework with proven gates
✅ **Template-Based** — Customize per project type; don't force one-size-fits-all
✅ **Approval-First** — Clear gates showing where approvals are needed
✅ **Risk-Aware** — Security/compliance tied directly to project phases
✅ **Fully Editable** — All templates customizable per organizational needs
✅ **Networking Focus** — Comprehensive IT infrastructure vendor selection framework
✅ **Multi-Phase** — Covers entire project lifecycle from planning to improvement

## History

Created: 2026-12-18
Latest Update: 2026-12-18
Current Version: 1.0

## Author

**Christopher Hull**
Network Architect / Infrastructure Engineer
[GitHub](https://github.com/christopherwhull)
[LinkedIn](https://linkedin.com/in/christopherwhull)

## License

MIT License — Feel free to use, modify, and share.

## Contributing

Found an issue? Have a suggestion? Open an issue or PR on [GitHub](https://github.com/christopherwhull/project-flowchart).

## Feedback

Questions or feedback? 
- Check the [FAQ](reference/faq.md)
- Review the [Examples](examples/citrix-vdi.md)
- Open an issue on GitHub

---

**Get started:** [Getting Started Guide](getting-started.md)
