# Contingency Scenario Playbooks

This guide provides actionable playbooks for handling common delivery, hardware, circuit, and governance disruptions across the 4-phase network project lifecycle.

---

## 1. Vendor Hardware / Lead-Time Delay

**Trigger:** OEM or VAR notifies that critical hardware (switches, firewalls, optics, F5 appliances) will miss the scheduled Phase 3 staging window.

### Immediate Actions
1. **Assess Critical Path:** Determine if the delayed item blocks Phase 3 staging, Phase 4 cutover, or only non-critical spares.
2. **Check Alternate Stock:** Query internal spares, regional depots, or authorized secondary distributors for equivalent SKUs.
3. **Evaluate Temporary Workarounds:**
   - Can existing hardware be temporarily re-patched or capacity-shared?
   - Can a phased cutover proceed with available units while the backordered unit is deferred to a follow-up Change Request?
4. **Update Risk & Schedule:** Log the delay in the project risk register, update the Phase 3/4 target dates, and notify the Project Manager and Change Manager.

### Escalation Path
- **0–5 days slip:** Project Manager + Vendor Account Team.
- **> 5 days slip or impacts SLA:** Escalate to Infrastructure Director & Vendor Executive Sponsor; evaluate contract SLA credits.

---

## 2. Dead-on-Arrival (DOA) Hardware

**Trigger:** Hardware fails POST, power-on, burn-in, or optical/port diagnostics during Phase 3 bench staging or pre-cutover testing.

### Immediate Actions
1. **Isolate & Document:** Capture serial number, chassis/linecard model, console error output, and `show inventory` / `show environment` / `show logging` evidence.
2. **Open Vendor RMA (Priority 1 / 4-Hour or NBD):** Reference the project's support contract and request advance hardware replacement.
3. **Check Cold/Warm Spares:** Determine if a project spare or lab unit can be promoted to production to preserve the cutover window.
4. **Decision Gate:**
   - **Replacement arrives before T-24h:** Re-stage, re-run burn-in, and proceed with cutover.
   - **Replacement misses T-24h:** Trigger **Go/No-Go Hold**; reschedule cutover window via Change Enablement.

---

## 3. Fiber / Carrier Circuit Delay

**Trigger:** ISP/carrier misses FOC (Firm Order Commitment) date, dark fiber fails OTDR testing, or cross-connect is incomplete in the meet-me room.

### Immediate Actions
1. **Verify Demarcation & LOA/CFA:** Confirm Letter of Authorization (LOA) and Connecting Facility Assignment (CFA) match carrier records.
2. **Request Carrier Escalation:** Obtain a revised FOC date and escalation ticket number from the carrier's provisioning manager.
3. **Evaluate Interim Connectivity:**
   - Can existing circuits carry the initial cutover traffic?
   - Is a temporary cellular/SD-WAN/tunnel path viable for non-latency-sensitive management or low-bandwidth workloads?
4. **Adjust Cutover Scope:** Split the cutover into "Core/LAN Ready" and "WAN/Circuit Cutover" if the LAN/data center migration can proceed independently.

---

## 4. CAB Rejection or Deferral

**Trigger:** The Change Advisory Board (CAB) rejects or defers the Phase 4 cutover Change Request (CR).

### Common Causes & Remedies
- **Incomplete Backout Plan:** Add explicit, tested rollback commands, estimated rollback duration, and a hard **Point of No Return (PONR)** timestamp.
- **Missing Pre-Checks / Verification:** Attach baseline outputs (`show bgp summary`, `show vrrp`/`hsrp`, F5 pool status, SolarWinds baseline).
- **Resource / Conflict Freeze:** Reschedule outside freeze windows or coordinate with conflicting application/database changes.
- **Insufficient Testing Evidence:** Attach Phase 3 bench test / UAT sign-off and peer review confirmation.

### Next Steps
1. Address every CAB action item within 24 hours.
2. Re-submit the updated CR for emergency/out-of-band CAB review (if urgent) or the next scheduled CAB cycle.

---

## 5. Cutover Rollback Trigger

**Trigger:** During Phase 4 cutover, a critical validation check fails, impact exceeds the approved blast radius, or the **Point of No Return (PONR)** is reached without green health checks.

### Mandatory Rollback Criteria
- Core routing adjacency (BGP/OSPF) fails to converge within the expected window.
- Critical application VIPs / F5 pools remain down or fail health monitors after remediation.
- Packet loss > 1% or sustained latency spike on production paths.
- Unresolvable Layer 1/Layer 2 loop, STP/vPC split-brain, or optical link failure.

### Execution Steps
1. **Declare Rollback:** The Technical Lead announces rollback on the bridge; no further forward troubleshooting after PONR.
2. **Execute Backout Plan:** Run the pre-approved rollback steps in reverse order (e.g., restore previous BGP local-pref/MED, re-enable old trunk/VIP, revert firewall policy).
3. **Verify Restoration:** Confirm all baseline monitoring checks (ICMP, BGP/OSPF, F5 pool members, application smoke tests) return to pre-change green state.
4. **Close & Post-Implementation Review (PIR):** Log the incident/rollback in the Change Request, preserve console/syslog captures, and schedule a blameless PIR within 48 hours to remediate the root cause before re-attempting.
