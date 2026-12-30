# Citrix VDI Rollout

**Application deployment through Virtual Desktop Infrastructure with structured pilot testing and phased user migration.**

A complete example of planning, building, testing, and rolling out Citrix Virtual Desktop Infrastructure to replace traditional desktop environments.

## Project Overview

**Duration**: 16 weeks  
**Team Size**: 12 people (Infrastructure, Citrix, Applications, Help Desk)  
**Budget**: $680K (Citrix licenses, infrastructure, labor)

## Project Flowchart

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:10px;padding:18px;margin:16px 0;">
  <svg viewBox="0 0 1160 330" width="100%" style="max-width:1160px;display:block;margin:auto;font-family:Roboto,system-ui,sans-serif;">
    <defs>
      <marker id="arr-b-vdi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#4ea1ff"/></marker>
      <marker id="arr-g-vdi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38d9a9"/></marker>
      <marker id="arr-y-vdi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ffd43b"/></marker>
      <marker id="arr-r-vdi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#ff6b6b"/></marker>
    </defs>
    <!-- Legend -->
    <rect x="12" y="10" width="12" height="12" rx="2" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="30" y="20" fill="#94a3b8" font-size="10.5">Stage / Build</text>
    <polygon points="122,10 130,16 122,22 114,16" fill="#131a2e" stroke="#ffd43b" stroke-width="1.5"/>
    <text x="138" y="20" fill="#94a3b8" font-size="10.5">Decision Gate</text>
    <line x1="230" y1="16" x2="252" y2="16" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-vdi)"/>
    <text x="258" y="20" fill="#38d9a9" font-size="10.5">Approve</text>
    <line x1="322" y1="16" x2="344" y2="16" stroke="#ffd43b" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-y-vdi)"/>
    <text x="350" y="20" fill="#ffd43b" font-size="10.5">Rework</text>
    <line x1="408" y1="16" x2="430" y2="16" stroke="#ff6b6b" stroke-width="2" marker-end="url(#arr-r-vdi)"/>
    <text x="436" y="20" fill="#ff6b6b" font-size="10.5">Reject</text>
    <!-- 1. Requirement Building -->
    <rect x="10" y="96" width="104" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="62" y="118" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">Requirement</text>
    <text x="62" y="132" text-anchor="middle" fill="#4ea1ff" font-size="10.5" font-weight="700">Building</text>
    <text x="62" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">VDI &amp; Apps</text>
    <line x1="114" y1="126" x2="134" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-vdi)"/>
    <!-- Gate 0 -->
    <polygon points="172,90 208,126 172,162 136,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="172" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 0</text>
    <text x="172" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Intake</text>
    <line x1="208" y1="126" x2="236" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-vdi)"/>
    <text x="222" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 172 90 L 172 60 L 62 60 L 62 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-vdi)"/>
    <text x="117" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Clarify App List</text>
    <line x1="172" y1="162" x2="172" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-vdi)"/>
    <rect x="132" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="172" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Defer VDI</text>
    <!-- Design Gate 1: AIA -->
    <polygon points="274,90 310,126 274,162 238,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="274" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G1</text>
    <text x="274" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">AIA</text>
    <line x1="310" y1="126" x2="338" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-vdi)"/>
    <text x="324" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 274 90 L 274 60 L 194 60 L 194 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-vdi)"/>
    <text x="234" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Fix NetScaler/F5</text>
    <line x1="274" y1="162" x2="274" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-vdi)"/>
    <rect x="234" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="274" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Redesign Pod</text>
    <!-- Design Gate 2: LLD -->
    <polygon points="376,90 412,126 376,162 340,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="376" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Design G2</text>
    <text x="376" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">LLD</text>
    <line x1="412" y1="126" x2="440" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-vdi)"/>
    <text x="426" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 376 90 L 376 60 L 296 60 L 296 96" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-vdi)"/>
    <text x="336" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Fix MCS/GPO/FW</text>
    <line x1="376" y1="162" x2="376" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-vdi)"/>
    <rect x="336" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="376" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Halt Image</text>
    <!-- Build/Test & Project Owner Testing Signoff -->
    <rect x="442" y="96" width="124" height="60" rx="8" fill="#131a2e" stroke="#4ea1ff" stroke-width="1.5"/>
    <text x="504" y="116" text-anchor="middle" fill="#4ea1ff" font-size="10" font-weight="700">Golden Image &amp;</text>
    <text x="504" y="130" text-anchor="middle" fill="#e2e8f0" font-size="9">Pilot UAT &amp; PO</text>
    <text x="504" y="144" text-anchor="middle" fill="#94a3b8" font-size="8.5" font-size="8.5">Testing</text>
    <line x1="566" y1="126" x2="588" y2="126" stroke="#4ea1ff" stroke-width="2" marker-end="url(#arr-b-vdi)"/>
    <!-- Gate 2: CAB -->
    <polygon points="626,90 662,126 626,162 590,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="626" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Gate 2</text>
    <text x="626" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">CAB</text>
    <line x1="662" y1="126" x2="690" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-vdi)"/>
    <text x="676" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 626 90 L 626 60 L 504 60 L 504 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-vdi)"/>
    <text x="565" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Update Wave Plan</text>
    <line x1="626" y1="162" x2="626" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-vdi)"/>
    <rect x="586" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="626" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Cancel Window</text>
    <!-- Readiness Gate -->
    <polygon points="728,90 764,126 728,162 692,126" fill="#131a2e" stroke="#ffd43b" stroke-width="1.8"/>
    <text x="728" y="122" text-anchor="middle" fill="#ffd43b" font-size="9.5" font-weight="700">Readiness</text>
    <text x="728" y="134" text-anchor="middle" fill="#e2e8f0" font-size="8.5">Gate</text>
    <line x1="764" y1="126" x2="800" y2="126" stroke="#38d9a9" stroke-width="2" marker-end="url(#arr-g-vdi)"/>
    <text x="782" y="118" text-anchor="middle" fill="#38d9a9" font-size="8">Approve</text>
    <path d="M 728 90 L 728 60 L 530 60 L 530 94" fill="none" stroke="#ffd43b" stroke-width="1.4" stroke-dasharray="4,2" marker-end="url(#arr-y-vdi)"/>
    <text x="676" y="54" text-anchor="middle" fill="#ffd43b" font-size="8">Fix Profile/Latency</text>
    <line x1="728" y1="162" x2="728" y2="226" stroke="#ff6b6b" stroke-width="1.5" marker-end="url(#arr-r-vdi)"/>
    <rect x="688" y="228" width="80" height="30" rx="6" fill="#131a2e" stroke="#ff6b6b" stroke-width="1.2"/>
    <text x="728" y="247" text-anchor="middle" fill="#ff6b6b" font-size="9" font-weight="700">Revert Wave 1</text>
    <!-- Acceptance -->
    <rect x="802" y="96" width="114" height="60" rx="8" fill="#131a2e" stroke="#38d9a9" stroke-width="1.8"/>
    <text x="859" y="118" text-anchor="middle" fill="#38d9a9" font-size="10.5" font-weight="700">Acceptance</text>
    <text x="859" y="132" text-anchor="middle" fill="#e2e8f0" font-size="9">Wave 1 &amp; 2</text>
    <text x="859" y="146" text-anchor="middle" fill="#94a3b8" font-size="8.5">Help Desk Handover</text>
  </svg>
