# ITIL 4 Service Lifecycle Mapping

This reference explains how the 4-phase network project lifecycle maps to **ITIL 4** Service Value System (SVS) practices, ensuring governance, repeatability, and continual improvement.

---

## Lifecycle-to-ITIL 4 Mapping Overview

| Project Phase | Primary ITIL 4 Practices | Key Outcomes & Artifacts |
| :--- | :--- | :--- |
| **Phase 1: Discovery & Architecture (AIA)** | Architecture Management, Strategy Management, Risk Management | Business alignment, Architecture Impact Assessment (AIA), Gate 1 approval |
| **Phase 2: Low-Level Design & Procurement (LLD)** | Service Design, Supplier Management, Capacity & Performance Management | Low-Level Design (LLD), IPAM/VLAN/routing specs, BOM, Gate 2 approval |
| **Phase 3: Staging, Testing & Readiness** | Release Management, Deployment Management, Service Validation & Testing | Bench-staged hardware, UAT/burn-in results, MOP/Backout plan, Gate 3 approval |
| **Phase 4: Cutover & Operational Handover** | Change Enablement, Incident/Problem Management, Continual Improvement | CAB-approved cutover, as-built docs, CMDB/monitoring update, PIR, Gate 4 closure |

---

## Key ITIL 4 Practices in Detail

### 1. Service Design & Architecture Management (Phases 1–2)
- **Purpose:** Ensure new or changed network services meet business requirements, security policies, and availability SLAs without introducing single points of failure.
- **Application:**
  - Phase 1 (AIA) evaluates architectural fit, redundancy patterns, and security boundaries.
  - Phase 2 (LLD) translates the architecture into deterministic, peer-reviewed configurations, IP addressing, and vendor Bills of Materials (BOM).

### 2. Release & Deployment Management (Phase 3)
- **Purpose:** Build, stage, and test hardware/software components in a controlled environment before touching production.
- **Application:**
  - Golden configs are generated from the LLD and applied on the bench.
  - Firmware/OS versions are validated against vendor recommendations and security advisories.
  - Method of Procedure (MOP) and Backout Plans are dry-run and peer-reviewed prior to Gate 3.

### 3. Change Enablement (Gate 3 / CAB & Phase 4)
- **Purpose:** Maximize the number of successful service and product changes by ensuring risks are properly assessed, authorizing changes to proceed, and managing the change schedule.
- **Application:**
  - All production cutovers require a Change Request (CR) submitted to CAB with pre-checks, post-checks, and a tested rollback plan.
  - A **Point of No Return (PONR)** is enforced during execution to protect service availability.

### 4. Continual Improvement (Phase 4 & Post-Cutover)
- **Purpose:** Align the organization's practices and services with changing business needs through ongoing improvement.
- **Application:**
  - Every cutover concludes with a **Post-Implementation Review (PIR)**—capturing lessons learned, updating standard templates/MOPs, and feeding improvements back into Phase 1/2 standards.
