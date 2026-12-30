# Wireless WAP Multi-Branch Deployment Guide

**Purpose:** Specific guidance for planning, surveying, scheduling, and executing multi-branch wireless access point (WAP) infrastructure deployments.

---

## 1. Site Survey Procedures (Mobile App-Based)

Before ordering hardware or scheduling cabling, conduct a standardized pre-deployment site survey at each branch using a mobile survey application (e.g., Ekahau Survey, NetSpot, or vendor-native mobile survey tools).

### Pre-Survey Preparation
- Obtain current floor plans (PDF/CAD) with scale dimensions and wall material annotations (drywall, concrete, brick, glass).
- Identify existing network closets (MDF/IDF), PoE switch port availability, and ceiling heights.
- Note any RF interference sources (microwaves, neighboring tenant SSIDs, industrial equipment).

### On-Site Survey Steps
1. **Calibrate Floor Plan:** Set accurate scale using a known physical measurement (e.g., doorway width or hallway length).
2. **Walk-Through Passive & Active Survey:**
   - Measure 2.4 GHz, 5 GHz, and 6 GHz ambient noise floor and channel utilization.
   - Verify target coverage thresholds: **-65 dBm** minimum for voice/high-density areas, **-70 dBm** for general data.
   - Check SNR (Signal-to-Noise Ratio) ≥ 25 dB in primary workspaces.
3. **AP-on-a-Stick (APoS) Validation (Large/Complex Branches):**
   - Temporarily mount a representative AP at target ceiling height to validate attenuation through structural obstacles.
4. **Document Mounting & Cabling Constraints:**
   - Photograph ceiling types (drop tile, open plenum, drywall, concrete).
   - Flag locations requiring plenum-rated cabling, surface raceway, or specialized mounting brackets.

### Contractor & Survey Integration Workflow
1. **Installing contractor tours site** to inspect physical pathways, ceiling types, MDF/IDF closets, and mounting/lift constraints.
2. **Existing WiFi site survey is integrated into plan**, aligning predictive/APoS AP placements, cable drop locations, and PoE switch port budgets with contractor walkthrough findings.
3. **Installing contractor schedules date to pull wire and/or hang APs** once the integrated deployment plan is approved.

---

## 2. AP Capacity Planning by Branch

Size AP counts and PoE switch budgets based on branch square footage, user/device density, and physical obstructions.

| Branch Tier | Typical Sq Ft | Concurrent Users / Devices | Recommended APs | PoE Budget (Min) | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Small / Satellite** | < 2,500 | 10–25 users (30–75 devices) | 2–3 APs | 90W (802.3at) | Minimum 2 APs for basic redundancy |
| **Medium / Standard** | 2,500–7,500 | 25–75 users (75–225 devices) | 4–8 APs | 240W (802.3at/bt) | Separate guest & corporate VLANs |
| **Large / Regional** | 7,500–20,000+ | 75–200+ users (225–600+ devices) | 9–20+ APs | 480W+ (802.3bt) | High-density channel plan (20/40 MHz) |

### Capacity Rules of Thumb
- **Device Density:** Plan for ~3 devices per user (laptop, phone, tablet/IoT) and cap at **25–35 active client devices per AP radio** for consistent throughput.
- **Channel Planning:** Use non-overlapping 20 MHz channels on 2.4 GHz (1, 6, 11) and 20/40 MHz channels on 5 GHz to minimize co-channel interference.
- **Uplink & PoE:** Ensure Cat6/Cat6A cabling to each AP location and verify switch PoE+ (802.3at, 30W) or UPOE/802.3bt (60W+) headroom.

---

## 3. Facility Coordination (Lifts, Conduit Runs)

Multi-branch deployments frequently stall on facility and landlord dependencies. Coordinate these **at least 3–4 weeks prior** to installation.

- **Scissor Lifts / Boom Lifts:**
  - Required for ceilings > 12 ft (warehouses, lobbies, high-bay retail).
  - Verify floor load limits, doorway/elevator clearances, and indoor electric (non-marking tires) lift requirements.
  - Confirm operator certification (OSHA/ANSI) before delivery.
- **Conduit & Core Drilling:**
  - Coordinate with building management/landlord for fire-rated wall penetrations, conduit runs, and firestop sealing.
  - Schedule noisy or dusty work (core drilling, concrete anchoring) outside business hours.
- **After-Hours & Security Access:**
  - Arrange keycards, alarm codes, and escort requirements for cabling and installation crews.

---

## 4. Multi-Site Scheduling

Use a wave-based rollout model to balance vendor capacity, procurement lead times, and IT support bandwidth.

### Rollout Wave Structure
1. **Pilot Wave (1–2 Branches):** Validate AP templates, SSID/RADIUS profiles, and cutover runbooks.
2. **Regional Waves (3–5 Branches/Week):** Group branches geographically to minimize travel costs for cabling and installation teams.
3. **Buffer & Remediation:** Reserve 20% schedule buffer between waves for Punch-List items (e.g., missed cable drops, PoE port issues).

### Per-Branch Cutover Checklist
- [ ] Cabling tested and certified (Fluke/wiremap) prior to AP arrival.
- [ ] Switch ports pre-configured (trunk/access VLANs, PoE enabled, LLDP).
- [ ] APs pre-staged and claimed in cloud/controller management portal.
- [ ] Cutover executed during scheduled maintenance window; post-cutover speed and roaming tests completed.

---

## 5. Installer Certification Requirements

Ensure all field technicians and cabling contractors meet minimum qualification standards:

- **Low-Voltage Cabling:** BICSI Installer/Technician certification (or equivalent state/local low-voltage license); experience with Cat6/Cat6A termination and Fluke DSX/DTX certification.
- **Wireless Installation:** Vendor-specific wireless certification (e.g., Cisco CCNA Wireless / CWNA / Aruba ACMA) for lead engineers; demonstrated experience with ceiling/wall mounting and survey validation.
- **Safety & Compliance:** OSHA 10/30, aerial/scissor lift operator certification where applicable, and background checks for restricted/secure branch facilities.