</div>

## 4-Week Implementation Timeline

> **Prerequisite:** **4 weeks when F5, Firewall, and Security signoffs are already in place.** If any of those 3 signoffs are missing at kickoff, the schedule slips week-for-week (typically +2 to +4 weeks) while VIP/SNAT, firewall rulebase, or InfoSec exceptions are reviewed and approved.

<div style="background:#0b1020;border:1px solid #1e293b;border-radius:12px;padding:16px;margin:16px 0;color:#e2e8f0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;">
  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:12px;">
    <div>
      <div style="font-size:16px;font-weight:700;color:#f8fafc;">Citrix VDI — 4-Week Implementation Timeline</div>
      <div style="font-size:12px;color:#94a3b8;">Fast-track execution assuming F5, Firewall, and Security signoffs are pre-approved</div>
    </div>
    <div style="display:flex;gap:12px;font-size:11px;color:#cbd5e1;">
      <span><span style="display:inline-block;width:10px;height:10px;border-radius:2px;background:#4ea1ff;margin-right:4px;"></span>Planning &amp; Design</span>
      <span><span style="display:inline-block;width:10px;height:10px;border-radius:2px;background:#38d9a9;margin-right:4px;"></span>Build &amp; Functional Testing &amp; Validation</span>
      <span><span style="display:inline-block;width:10px;height:10px;border-radius:2px;background:#ffd43b;margin-right:4px;"></span>Gates &amp; Cutover</span>
    </div>
  </div>
  <svg viewBox="0 0 920 310" width="100%" height="auto" role="img" aria-label="4-Week Citrix VDI Implementation Timeline">
    <rect x="0" y="0" width="920" height="310" rx="8" fill="#131a2e" />
    <!-- Column headers -->
    <text x="235" y="28" fill="#94a3b8" font-size="12" font-weight="700" text-anchor="middle">WEEK 1</text>
    <text x="405" y="28" fill="#94a3b8" font-size="12" font-weight="700" text-anchor="middle">WEEK 2</text>
    <text x="575" y="28" fill="#94a3b8" font-size="12" font-weight="700" text-anchor="middle">WEEK 3</text>
    <text x="745" y="28" fill="#94a3b8" font-size="12" font-weight="700" text-anchor="middle">WEEK 4</text>
    <!-- Vertical grid lines -->
    <line x1="150" y1="40" x2="150" y2="275" stroke="#24314f" stroke-width="1" />
    <line x1="320" y1="40" x2="320" y2="275" stroke="#24314f" stroke-width="1" />
    <line x1="490" y1="40" x2="490" y2="275" stroke="#24314f" stroke-width="1" />
    <line x1="660" y1="40" x2="660" y2="275" stroke="#24314f" stroke-width="1" />
    <line x1="830" y1="40" x2="830" y2="275" stroke="#24314f" stroke-width="1" />
    <!-- Track 1 -->
    <text x="16" y="72" fill="#e2e8f0" font-size="12" font-weight="600">Requirements</text>
    <text x="16" y="88" fill="#94a3b8" font-size="11">&amp; Gate 0</text>
    <rect x="158" y="54" width="154" height="34" rx="6" fill="#4ea1ff" fill-opacity="0.22" stroke="#4ea1ff" stroke-width="1.5" />
    <text x="235" y="75" fill="#e2e8f0" font-size="11" font-weight="600" text-anchor="middle">Scope, App List &amp; Gate 0</text>
    <!-- Track 2 -->
    <text x="16" y="132" fill="#e2e8f0" font-size="12" font-weight="600">Design</text>
    <text x="16" y="148" fill="#94a3b8" font-size="11">Gate 1 / Gate 2</text>
    <rect x="240" y="114" width="242" height="34" rx="6" fill="#4ea1ff" fill-opacity="0.22" stroke="#4ea1ff" stroke-width="1.5" />
    <text x="361" y="135" fill="#e2e8f0" font-size="11" font-weight="600" text-anchor="middle">HLD/LLD, Gate 1 &amp; Gate 2 Prep</text>
    <!-- Track 3 -->
    <text x="16" y="192" fill="#e2e8f0" font-size="12" font-weight="600">Citrix &amp; Net</text>
    <text x="16" y="208" fill="#94a3b8" font-size="11">F5 / FW / Testing</text>
    <rect x="328" y="174" width="236" height="34" rx="6" fill="#38d9a9" fill-opacity="0.22" stroke="#38d9a9" stroke-width="1.5" />
    <text x="446" y="188" fill="#e2e8f0" font-size="10.5" font-weight="600" text-anchor="middle">StoreFront / VDA + F5 &amp; FW</text>
    <text x="446" y="201" fill="#e2e8f0" font-size="10.5" font-weight="600" text-anchor="middle">Functional Testing &amp; Validation</text>
    <rect x="570" y="174" width="84" height="34" rx="6" fill="#38d9a9" fill-opacity="0.32" stroke="#38d9a9" stroke-width="1.5" />
    <text x="612" y="195" fill="#e2e8f0" font-size="11" font-weight="600" text-anchor="middle">Testing</text>
    <!-- Track 4 -->
    <text x="16" y="252" fill="#e2e8f0" font-size="12" font-weight="600">Signoff, CAB</text>
    <text x="16" y="268" fill="#94a3b8" font-size="11">&amp; Pilot Cutover</text>
    <rect x="600" y="234" width="118" height="34" rx="6" fill="#ffd43b" fill-opacity="0.22" stroke="#ffd43b" stroke-width="1.5" />
    <text x="659" y="248" fill="#f8fafc" font-size="10" font-weight="600" text-anchor="middle" font-size="9">PO Signoff</text>
    <text x="659" y="261" fill="#f8fafc" font-size="10" font-weight="600" text-anchor="middle" font-size="8.5">Testing</text>
    <rect x="724" y="234" width="98" height="34" rx="6" fill="#ffd43b" fill-opacity="0.32" stroke="#ffd43b" stroke-width="1.5" />
    <text x="773" y="248" fill="#f8fafc" font-size="10" font-weight="600" text-anchor="middle">Gate 2 CAB &amp;</text>
    <text x="773" y="261" fill="#f8fafc" font-size="10" font-weight="600" text-anchor="middle">Pilot Cutover</text>
    <!-- Footer note -->
    <text x="16" y="296" fill="#ffd43b" font-size="11">Note: Missing F5, Firewall, or Security signoffs at Week 1 kickoff will slip downstream build &amp; cutover dates.</text>
  </svg>
