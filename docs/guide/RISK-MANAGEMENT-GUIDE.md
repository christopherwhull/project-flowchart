# Risk Management Guide

**Identifying, Scoring, Mitigating, and Escalating Project Risks**

Proactive risk management prevents late-stage surprises at CAB and Readiness Gates. This guide defines the standard risk register, scoring matrix, mitigation patterns, and Green/Yellow/Red escalation triggers.

---

## 1. Risk Register Template

Maintain a living Risk Register from Gate 0 through Operational Handover:

| Risk ID | Phase | Description | Probability (1–5) | Impact (1–5) | Score (P×I) | Status | Mitigation / Contingency Plan | Owner | Target Date |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **R-001** | Design | Vendor hardware lead time exceeds 6 weeks | 4 | 4 | 16 (Red) | Open | Pre-order critical-path gear at DG1; identify cloud/temp capacity | PM | 2026-02-15 |
| **R-002** | Build | Legacy app incompatible with TLS 1.3 | 2 | 4 | 8 (Yellow) | Mitigating | Test in staging; apply reverse-proxy/ADC termination if needed | NetEng | 2026-03-01 |

---

## 2. Risk Identification Techniques by Phase

| Phase | Primary Identification Techniques | Common Risk Categories |
| :--- | :--- | :--- |
| **1. Strategy & Initiation** | Stakeholder interviews, historical PIR review, assumption log | Budget shortfall, unclear scope, regulatory/compliance gaps |
| **2. Design & Architecture** | AIA/LLD peer reviews, architecture threat modeling, dependency mapping | Single points of failure, capacity bottlenecks, vendor lead times |
| **3. Build, Test & Change** | Test defect trends, dry-run cutovers, CAB pre-checks | Failed UAT, rollback complexity, maintenance window overrun |
| **4. Deploy & Handover** | Hypercare incident tracking, monitoring gap checks | Incomplete runbooks, Service Desk readiness, undocumented config |

---

## 3. Probability & Impact (P×I) Matrix

Score **Probability (1–5)** and **Impact (1–5)**, then multiply (`Score = P × I`):

| Probability \ Impact | 1 (Negligible) | 2 (Minor) | 3 (Moderate) | 4 (Major) | 5 (Catastrophic) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **5 (Almost Certain)** | <span style="color:#ffd43b;font-weight:600">Medium (5)</span> | <span style="color:#ffd43b;font-weight:600">Medium (10)</span> | <span style="color:#ff922b;font-weight:600">High (15)</span> | <span style="color:#ff6b6b;font-weight:700">Critical (20)</span> | <span style="color:#ff6b6b;font-weight:700">Critical (25)</span> |
| **4 (Likely)** | <span style="color:#38d9a9;font-weight:600">Low (4)</span> | <span style="color:#ffd43b;font-weight:600">Medium (8)</span> | <span style="color:#ff922b;font-weight:600">High (12)</span> | <span style="color:#ff922b;font-weight:600">High (16)</span> | <span style="color:#ff6b6b;font-weight:700">Critical (20)</span> |
| **3 (Possible)** | <span style="color:#38d9a9;font-weight:600">Low (3)</span> | <span style="color:#ffd43b;font-weight:600">Medium (6)</span> | <span style="color:#ffd43b;font-weight:600">Medium (9)</span> | <span style="color:#ff922b;font-weight:600">High (12)</span> | <span style="color:#ff922b;font-weight:600">High (15)</span> |
| **2 (Unlikely)** | <span style="color:#38d9a9;font-weight:600">Low (2)</span> | <span style="color:#38d9a9;font-weight:600">Low (4)</span> | <span style="color:#ffd43b;font-weight:600">Medium (6)</span> | <span style="color:#ffd43b;font-weight:600">Medium (8)</span> | <span style="color:#ffd43b;font-weight:600">Medium (10)</span> |
| **1 (Rare)** | <span style="color:#38d9a9;font-weight:600">Low (1)</span> | <span style="color:#38d9a9;font-weight:600">Low (2)</span> | <span style="color:#38d9a9;font-weight:600">Low (3)</span> | <span style="color:#38d9a9;font-weight:600">Low (4)</span> | <span style="color:#ffd43b;font-weight:600">Medium (5)</span> |

- <span style="color:#38d9a9;font-weight:600">Low (1–4)</span>: Monitor in routine project reviews.
- <span style="color:#ffd43b;font-weight:600">Medium (5–10)</span>: Assign owner, active mitigation plan, review weekly.
- <span style="color:#ff922b;font-weight:600">High (12–16)</span>: Immediate escalation, executive visibility, contingency plan required.
- <span style="color:#ff6b6b;font-weight:700">Critical (20–25)</span>: Emergency triage, Executive Sponsor & CAB Chair escalation, workstream hold until mitigated.

---

## 4. Mitigation Strategy Examples

- **Avoid:** Change architecture or scope to eliminate the risk (e.g., use managed PaaS instead of self-hosted DB to avoid patching/HA complexity).
- **Mitigate (Reduce):** Lower probability or impact (e.g., run a 2-week pilot before full VDI rollout; automate rollback scripts).
- **Transfer:** Shift financial or operational risk to a third party (e.g., vendor SLA with penalty clauses, managed DDoS protection).
- **Accept:** Document and monitor when mitigation cost exceeds impact (requires formal sign-off at the next Gate).

---

## 5. Escalation Triggers (Green / Yellow / Red)

| Level | Trigger Criteria | Required Action | Escalation SLA |
| :--- | :--- | :--- | :--- |
| **Green** | Risk score 1–4; schedule variance < 5%; budget variance < 5% | Track in Risk Register; no escalation needed | Routine weekly |
| **Yellow** | Risk score 5–10; schedule variance 5–15%; single gate dependency at risk | Notify Project Sponsor & Technical Lead; activate mitigation plan | Within 48 hours |
| **Red** | Risk score 12–25; schedule variance > 15%; critical path blocked; security/compliance exposure; failed Readiness Gate | Immediate escalation to Executive Sponsor, PMO, and CAB Chair; convene emergency triage | Within 4 hours |

---

## 6. Risk Review Cadence

- **Weekly:** Project Manager reviews all Yellow and Red risks with core technical leads.
- **Bi-Weekly / Gate Reviews:** Full Risk Register reviewed as a mandatory agenda item at Gate 0, DG1, DG2, Gate 2 (CAB), and Readiness Gate.
- **Ad-Hoc (Immediate):** Any newly discovered Red risk or realized issue triggers an immediate out-of-band review.
