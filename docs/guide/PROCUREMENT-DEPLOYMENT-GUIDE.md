# Procurement & Deployment Guide (ITIL / Network Projects)

Practical enterprise guide for hardware/software procurement, lead-time management, receiving, staging, RMA/DOA handling, and deployment readiness.

---

## 1. Procurement Lifecycle & Lead-Time Buffers

| Phase | Typical Duration | Buffer Rule | Key Gate |
| :--- | :--- | :--- | :--- |
| **BOM & Quote Validation** | 3–5 business days | Verify EoS/EoL dates and licensing SKUs | Engineering sign-off on BOM |
| **PR / PO Approval** | 5–10 business days | Add +5 days at fiscal quarter-end | Finance & Procurement approval |
| **Vendor Manufacturing & Shipping** | 2–12 weeks (varies by SKU) | Add **+20% or +2 weeks** (whichever is greater) | Vendor ship-date confirmation |
| **Receiving & Asset Tagging** | 2–3 business days | Do not schedule install before physical receipt | CMDB / Asset tag recorded |
| **Staging, Burn-In & Pre-Config** | 3–5 business days | Include 24–48 hr burn-in for optics/chassis | Pre-flight checklist passed |

### Lead-Time Risk Controls
- **Long-lead items first:** Optics (QSFP28/SFP28), custom power cords, rack PDUs, and firewall/ADC appliances often have different lead times than switches. Split POs if needed so long-lead items do not block staging.
- **Licensing & Smart Accounts:** Confirm Smart Licensing / Flex / subscription entitlements are deposited to the correct Virtual Account **before** staging begins.
- **Spares:** Order cold spares (min 10% for optics, 1–2 power supplies/fans per site tier) on the initial PO.

---

## 2. Vendor POs & Receiving Checklist

1. **PO Verification:** Confirm ship-to address (staging lab vs. data center), receiving dock hours, and lift-gate / inside-delivery requirements.
2. **Physical Inspection:** Inspect cartons for crush/water damage before signing the carrier BOL. Photograph any external damage immediately.
3. **Serial Number Capture:** Scan/record chassis, PSU, and transceiver serial numbers against the PO packing slip and import into CMDB/IPAM.
4. **Power-On Self-Test (POST):** Power on all devices in staging, verify fan/PSU status, and check `show inventory` / `show version` against the ordered BOM.

---

## 3. RMA & DOA Handling

- **DOA Window:** Report Dead-on-Arrival hardware within **48 hours of receipt** (or per vendor SLA) to secure advance replacement rather than standard depot repair.
- **Evidence Package:** Capture console output, `show tech-support` (if bootable), serial number, and photos of LEDs/damage before opening the RMA case.
- **Quarantine:** Physically label failed/DOA units with a red tag (`DOA - DO NOT DEPLOY - RMA #<id>`) and remove them from the staging rack.
- **Schedule Impact:** If a DOA unit impacts the critical path, immediately notify the Project Manager and evaluate:
  1. Borrowing from cold spares,
  2. Re-allocating from a lower-priority phase, or
  3. Sliding the cutover window.

---

## 4. Staging & Pre-Deployment Readiness

- **Firmware / OS Standardization:** Upgrade/downgrade to the approved gold-standard image in staging; verify MD5/SHA256 checksums.
- **Configuration Templating:** Apply baseline hardening (AAA, SNMPv3, Syslog, NTP, `no ip redirects`, management VRF) and site-specific variables.
- **Labeling:** Pre-print cable labels (source/dest port) and rack-unit labels before shipping to the site.
- **Go / No-Go Gate:** No hardware ships to the remote site or enters a production rack without a signed **Staging Complete** sign-off.