</div>

## Phase Breakdown

### Phase 1: Plan & Design (Weeks 1-5)
- Assess VDI Requirements: User population, applications, infrastructure needs
- Design VDI Architecture: Hypervisor setup, session hosts, network design
- Gate 1: Design and budget approved before proceeding

### Phase 2: Build & Test (Weeks 5-9)
- Build Pilot Lab Environment: Deploy infrastructure, install 40+ applications
- Pilot Testing (25-50 users): Application testing, performance monitoring, user feedback
- Gate 2: Critical issues resolved, performance acceptable before Wave 1

### Phase 3: Phased Rollout (Weeks 10-15)
- Wave 1 (200-300 users): Initial rollout, monitor performance, Help Desk support
- Wave 1 Functional Testing &amp; Validation: Infrastructure stable, Help Desk confident
- Wave 2 (500+ users): Broader rollout, scale infrastructure
- Wave 2 Completion: Full migration, infrastructure scaled, legacy desktops decommissioned

### Phase 4: Operations & Support (Weeks 16+)
- Decommission Legacy Support: Archive data, remove old workstations
- Operations Handover: Help Desk trained, monitoring setup
- Continuous Optimization: Performance tuning, capacity planning, cost optimization

## Critical Success Factors

1. Application compatibility testing before pilot (40+ apps)
2. Pilot user selection (mix of technical and non-technical)
3. Help Desk preparation and training (Weeks 1-9)
4. Performance monitoring throughout
5. Phased rollout approach (Wave 1 → Wave 2)

---

Resource Links: [Design Approval Gates](../guide/design-approval-gate.md) | [Data Center Modernization](data-center-modernization.md) | [Project Timeline](project-timeline.md)
