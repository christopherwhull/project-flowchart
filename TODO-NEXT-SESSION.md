# TODO: Missing Pages & Work for Next Session

**Last Updated:** 2026-12-30  
**Status:** 14 Critical/High/Medium guides, 7 missing `mkdocs.yml` `nav:` pages, and 49 broken internal links completed | 5 remaining guides + 28 orphaned docs cleanup

---

## 🟢 MEDIUM PRIORITY - Remaining

### 1. **Contingency Scenario Playbooks**
- **File:** `docs/guide/CONTINGENCY-SCENARIO-PLAYBOOKS.md`
- **Purpose:** Decision trees for common problems
- **Content:**
  - Vendor delay contingency (what to do, who decides)
  - QA failure contingency (escalation, timeline impact)
  - Security finding contingency (remediation path)
  - Resource unavailability contingency
  - Budget contingency triggers

---

## 🔵 LOWER PRIORITY - Reference & Supporting Pages

### 2. **FAQ - Frequently Asked Questions**
- **File:** `docs/reference/FAQ-COMPREHENSIVE.md`
- **Purpose:** Answer common questions
- **Content:**
  - "When do I use AIA vs LLD?"
  - "What's the difference between Design Gate 1 and Gate 2?"
  - "How long does each phase take?"
  - "What happens if design is rejected?"
  - "Can we skip a gate?"
  - "What if we miss procurement lead times?"

### 3. **ITIL 4 Service Lifecycle Overview**
- **File:** `docs/reference/ITIL4-SERVICE-LIFECYCLE.md`
- **Purpose:** Educational reference on ITIL 4 framework
- **Content:**
  - 4 Service Lifecycle stages (Strategy, Design, Transition, Operate)
  - How our framework maps to each
  - Service Management best practices
  - ITIL 4 terminology glossary
  - Further reading references

### 4. **Skill Sets Required: AIA Designers**
- **File:** `docs/guide/AIA-DESIGNER-SKILL-SET.md`
- **Purpose:** What skills needed for AIA design role
- **Content:** (Networking has this but needs general version)
  - Required skills & experience level
  - Training requirements
  - Certification recommendations
  - Tools & technologies needed
  - Example AIA design for learning

### 5. **Skill Sets Required: LLD Designers**
- **File:** `docs/guide/LLD-DESIGNER-SKILL-SET.md`
- **Purpose:** What skills needed for LLD design role
- **Content:**
  - Required skills & experience level
  - Detailed component knowledge
  - Lab setup & testing experience
  - Tools & automation knowledge
  - Example LLD design for learning

---

## 📋 Summary Table

| Priority | Category | Remaining | Completed (2026-12-30) |
|----------|----------|-----------|------------------------|
| 🔴 Critical | Core Governance (items 1–4) | 0 | 4 |
| 🟡 High | Procedures (items 5–10) | 0 | 6 |
| 🟢 Medium | Enhancement (items 11–14, 15) | 1 | 4 |
| 🔵 Low | Reference (item 16 / items 17–20) | 4 | 1 |
| **TOTAL** | | **5** | **15** |

---

## 🧹 Orphaned `.md` Files Fix List (28 files from `scripts/check_nav.py` on 2026-12-30)

### 1. Add to `mkdocs.yml` `nav:` (21 files)

- **Examples (2):**
  - `examples/capacity-report.md`
  - `examples/project-checklist.md`
- **User Guide (13):**
  - `guide/ITIL4-TERMINOLOGY-MAPPING.md`
  - `guide/change-management-success-factors.md`
  - `guide/critical-path-analysis.md`
  - `guide/design-approval-gate.md`
  - `guide/flowchart-documentation-map.md`
  - `guide/hardware-delivery-tracking.md`
  - `guide/hardware-installation-rackstack.md`
  - `guide/hardware-tracking-labor-hours.md`
  - `guide/interconnect-deployment-skill.md`
  - `guide/networking-bom-skill.md`
  - `guide/phase-mapping-guide.md`
  - `guide/project-performance-targets.md`
  - `guide/testing-milestones-framework.md`
- **Networking (5):**
  - `networking/Guest-Portal-ISP-Guide.md` *(verify against `guide/GUEST-PORTAL-ISP-FAILOVER-GUIDE.md`)*
  - `networking/WiFi-Assessment-Questionnaire.md`
  - `networking/Wireless-WAP-Deployment-Guide.md` *(verify against `guide/WIRELESS-WAP-DEPLOYMENT.md`)*
  - `networking/aia-skill-set.md`
  - `networking/lld-skill-set.md`
- **Project Templates (1):**
  - `templates/infrastructure-deployment.md`

### 2. Remove / Consolidate (7 files)

- **Superseded `-draft.md` files — remove (3):**
  - `guide/critical-path-analysis-draft.md` *(superseded by `guide/critical-path-analysis.md`)*
  - `guide/hardware-delivery-tracking-draft.md` *(superseded by `guide/hardware-delivery-tracking.md`)*
  - `guide/hardware-installation-rackstack-draft.md` *(superseded by `guide/hardware-installation-rackstack.md`)*
- **Standalone `-draft.md` files — finalize or remove (2):**
  - `guide/hardware-burnin-validation-draft.md` *(promote to `guide/hardware-burnin-validation.md` + add to `nav:`, or delete if obsolete)*
  - `guide/licensing-tracking-draft.md` *(promote to `guide/licensing-tracking.md` + add to `nav:`, or delete if obsolete)*
- **Duplicate skill-set files — consolidate into `networking/` and remove `guide/` copies (2):**
  - `guide/aia-skill-set.md` *(merge any unique content into `networking/aia-skill-set.md` and remove)*
  - `guide/lld-skill-set.md` *(merge any unique content into `networking/lld-skill-set.md` and remove)*

---

## ✅ Completed (2026-12-30)

- **Items 1–14 (Critical, High, and Medium guides):**
  - `docs/getting-started/QUICK-START.md`
  - `docs/guide/GOVERNANCE-CHECKLIST-MASTER.md`
  - `docs/guide/RISK-MANAGEMENT-GUIDE.md`
  - `docs/guide/STAKEHOLDER-ENGAGEMENT-PLAN.md`
  - `docs/guide/PROCUREMENT-DEPLOYMENT-GUIDE.md`
  - `docs/guide/LOAD-TESTING-PROCEDURES.md`
  - `docs/guide/DR-TESTING-PROCEDURES.md`
  - `docs/guide/CAB-MEETING-FRAMEWORK.md`
  - `docs/guide/POST-IMPLEMENTATION-REVIEW.md`
  - `docs/guide/OPERATIONAL-HANDOVER-CHECKLIST.md`
  - `docs/guide/CMDB-INTEGRATION.md`
  - `docs/guide/CHANGE-COMMUNICATION-TEMPLATES.md`
  - `docs/guide/WIRELESS-WAP-DEPLOYMENT.md`
  - `docs/guide/GUEST-PORTAL-ISP-FAILOVER-GUIDE.md`
- **Missing `mkdocs.yml` `nav:` pages (7 pages):**
  - `docs/guide/questionnaire.md`
  - `docs/networking/vendor-selection.md`
  - `docs/networking/device-categories.md`
  - `docs/networking/vendor-comparison.md`
  - `docs/networking/deployment-checklist.md`
  - `docs/examples/aws-migration.md`
  - `docs/examples/mobile-app.md`
- **Broken internal links:** 49 broken internal links fixed
