# Project Flowchart Skill

**ITIL 4-aligned project governance flowcharts with integrated IT infrastructure and networking vendor selection.**

A Claude skill for creating end-to-end project plans with governance flowcharts, milestone tracking, risk assessment, and vendor evaluation.

---

## Project Governance Flowcharts

### Data Center Modernization Example
![ITIL 4 Project Governance Flowchart](examples/flowchart.jpg)

The flowchart guides projects through four ITIL 4 phases with built-in governance gates, decision points, and escalation paths. Each phase includes approval checkpoints, risk assessments, and stakeholder engagement.

### Rack and Stack Implementation Example
![Rack and Stack Flowchart](examples/rack-and-stack-flowchart.jpg)

Physical infrastructure deployment workflow from site assessment through burn-in testing and operational handover.

### Project Timeline: Documentation &amp; Governance
![Project Timeline](examples/project-timeline-flowchart.jpg)

Complete project lifecycle from contract acceptance through operational handover. Shows when documentation starts (at contract acceptance), not at project end—with clear deliverables for each phase.

**[View All Examples →](examples/data-center-modernization.md)**

---

## 🎯 What It Does

The Project Flowchart skill helps teams establish clear project governance by generating:

- **Interactive Project Questionnaire** — Captures business needs, technical specs, and vendor requirements
- **ITIL 4-Aligned Flowcharts** — Structured governance with phases: Govern & Design → Authorize Change → Implement & Validate → Transition & Improve
- **Milestone Tracking** — Phase-to-task mapping with status, owners, due dates, and dependencies
- **Risk Assessment** — Impact/likelihood scoring with mitigation strategies
- **Security & Compliance** — Automated checklists tied to flowchart gates
- **Stakeholder Communication Plan** — Templates for status updates, decisions, and escalations
- **Implementation Runbook** — Step-by-step procedures with pre/post checks and rollback procedures
- **Networking Vendor Selection** — Comprehensive vendor evaluation for IT infrastructure projects

## 🏗️ Project Types

Supports four main project types with customized workflows:

- **Infrastructure Deployment** — Server upgrades, network changes, storage rollouts, appliance implementations
- **Software Development & Release** — Application launches, deployments, platform migrations
- **Cloud Migration** — On-prem to cloud, infrastructure refactoring, multi-cloud strategies
- **Organizational Change** — Process redesign, tool rollout, training programs, compliance initiatives

## 🌐 IT Infrastructure & Networking

For IT infrastructure projects (especially networking), includes:

- **6 Device Categories** — Routing, Switching, Load Balancing, Firewalls, Wireless, Management
- **Vendor Evaluation Framework** — Scoring matrices, cost analysis, feature comparison
- **Lock-In Assessment** — Risk evaluation and mitigation strategies
- **Deployment Checklist** — Pre-selection, selection, implementation, post-implementation
- **Major Vendors** — Cisco, Juniper, Palo Alto Networks, Fortinet, Arista, A10, Extreme Networks, and more

## ⚡ Quick Start

### For Project Planning:
```
"Create a project plan for our network infrastructure refresh"
```

The skill will:
1. Ask about your project type and scope
2. Generate an interactive questionnaire (Claude Doc)
3. Create an ITIL 4-aligned flowchart
4. Build a milestone tracking table
5. Provide security, risk, comms, and runbook templates

### For Networking Vendor Selection:
```
"Help us evaluate networking vendors for our data center"
```

The skill will:
1. Identify your networking device categories (routers, switches, firewalls, etc.)
2. Present vendor evaluation criteria and scoring matrix
3. Compare vendors (Cisco, Juniper, Arista, Fortinet, etc.)
4. Assess vendor lock-in risks
5. Provide deployment checklist and integration guidance

## 📚 Documentation

- **[Getting Started](getting-started.md)** — Installation and first use
- **[User Guide](guide/project-planning.md)** — How to use the skill effectively
- **[Networking Guide](networking/overview.md)** — IT infrastructure vendor selection
- **[Examples](examples/citrix-vdi.md)** — Real-world project templates
- **[ITIL 4 Framework](reference/itil-framework.md)** — Framework details with official references
- **[Reference](reference/glossary.md)** — Glossary and FAQ

## 🔧 Installation

### Claude.ai
1. Download the `.skill` file from GitHub
2. Go to [claude.ai/code](https://claude.ai/code)
3. Import the skill to your account

### Claude Code CLI
```bash
gh repo clone christopherwhull/project-flowchart
cd project-flowchart
# Follow Getting Started guide
```

## 🌟 Key Features

✅ **ITIL 4 Alignment** — Industry-standard governance framework with proven gates
✅ **Template-Based** — Customize flowchart structure per project type
✅ **Approval-First** — Explicit gates showing where approvals are needed
✅ **Risk-Aware** — Security/compliance checks tied directly to flowchart phases
✅ **Operational Handover** — Implementation runbook ensures knowledge transfer
✅ **Vendor Evaluation** — Comprehensive IT infrastructure vendor selection framework
✅ **Fully Editable** — All templates customizable per organizational needs

## 💡 Use Cases

- **Infrastructure Projects** — Citrix VDI rollouts, F5 load balancer implementations, network refreshes
- **Software Releases** — Mobile app launches, platform deployments, library upgrades
- **Cloud Migrations** — AWS/Azure migrations, on-prem to cloud transitions
- **Organizational Change** — Process redesign, tool rollout, compliance initiatives
- **Vendor Selection** — Evaluate networking vendors, compare IT infrastructure solutions

## 📖 Repository

- **GitHub:** [christopherwhull/project-flowchart](https://github.com/christopherwhull/project-flowchart)
- **License:** MIT
- **Author:** Christopher Hull
- **Last Updated:** 2026-12-18

## 🤝 Contributing

Found an issue or have a suggestion? Open an issue or pull request on GitHub.

## 📞 Support

For questions or feedback:
- Check the [FAQ](reference/faq.md)
- Review the [Examples](examples/citrix-vdi.md)
- Visit the [GitHub repository](https://github.com/christopherwhull/project-flowchart)

---

**Ready to get started?** → [Getting Started Guide](getting-started.md)
