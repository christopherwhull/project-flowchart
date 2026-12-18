---
name: project-flowchart
description: Create structured project plans with governance flowcharts and milestone tracking. Use this skill whenever a user needs to plan a project, especially infrastructure, software deployment, cloud migration, or organizational change. For IT infrastructure and networking projects, includes vendor/manufacturer selection and evaluation. The skill captures business needs, technical specs, vendor requirements, and approval requirements via an interactive questionnaire, then generates an ITIL-aligned flowchart, milestone tracking table, security/compliance checklist, risk assessment, stakeholder communication plan, and implementation runbook. Integrates with comprehensive infrastructure documentation including performance targets, cross-team coordination, wireless deployment, disaster recovery, and ISP failover strategies. Triggers on phrases like "create a project plan", "build a project framework", "set up project governance", "project intake", "infrastructure vendor selection", "network infrastructure plan", "select networking vendor", or "evaluate manufacturers".
compatibility: Requires Claude Docs integration for creating living documents
references:
  - "Project Performance Targets & Metrics - Performance targets, SLA definitions, capacity planning"
  - "Cross-Team Coordination Guide - Multi-team testing and operations coordination"
  - "Infrastructure Tier Configuration - Specific configurations for dev/stg/prod tiers"
  - "Wireless WAP Deployment Guide - Multi-branch wireless infrastructure planning"
  - "Procurement & Deployment Delays - Timeline management and delay cascade analysis"
  - "Guest Portal & ISP Failover - Guest service and network failover testing"
---

# Project Flowchart Skill

Create end-to-end project plans with governance flowcharts, milestone tracking, and supporting artifacts. Integrated networking infrastructure vendor/manufacturer selection for IT infrastructure projects.

## Overview

This skill guides users through a structured intake process to establish clear project governance. It generates:

1. **Project Questionnaire** (Claude Doc + exportable template)
   - Business need and drivers
   - Technical specification and constraints
   - Approval and compliance requirements

2. **Project Flowchart** (template-based, selectable by project type)
   - Governs & Design phase
   - Authorize Change phase
   - Implement & Validate phase
   - Transition & Improve phase
   - Decision gates and approval checkpoints

3. **Milestone Tracking Table**
   - Phase-to-task mapping
   - Status tracking (To-Do / In Progress / Done)
   - Owner assignment and due dates
   - Dependencies on flowchart gates

4. **Supporting Artifacts**
   - Security & Compliance Checklist (tied to approval gates)
   - Risk Assessment Template (impact/likelihood/mitigation)
   - Stakeholder Communication Plan (notifications & escalation triggers)
   - Implementation Runbook (step-by-step procedures with rollback)

## Workflow

### Step 1: Understand Project Type

Ask the user to identify their project category so you can select the right flowchart template:

- **Infrastructure Deployment** (e.g., Citrix VDI, F5 Load Balancer, network upgrades)
- **Software Development & Release** (e.g., application launches, platform migrations)
- **Cloud Migration** (e.g., on-prem to AWS, infrastructure refactoring)
- **Organizational Change** (e.g., process redesign, tool rollout, compliance initiatives)
- **Custom/Other** (use ITIL 4 framework as base)

If the user describes a project without naming a category, infer it from context.

### Step 2: Create the Interactive Questionnaire (Claude Doc)

Generate a Claude Doc with these sections:

**A. Business Need**
- Problem statement / business driver
- Project scope and objectives
- Success criteria and KPIs
- Stakeholders and decision-makers
- Timeline and constraints

**B. Technical Specification**
- Architecture / design approach
- Technologies and tools required
- Integration points and dependencies
- Performance and security requirements
- Disaster recovery / rollback strategy

**C. Architecture & Design Development** (for complex/infrastructure projects)

⚠️ **CRITICAL: TWO-PHASE DESIGN APPROVAL PROCESS**

**PHASE 1: HIGH-LEVEL DESIGN (AIA - Application Integration Architecture)**
- Request for High-Level Design (Scope, requirements, stakeholders, timeline)
- **Gate 1 Approval:** AIA Design Response (architecture approach, integration strategy, risks, rough estimates)
- Must be signed off by Project Lead, Technical Lead, Business Sponsor
- Establishes the "big picture" before detailed design

