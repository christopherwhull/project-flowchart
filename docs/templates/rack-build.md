# Rack Build Project Template

A practical, ITIL 4-aligned project template for physical **Rack & Stack**, power, structured cabling, labeling, optical/CDP verification, and operational sign-off.

---

## 1. Scope & Pre-Requisites

| Item | Requirement | Owner |
| :--- | :--- | :--- |
| **Rack Elevation** | Approved front/rear U-position diagram (`.vsdx` / PDF) | Network Architect |
| **Power & Cooling** | Dual A+B PDUs verified; breaker capacity & receptacle types (C13/C19) confirmed | Facilities / DC Ops |
| **Hardware & Optics** | Chassis, rails, PSUs, fans, SFP/QSFP transceivers, and patch cables staged | DC Ops |
| **Out-of-Band (OOB)** | Management switch ports, console server ports, and OOB IP allocations ready | NetOps |
| **Change Window** | Approved Change Request (CR) for physical install and uplink turn-up | Change Manager |

---

## 2. Phase 1: Rack & Stack

- [ ] **Inspect rack & rails:** Verify 4-post/2-post rack squareness, cage nuts, and rail kits.
- [ ] **Mount hardware:** Install heavy chassis/UPS at bottom U-positions; mount switches/firewalls per elevation.
- [ ] **Install PSUs & fans:** Seat redundant power supplies and fan trays; verify airflow direction (front-to-back / port-side intake).
- [ ] **Ground chassis:** Attach two-hole ground lug to rack ground busbar where required.

---

## 3. Phase 2: Power & Environmental

- [ ] **Dual-feed power:** Connect PSU-A to PDU-A and PSU-B to PDU-B (never both PSUs to the same PDU).
- [ ] **Cable management:** Route power cords neatly on opposite side from data cabling; leave service loops.
- [ ] **Power-on test:** Verify PSU LEDs, fan status, and initial boot on console.
- [ ] **PDU load check:** Confirm balanced amp draw across A/B feeds and phases.

---

## 4. Phase 3: Structured Cabling & Labeling

- [ ] **Patch uplinks & downlinks:** Run fiber (OS2 single-mode / OM4 multimode) and copper (Cat6A) per port map.
- [ ] **Clean fiber ferrules:** Inspect and clean LC/MPO connectors with a one-click cleaner before insertion.
- [ ] **Bend radius & velco:** Use Velcro (never zip ties) on fiber; respect minimum bend radius.
- [ ] **TIA-606-C / Site Labeling:** Label both ends of every cable (`<SrcDevice>:<Port> <-> <DstDevice>:<Port>`).
- [ ] **Device asset tags:** Apply hostname, asset tag, and management IP labels to front/rear of chassis.

---

## 5. Phase 4: Optics, CDP/LLDP & Layer 1/2 Verification

Run the following checks on each newly racked switch/router:

```text
! Cisco IOS-XE / NX-OS
show inventory
show environment all
show interfaces status
show interfaces transceiver details
show cdp neighbors detail
show lldp neighbors detail
```

- [ ] **Optical DOM/DDM:** Verify TX/RX power is within transceiver thresholds (no `LoW` / `HiW` alarms).
- [ ] **CRC / Input errors:** Confirm `0` CRC, `0` input errors, and `0` giant/runt frames after 15 minutes of link-up.
- [ ] **Neighbor verification:** Confirm every uplink/downlink matches the port map via `cdp`/`lldp`.
- [ ] **OOB & Console:** Verify SSH/HTTPS reachability over OOB management and serial console access.

---

## 6. Phase 5: Handover & Sign-Off

- [ ] **As-Built Documentation:** Update DCIM/IPAM, Visio rack elevation, and cable matrix with actual serial numbers and MACs.
- [ ] **Monitoring & Backups:** Add device to SolarWinds/SNMP, Syslog, NTP, TACACS+/RADIUS, and config backup (Oxidized/RANCID).
- [ ] **Operational Sign-Off:** Obtain sign-off from DC Ops, NetOps, and Project Manager.
