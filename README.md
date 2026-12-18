# Project Flowchart Skill

Create end-to-end project plans with ITIL 4-aligned governance flowcharts, milestone tracking, and supporting artifacts.

## Overview

This Claude skill helps teams establish clear project governance by generating:

- **Interactive Project Questionnaire** (Claude Doc + exportable template)
  - Business need and drivers
  - Technical specification and constraints
  - Approval and compliance requirements

- **Project Flowchart** (template-based, selectable by project type)
  - Governed & Design phase
  - Authorize Change phase
  - Implement & Validate phase
  - Transition & Improve phase
  - Decision gates and approval checkpoints

- **Milestone Tracking Table**
  - Phase-to-task mapping
  - Status tracking (To-Do / In Progress / Done)
  - Owner assignment and due dates
  - Dependencies on flowchart gates

- **Supporting Artifacts**
  - Security & Compliance Checklist (tied to approval gates)
  - Risk Assessment Template (impact/likelihood/mitigation)
  - Stakeholder Communication Plan (notifications & escalation triggers)
  - Implementation Runbook (step-by-step procedures with rollback)

## Supported Project Types

1. **Infrastructure Deployment** — Server upgrades, network changes, storage rollouts, appliance implementations (F5, Citrix, etc.)
2. **Software Development & Release** — Application launches, platform updates, library upgrades, code deployments
3. **Cloud Migration** — On-prem to cloud, infrastructure refactoring, multi-cloud strategies
4. **Organizational Change** — Process redesign, tool rollout, training programs, compliance initiatives

## Project Flowchart Visualization

```
START
  ↓
Authorize Project (Gate 0)
  ↓
Assess Services & Dependencies
  ↓
Design High-Level Solution (AIA) ← DESIGN GATE 1: AIA Approved
  ↓
Design Detailed Solution (LLD) ← DESIGN GATE 2: LLD Approved
  ↓
Create Change Request
  ↓
CAB Review & Authorization ← GATE 2: Change Authorization Approved
  ↓
Readiness Assessment
  ↓
Implement Approved Scope
  ↓
Run Acceptance Tests
  ↓
Operational Handover
  ↓
END: Project Complete
```

**[📊 Download Professional Flowchart (SVG)](docs/examples/ITIL4-DataCenter-Flowchart.svg)**

This flowchart shows the complete ITIL 4-aligned project governance with:
- 4 Major Phases with decision gates
- Two-phase design approval (AIA → LLD)
- Change Authorization before procurement
- Readiness & acceptance checkpoints
- Failure/rollback paths with feedback loops

## Usage

Invoke the skill with a project description. For example:

> "Create a project plan for a Citrix VDI rollout to 2,000 users. 16-week timeline, $500K budget. We need security approval, risk assessment, stakeholder comms plan, and implementation runbook."

The skill will generate:
- Interactive questionnaire (Claude Doc) with example data
- Exportable project plan template
- Flowchart matching the project type
- Milestone tracking table
- Supporting templates

## Directory Structure

```
project-flowchart/
├── SKILL.md                           # Skill instructions
├── README.md                          # This file
├── references/
│   ├── flowchart-templates.md         # Template selection guide
│   ├── template-infrastructure.md     # Infrastructure deployment flowchart
│   ├── template-software.md           # Software release flowchart
│   ├── template-cloud-migration.md    # Cloud migration flowchart
│   └── template-organizational-change.md # Organizational change flowchart
└── evals/
    ├── infrastructure-citrix-vdi/     # Test case: Citrix VDI rollout
    ├── cloud-migration-aws/           # Test case: AWS migration
    └── software-release-mobile-app/   # Test case: Mobile app release
```

## Installation

### Option 1: Claude.ai Settings (Recommended)
1. Go to your Claude.ai skill settings
2. Import this skill by uploading the `.skill` file or copying the SKILL.md content

### Option 2: Claude Code CLI
```bash
claude skill import project-flowchart.skill
```

### Option 3: Manual Setup
Copy the `SKILL.md` file to your Claude skills directory.

## Examples

**Live Documentation Site:** https://christopherwhull.github.io/project-flowchart/examples/

### Data Center Network Modernization (Infrastructure + AIA)
- **Timeline**: 20 weeks (16 base + 4 AIA development)
- **Scope**: Core/distribution switch upgrade, modern load balancing, security tier
- **Budget**: $600,000
- **Teams**: Network Architect, Solutions Architect, QA, Project Manager
- **Key Feature**: AIA (Application Integration Architecture) development with 100% cost/timeline factor
- **Vendors**: Arista (switching), F5 (load balancing), Palo Alto Networks (security)
- **Template**: Infrastructure Deployment
- **View:** https://christopherwhull.github.io/project-flowchart/examples/data-center-modernization/

### Citrix VDI Rollout (Infrastructure)
- **Timeline**: 16 weeks
- **Scope**: 2,000 users, replace thin clients with VDI
- **Teams**: IT Security, Infrastructure, Service Delivery
- **Template**: Infrastructure Deployment

### AWS Migration (Cloud Migration)
- **Timeline**: 20 weeks
- **Scope**: 30 on-prem VMs, 5 databases to AWS
- **Compliance**: HIPAA
- **Strategy**: Phased cutover with 30-day decommissioning period
- **Template**: Cloud Migration

### Mobile App v3.0 Release (Software)
- **Timeline**: 8 weeks
- **Scope**: 2M monthly active users
- **Strategy**: Canary rollout (5% → 50% → 100%)
- **Template**: Software Release

## Key Features

✅ **ITIL 4 Alignment** — All flowcharts follow proven governance phases with decision gates
✅ **Template-Based** — Automatically select flowchart structure based on project type
✅ **Approval-First** — Gates are explicit; flowchart shows where approvals are needed
✅ **Risk-Aware** — Security/compliance checks and risk assessments tied directly to flowchart phases
✅ **Operational Handover** — Implementation runbook ensures knowledge transfer and support continuity
✅ **Governance Transparency** — All templates are editable; customize per organizational needs

## Author

Christopher Hull  
Created: December 2026

## License

This skill is provided as-is for project planning and governance.

## Contributing

To improve this skill:
1. Test with your own projects
2. Document learnings in the risk assessment and lessons learned sections
3. Share feedback on flowchart effectiveness and gate clarity
4. Report any missing decision points or approval requirements
