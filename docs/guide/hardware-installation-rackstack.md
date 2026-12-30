# Hardware Installation (Rack & Stack)

This guide covers physical installation, power, cabling, and baseline Layer 1/Layer 2 verification for network and compute hardware in data center or IDF/MDF racks.

## 1. Pre-Install Readiness

- **Design & Documentation:** Verify approved rack elevation diagram, port/cable matrix, and change ticket/MOP.
- **Rack & Space:** Confirm target rack, exact RU positions, front-to-back/back-to-front airflow direction, and floor/rack weight limits.
- **Power & Cooling:** Confirm PDU outlet availability, A/B feed redundancy, plug/receptacle types (e.g., C13/C14, C19/C20), and breaker capacity.
- **Materials:** Verify rails/ears, cage nuts/screws, grounding lugs, velcro/cable ties, labels, and ESD strap.

## 2. Physical Mounting & Grounding

1. Install rack rails or mounting brackets at the exact RUs specified in the rack elevation.
2. Mount heavy chassis bottom-up using a rack lift or two-person team; torque all mounting screws securely.
3. Attach chassis grounding strap/lug to the rack ground busbar (where required by site standards).
4. Install redundant PSUs and fan modules; verify latches are fully seated.

## 3. Structured Cabling & Labeling

- **Power:** Route A-feed and B-feed power cords to separate PDUs on opposite sides of the rack; leave service loops without blocking exhaust fans.
- **Data & Management:**
  - Route fiber and copper separately; respect minimum fiber bend radius and avoid tight zip-ties (use velcro).
  - Clean fiber end-faces before insertion; verify Tx/Rx polarity on LC/MPO trunks.
  - Connect OOB management/console cables to the terminal server or management switch.
- **Labeling:** Apply machine-printed wrap-around labels at **both ends** of every power and data cable matching the port/cable matrix.

## 4. Power-On & Baseline Verification

1. Power on A/B feeds and verify PSU, fan, and system status LEDs are green/normal.
2. Connect via console/OOB and confirm clean boot, expected OS/firmware version, and license status.
3. Verify transceiver recognition and optical power (DOM/DDM TX/RX dBm within acceptable range):
   - Cisco IOS-XE/NX-OS: `show interfaces transceiver details`
   - Juniper Junos: `show interfaces diagnostics optics`
4. Verify physical link up/up and expected L2 neighbors via CDP/LLDP:
   - `show cdp neighbors detail` / `show lldp neighbors detail`

## 5. Sign-Off Checklist

- [ ] Device mounted at exact approved RU with no physical obstruction or airflow blockage.
- [ ] Dual A/B power connected to independent PDUs and verified.
- [ ] All data, fiber, and OOB cables dressed, labeled at both ends, and tested.
- [ ] Optical DOM levels and CDP/LLDP neighbors match the LLD port matrix.
- [ ] Photos (front/rear) uploaded and change ticket/CMDB updated.
