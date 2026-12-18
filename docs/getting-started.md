# Getting Started

## Installation

### Option 1: Claude.ai (Recommended)
1. Go to [claude.ai/code](https://claude.ai/code)
2. Find the `.skill` file from [GitHub releases](https://github.com/christopherwhull/project-flowchart/releases)
3. Import to your Claude account
4. Start using in Claude.ai conversations

### Option 2: Claude Code CLI
```bash
# Clone the repository
gh repo clone christopherwhull/project-flowchart
cd project-flowchart

# The skill is ready to use
```

## First Steps

### 1. Identify Your Project Type

The skill supports four main types:

- **Infrastructure Deployment** — Server/network upgrades, appliance rollouts
- **Software Development & Release** — App launches, deployments
- **Cloud Migration** — On-prem to cloud transitions
- **Organizational Change** — Process redesign, tool rollout

### 2. Trigger the Skill

Use any of these phrases in Claude:

**For Project Planning:**
- "Create a project plan for [project name]"
- "Build a project governance framework"
- "Set up project intake questionnaire"
- "Project plan with flowchart and milestones"

**For Networking Vendor Selection:**
- "Help us evaluate networking vendors"
- "Network infrastructure vendor selection"
- "Compare routers/switches from Cisco, Juniper, Arista"
- "IT infrastructure vendor evaluation"

### 3. Answer the Questionnaire

The skill will ask about:

**Business Need:**
- Problem statement and drivers
- Scope and objectives
- Success criteria
- Stakeholders and timeline

**Technical Specification:**
- Architecture and design approach
- Technologies required
- Integration points
- Performance/security requirements

**Vendor/Infrastructure** (if applicable):
- Device categories needed
- Vendor evaluation criteria
- Preferred vendors
- Support requirements

**Approval & Compliance:**
- Regulatory requirements
- Required approvals
- Security review needs
- Change management process

### 4. Review Outputs

The skill generates:
- ✅ Interactive Claude Doc (editable, shareable)
- ✅ Exportable project plan template
- ✅ ITIL 4-aligned flowchart
- ✅ Milestone tracking table
- ✅ Security & compliance checklist
- ✅ Risk assessment
- ✅ Stakeholder communication plan
- ✅ Implementation runbook

## Example: Creating a Network Infrastructure Project Plan

### Step 1: Trigger the Skill
```
"Create a project plan for our network infrastructure refresh. 
We need to evaluate vendors for routers, switches, and firewalls. 
Budget is $500K, timeline is 16 weeks, and we need security approval."
```

### Step 2: Answer Questions
- **Business Need:** Replace aging network equipment, improve performance
- **Scope:** Data center and three branches
- **Vendors to Evaluate:** Cisco, Juniper, Fortinet, Arista
- **Compliance:** PCI-DSS for payment systems

### Step 3: Get Your Outputs
- Questionnaire with vendor evaluation criteria
- Flowchart showing vendor selection gates
- Milestones including "Select vendors" and "Order equipment"
- Risk assessment highlighting vendor lock-in
- Security checklist for equipment procurement

### Step 4: Share & Iterate
- Share Claude Doc with team
- Collect feedback
- Update milestones as needed
- Use for change management approval

## Tips for Success

### 1. Be Specific
❌ **Vague:** "Create a project plan"
✅ **Specific:** "Create a project plan for our F5 load balancer upgrade to production. 12-week timeline, $200K budget, includes security hardening."

### 2. Provide Context
Include information about:
- Your organization size and type
- Existing tools/vendors
- Compliance requirements (PCI-DSS, HIPAA, SOC2)
- Budget constraints
- Stakeholders involved

### 3. Use the Full Package
Don't skip parts:
- **Flowchart** shows approval gates (critical for change management)
- **Risk assessment** identifies hidden issues early
- **Comms plan** keeps stakeholders aligned
- **Runbook** ensures smooth execution

### 4. Customize Templates
All templates are editable:
- Adjust milestone dates per your timeline
- Add organization-specific gates
- Update vendors for your vendors
- Modify success criteria

### 5. Iterate
The Claude Doc is live:
- Update as you learn more
- Share with team for feedback
- Use for approval discussions
- Track changes over time

## Project Flowchart Workflow

```
User Input
    ↓
Project Questionnaire (Claude Doc)
    ↓
ITIL 4 Flowchart Selection
    ↓
Outputs Generated:
├─ Flowchart (Mermaid/SVG)
├─ Milestone Table
├─ Security Checklist
├─ Risk Assessment
├─ Comms Plan
└─ Implementation Runbook
    ↓
Share & Collaborate
    ↓
Execute Project
```

## For Networking Projects

If your project involves IT infrastructure/networking:

1. **Vendor Categories:** Identify what you need (routers, switches, firewalls, load balancers, wireless, management)

2. **Evaluation Criteria:** The skill provides scoring matrices for:
   - Performance (throughput, latency)
   - Features (required protocols, security)
   - Cost (3-year TCO)
   - Support (SLA, training)

3. **Vendor Comparison:** Evaluate major vendors:
   - Cisco (enterprise leader)
   - Juniper (high performance)
   - Palo Alto Networks (security-focused)
   - Fortinet (mid-market value)
   - Arista (cloud-native)
   - And others

4. **Lock-In Assessment:** Understand risks:
   - Proprietary vs. standard protocols
   - Configuration portability
   - Migration costs
   - Escape clauses

## Common Questions

**Q: Can I customize the flowchart?**
A: Yes! All templates are editable. Adjust phases, gates, and labels for your organization.

**Q: What if my project doesn't fit the four types?**
A: Use "Custom/Other" and the skill will adapt the ITIL 4 framework to your needs.

**Q: Can I share the Claude Doc with non-Claude users?**
A: Yes, export to Markdown or Word format. Use the exportable template provided.

**Q: How long does it take to create a project plan?**
A: Typically 15-30 minutes for the initial questionnaire and outputs. Customization depends on your needs.

**Q: Can I use this for existing projects?**
A: Absolutely! The skill can help map your current progress onto the flowchart and milestones.

## Next Steps

- **[Project Planning Guide](guide/project-planning.md)** — Detailed workflow
- **[Networking Guide](networking/overview.md)** — IT infrastructure vendor selection
- **[Examples](examples/citrix-vdi.md)** — Real-world project templates
- **[Reference](reference/itil-framework.md)** — Framework details

---

**Ready to create your first project plan?** Open Claude and use a trigger phrase above!