- **AIA (Application Integration Architecture) - HIGH-LEVEL DESIGN:** 
  - Which applications/systems need to communicate?
  - What are the data flows and integration points?
  - How many environments? (dev, stg, prod, geographic regions)
  - Architecture pattern (hub-spoke, mesh, hierarchical, etc.)
  - High-level redundancy and failover strategy
  - Security model (zones, access controls, encryption)
  - Is AIA development needed? (100% timeline/cost factor)
  - Who is responsible for connectivity validation?
  - See [AIA Skill Set Development](docs/networking/aia-skill-set.md) for team composition and delivery methodology

**PHASE 2: DETAILED DESIGN (LLD - Low Level Design)**
- Request for Detailed Design (Based on approved AIA, detailed requirements, specific components)
- **Gate 2 Approval:** LLD Design Response (specific models, configurations, BOM, resource plan, testing procedures)
- Must be signed off by all stakeholders, Infrastructure Manager, Security/Compliance
- Ready for procurement and implementation

- **LLD (Low Level Design) - DETAILED/COMPONENT DESIGN:**
  - Specific hardware models and quantities
  - IP addressing scheme and network layout
  - Configuration details for each component
  - Bill of Materials (BOM) with costs
  - Detailed resource and timeline estimates
  - Testing procedures and acceptance criteria (reference [Load Testing Scenarios](guide/project-performance-targets.md#load-testing-scenarios))
  - Disaster recovery and failover testing procedures (reference [DR Testing](guide/project-performance-targets.md#disaster-recovery-testing))
  - Rollback strategy and procedures
  - Scope: Entire network vs. specific segment/component?

**DESIGN GATE SEQUENCING:**
1. Business/Technical Requirements → Approval
2. Request for High-Level Design (AIA) → AIA Design Response
3. **GATE 1 APPROVAL** → Proceed to Detailed Design (requires all stakeholder sign-off on AIA)
4. Request for Detailed Design (LLD) → LLD Design Response
5. **GATE 2 APPROVAL** → Proceed to Procurement & Implementation (requires all stakeholder sign-off on LLD)
  - Is LLD development needed? (80% timeline/cost factor)
  - Configuration template reuse possible?
  - See [LLD Skill Set Development](docs/networking/lld-skill-set.md) for team composition and delivery methodology

- **Change Complexity Assessment:**
  - Estimated number of changes: ?
  - Number of supporting platforms affected: ?
  - Complexity multiplier: Changes × Platforms (impacts timeline/cost)
  - Are changes interdependent?
  - Parallel or sequential implementation?

**D. Vendor/Manufacturer Selection** (for infrastructure projects)
- Required vendor categories (routers, switches, firewalls, load balancers, etc.)
- Vendor evaluation criteria (cost, performance, support, compliance)
- Preferred vendors and alternatives
- Integration requirements and compatibility
- Vendor lock-in risks and mitigation
- Support and maintenance SLAs

**E. Approval & Compliance Requirements**
- Regulatory/compliance needs (HIPAA, SOC2, PCI-DSS, etc.)
- Required approvals and sign-offs
- Security review requirements
- Change management process
- Escalation triggers

Create this as an editable Claude Doc. Title it: `[Project Name] - Project Plan Intake Questionnaire`.

### Step 3: Generate Milestone Tracking Table

Create a table with these columns:

| Phase | Milestone / Task | Description | Owner | Due Date | Status | Dependencies |
|-------|------------------|-------------|-------|----------|--------|--------------|
| Govern & Design | Authorize project | Approval from sponsor + service owner | [owner] | [date] | To-Do | Questionnaire complete |
| ... | ... | ... | ... | ... | ... | ... |

Map tasks to flowchart phases. Include "readiness gates" and "approval checkpoints."

### Step 4: Provide Supporting Artifacts

Create these templates within the same Claude Doc or as linked sections:

#### Security & Compliance Checklist
- Required controls per phase
- Approval gate: Security review sign-off
- Compliance validation (e.g., HIPAA BAA, SOC2 attestation)
- Audit trail requirements

#### Risk Assessment Template
- Risk ID | Description | Phase | Impact (1-5) | Likelihood (1-5) | Mitigation | Risk Owner | Status
- Include common risks for the project type (e.g., "vendor lock-in" for cloud migration)

#### Stakeholder Communication Plan
- Stakeholder groups (sponsors, technical team, end-users, compliance/security)
- Communication frequency per phase
- Templates for: status updates, decision notifications, escalation triggers
- Distribution list and approval chain

#### Implementation Runbook
- Pre-implementation checklist (access, approvals, backups, monitoring setup)
- Step-by-step procedures per phase
- Post-implementation validation
- Rollback procedures and decision criteria
- Support handover checklist

### Step 5: Select & Generate Flowchart

Display the flowchart template for their project type. Use SVG/Mermaid format with:
- **Green boxes** = Start/success/completion states
- **Blue boxes** = Action/task states
- **Orange boxes** = Exception/emergency paths
- **Diamonds** = Decision gates (Yes/No)
- **Red boxes** = Failure/rollback states

Include gate labels (e.g., "Design & security approved?" → Yes continues, No loops back).

## Questionnaire & Template Format

### As a Claude Doc
- Sections with pending blocks for user input
- Editable fields (use Docs formatting for forms)
- Automatically saves changes
- Can be shared for collaborative editing
- Link to exportable version at top

### As an Exportable Template
- Markdown or Word format (.docx)
- Same structure as Claude Doc
- Can be filled offline or in email
- Ready to attach to change records / approval requests

**Provide both.** User can start in Claude Doc for collaboration, export to template for formal records.

## Example Triggers

**General Project Planning:**
- "Create a project plan for our infrastructure upgrade"
- "I need to build a governance framework for this cloud migration"
- "Set up a project intake process for our infrastructure team"
- "Create a flowchart and tracking for our software release"
- "Build a project governance doc with risk assessment and stakeholder comms"
- "Project questionnaire and milestone tracker"

**Networking Infrastructure & Vendor Selection:**
- "Create a project plan for our network infrastructure refresh"
- "Help us evaluate networking vendors for our data center"
- "Build a vendor comparison matrix for routers and switches"
- "Project plan for network infrastructure with vendor selection"
- "Network infrastructure vendor evaluation and selection"
- "Create a project framework for evaluating firewall vendors"
- "Help us select between Cisco, Juniper, and Arista for our network"
- "Network modernization project with vendor assessment"

## Key Principles

1. **ITIL 4 Alignment**: All flowcharts follow the four phases (Govern & Design → Authorize Change → Implement & Validate → Transition & Improve) with decision gates.

2. **Template-Based**: Select flowchart structure based on project type; don't force one size fits all.

3. **Approval-First**: Gates are explicit; flowchart shows where approvals are needed before proceeding.

4. **Risk-Aware**: Tie security/compliance checks and risk assessments directly to flowchart phases.

5. **Operational Handover**: Implementation runbook ensures knowledge transfer and support continuity.

6. **Governance Transparency**: All templates are editable; encourage user to customize per their organization's needs.

## Notes for Claude

- If the user says "just the flowchart" or "just the questionnaire", honor that — but suggest they'll benefit from the full package.
- When the user has an existing project (like the Citrix VDI example), offer to map their current progress onto the flowchart and milestone table so they can track where they are.
- Always explain *why* each gate exists (e.g., "Security review gate protects against compliance gaps later").
- Encourage the user to assign owners and due dates as a first pass; they can iterate as the project progresses.

### For Networking Infrastructure Projects:
- For any network infrastructure project (routers, switches, firewalls, load balancers, wireless, etc.), reference the **Networking Infrastructure Vendor/Manufacturer Selection Guide** (`references/networking-vendor-selection.md`)
- Ask users to identify which networking categories they need (routing, switching, load balancing, firewalls, wireless, management)
- Use the vendor evaluation matrix to help compare 3-5 vendors objectively
- Include vendor lock-in assessment as part of the risk assessment
- Emphasize that vendor selection is part of the "Govern & Design" phase and should be approved before moving to "Authorize Change"
- For network modernization or infrastructure refresh projects, offer to create a vendor comparison spreadsheet alongside the project plan

### For AIA/LLD Development:
- **AIA (Application Integration Architecture):** Needed when multiple applications must communicate across different platforms (on-prem, cloud, branch). Increases timeline/cost by 100%.
- **LLD (Low Level Design):** Needed for detailed component specifications. Increases timeline/cost by 80% vs. standard upgrade.
- **Change Complexity:** Calculate as `Number of Changes × Number of Supporting Platforms`. This multiplies timeline and cost:
  - 10 changes × 3 platforms = 30 complexity units
  - 20 changes × 5 platforms = 100 complexity units
  - Each unit adds ~0.5% to timeline and cost
- Ask about:
  - Are applications involved? (triggers AIA consideration)
  - How many environments/platforms affected?
  - How many individual network changes required?
  - Are changes interdependent or independent?
  - Can changes be done in parallel?
- Reference the **Advanced Project Types** guide (`docs/networking/project-types-advanced.md`) for cost/timeline factors:
  - Branch: 50% of full project
  - DMZ/VPN: 80% of full project
  - AIA/LLD: 85-100% of full project
