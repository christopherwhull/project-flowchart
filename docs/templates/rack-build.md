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

## 2. Phase 1: Structured Wiring & Power (Before Any Device Is Placed)

- [ ] **Inspect rack & rails:** Verify 4-post/2-post rack squareness, cage nuts, and ground busbar.
- [ ] **Install PDUs & verify power:** Mount dual A+B PDUs, verify breaker capacity, receptacle types (C13/C19), and load balance *before* any device is placed.
- [ ] **Install structured cabling:** Run and terminate structured fiber (OS2 single-mode / OM4 multimode) and copper (Cat6A) to patch panels.
- [ ] **Clean & dress cabling:** Inspect/clean LC/MPO ferrules, use Velcro (never zip ties) on fiber, and respect minimum bend radius.

---

## 3. Phase 2: Measure Actual Structured Wire & Fiber Rack Consumption

- [ ] **Audit actual consumption:** Measure and record actual patch panel port, fiber strand, PDU receptacle, and RU consumption *before* final rack-and-stack orders go to the network team.
- [ ] **Reconcile against LLD:** Confirm no port/fiber/RU shortfalls exist; update port map if any structured runs shifted.
- [ ] **Release final orders:** Issue final rack-and-stack orders to the network team and rack installer.

---

## 4. Phase 3: Rack Installer -> Device Placement -> Power On

- [ ] **Mount hardware:** Rack installer places heavy chassis/UPS at bottom U-positions and mounts switches/firewalls per elevation.
- [ ] **Install PSUs & fans:** Seat redundant power supplies and fan trays; verify airflow direction (front-to-back / port-side intake).
- [ ] **Ground & dual-feed power:** Attach ground lug; connect PSU-A to PDU-A and PSU-B to PDU-B (never both PSUs to the same PDU).
- [ ] **Power-on & patch:** Verify PSU LEDs, fan status, and initial boot on console; patch device ports to pre-terminated structured cabling with TIA-606-C labels (`<SrcDevice>:<Port> <-> <DstDevice>:<Port>`).
- [ ] **Device asset tags:** Apply hostname, asset tag, and management IP labels to front/rear of chassis.

---

## 5. Phase 4: L1/L2 Validation (Optics, CDP/LLDP)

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

## 6. Phase 5: Monitoring, Inventory & NPM Onboarding (Before Sign-Off)

- [ ] **SolarWinds NPM:** Onboard device into SolarWinds NPM with SNMPv3 polling (CPU, memory, PSU/fan hardware health, and uplink/downlink interface statistics).
- [ ] **CMDB / DCIM:** Record chassis serial numbers, asset tags, management IPs, and exact rack U-positions in CMDB.
- [ ] **NetFlow & Syslog:** Enable NetFlow/IPFIX export and Syslog forwarding to central collectors; verify log receipt.
- [ ] **Alerts & Thresholds:** Configure alerting for interface down, BGP/OSPF neighbor state changes, PSU/fan failures, and optical DOM/DDM warnings; validate test alerts.

---

## 7. Phase 6: Handover & Sign-Off

- [ ] **As-Built Documentation:** Update DCIM/IPAM, Visio rack elevation, and cable matrix with actual serial numbers and MACs.
- [ ] **Monitoring & Backups:** Add device to SolarWinds/SNMP, Syslog, NTP, TACACS+/RADIUS, and config backup (Oxidized/RANCID).
- [ ] **Operational Sign-Off:** Obtain sign-off from DC Ops, NetOps, and Project Manager.
