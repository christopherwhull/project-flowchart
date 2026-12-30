# Network Deployment Checklist

A standardized, phase-gated checklist for deploying enterprise network hardware from pre-staging through Day-2 operations handover.

---

## Phase 1: Pre-Staging & Bench Testing
- [ ] **Inventory & Serial Verification:** Record all chassis, PSU, fan tray, and transceiver serial numbers against the Bill of Materials (BOM).
- [ ] **OS / Firmware Standardization:** Upgrade/downgrade devices to the approved golden-image OS version before rack installation.
- [ ] **Burn-In & Hardware Health:** Power on devices for 24–48 hours; verify PSU redundancy, fan speeds, and zero hardware/memory errors.
- [ ] **Base Configuration Load:** Apply hostname, OOB management IP, NTP, DNS, Syslog, SNMPv3/telemetry, AAA/TACACS+, and SSH-only hardening.
- [ ] **Licensing & Support Activation:** Apply smart/feature licenses and verify active support/RMA entitlement with the vendor.

---

## Phase 2: Physical Installation (Rack & Stack)
- [ ] **Rack Elevation & Airflow:** Verify rack unit (RU) placement matches the design diagram and airflow direction (front-to-back vs. back-to-front) matches hot/cold aisles.
- [ ] **Dual-Power Redundancy:** Connect PSU-A and PSU-B to separate PDUs fed by independent UPS/circuit breakers.
- [ ] **Structured Cabling & Labeling:** Dress fiber and copper patch cables with strain relief; label both ends with source/destination device and port.
- [ ] **OOB Console & Management:** Connect serial console to the OOB console server and management port to the dedicated management switch.

---

## Phase 3: Optics, Layer 1 & Neighbor Verification
- [ ] **Optical Power Levels (DOM/DDM):** Verify TX/RX dBm levels on all SFP/QSFP links are well within transceiver thresholds (no marginal/low-RX warnings).
- [ ] **CRC / Input-Output Errors:** Confirm zero CRC, FCS, or symbol errors on all active interfaces.
- [ ] **CDP / LLDP Neighbor Check:** Run `show cdp neighbors` / `show lldp neighbors` to confirm every uplink and cross-connect lands on the exact expected peer port.
- [ ] **Speed, Duplex & MTU:** Confirm expected link speeds (1G/10G/25G/100G), full duplex, and end-to-end MTU (e.g., 1500 vs. 9000/9216 jumbo) via `ping` with DF-bit set.

---

## Phase 4: Control Plane, Routing & Failover Testing
- [ ] **L2 / Spanning Tree / MLAG:** Verify vPC / StackWise / MC-LAG peer-link and keepalive status; confirm STP root bridge placement.
- [ ] **Routing Adjacencies:** Confirm OSPF/BGP neighbors are `FULL` / `Established` and expected prefixes are advertised/received.
- [ ] **HA & Failover Validation:**
  - [ ] Pull/shut primary uplink and verify sub-second convergence to secondary path.
  - [ ] Trigger active-to-standby firewall/ADC failover and verify stateful session persistence.
  - [ ] Disconnect PSU-A and verify uninterrupted operation on PSU-B.
- [ ] **Security & Hardening:** Confirm `no ip redirects`, `no ip proxy-arp`, ACLs on VTY/management planes, and SNMP/NTP authentication.

---

## Phase 5: Cutover & Day-2 Handover
- [ ] **Monitoring & Alerting:** Confirm devices are onboarded to SolarWinds/NMS, Syslog, NetFlow/IPFIX, and alerting rules are active.
- [ ] **Configuration Backup:** Verify automated daily config backups (RANCID/Oxidized/NCM) succeed.
- [ ] **As-Built Documentation:** Update Visio topology/rack diagrams, IPAM/PTR records, and CMDB with final IPs, ports, and serials.
- [ ] **Change Window Sign-Off:** Complete post-change verification checks and hand off to Day-2 Operations.
