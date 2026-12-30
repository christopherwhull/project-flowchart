# Enterprise Wireless (WAP) Deployment Guide

## 1. Purpose & Scope
This guide defines the standard engineering workflow for deploying enterprise Wireless Access Points (WAPs) across campus, branch, warehouse, and high-density environments. It covers RF planning, PoE/switching requirements, SSID/VLAN architecture, controller/cloud onboarding, and post-install validation.

---

## 2. Pre-Deployment Planning & RF Design

### 2.1 Site Survey Strategy
| Phase | Tooling / Method | Deliverable |
| :--- | :--- | :--- |
| **Predictive Design** | Ekahau AI Pro / Hamina using scaled CAD/PDF floorplans with wall attenuation | Preliminary AP placement, channel plan, and BOM |
| **AP-on-a-Stick (APoS)** | Tripod-mounted target AP model at ceiling height in representative zones | Measured attenuation, real-world cell boundaries |
| **Post-Install Validation** | Active + passive walk survey across all coverage zones | Heatmap sign-off (-65 dBm primary, -72 dBm secondary) |

### 2.2 RF Design Targets (Enterprise Standard)
- **Primary Coverage:** ≥ -65 dBm RSSI on 5 GHz (and 6 GHz where Wi-Fi 6E/7 is deployed)
- **Secondary Coverage (Roaming Overlap):** ≥ -72 dBm RSSI from at least two APs (15–20% cell overlap)
- **Signal-to-Noise Ratio (SNR):** ≥ 25 dB for voice/video; ≥ 20 dB for general data
- **Channel Widths:**
  - **2.4 GHz:** 20 MHz only (Channels 1, 6, 11); disable on dense APs if co-channel interference exceeds threshold
  - **5 GHz:** 20 MHz (high-density) or 40 MHz (standard enterprise); avoid 80 MHz in multi-AP environments unless spectrum is clean
  - **6 GHz:** 40 MHz or 80 MHz (PSC channels preferred for discovery)
- **Minimum Basic Data Rates:** Disable legacy 802.11b rates (1, 2, 5.5, 11 Mbps); set 12 Mbps or 24 Mbps minimum on 5 GHz to shrink cell edge and encourage timely roaming.

### 2.3 Contractor & Survey Integration Workflow
1. **Installing contractor tours site** to assess physical pathways, ceiling/wall construction, MDF/IDF closets, and lift or conduit requirements.
2. **Existing WiFi site survey is integrated into plan**, reconciling RF heatmaps, AP mounting coordinates, and PoE switch port allocations with site walkthrough findings.
3. **Installing contractor schedules date to pull wire and/or hang APs** following sign-off on the integrated deployment plan.

---

## 3. Physical Infrastructure & PoE Requirements

### 3.1 Cabling & Mounting
- **Cabling:** Minimum Cat6A (shielded/unshielded per local code) for Wi-Fi 6/6E/7 APs supporting 2.5G/5G/10G mGig uplinks.
- **Cable Length:** ≤ 90 m permanent link + 10 m patch cords (100 m total channel).
- **Mounting:** Avoid mounting above metal HVAC ductwork, inside drop-ceiling plenums (unless plenum-rated external antennas are used), or within 1 m of fluorescent ballasts/high-voltage conduits.

### 3.2 PoE Power Budget
| AP Class | Typical Standard | Switch Port Requirement |
| :--- | :--- | :--- |
| Standard Indoor Wi-Fi 6 | 802.3at (PoE+, 30 W) | Catalyst/Nexus/Aruba PoE+ port |
| Tri-Band Wi-Fi 6E / Wi-Fi 7 | 802.3bt (UPOE/PoE++, 60 W) | mGig (2.5G/5G) + 802.3bt port |
| Outdoor / Mesh / External Antenna | 802.3bt (60 W) + surge arrestor | Dedicated surge-protected uplink |

> [!IMPORTANT]
> Always size switch chassis power supplies for **full concurrent PoE draw** plus 20% headroom, not average draw, so a simultaneous reboot after a power event does not brown out APs.

---

## 4. Switching, VLANs & Controller/Cloud Architecture

### 4.1 Switch Port Configuration (Standard Trunk)
- **Native/Management VLAN:** Dedicated AP Management VLAN (untagged)
- **Tagged VLANs:** Corporate Wi-Fi, IoT/OT, Guest (quarantined/tunneled), Voice
- **PortFast / Edge:** Enable `spanning-tree portfast trunk` (Cisco) or equivalent edge-port mode
- **CDP / LLDP:** Enable LLDP-MED and CDP for PoE negotiation and inventory discovery
- **MTU:** 1500 bytes minimum; 9000 bytes (jumbo) if CAPWAP/VxLAN/GRE tunneling is used

### 4.2 SSID & Security Baseline
| SSID | Auth / Encryption | VLAN / Isolation | Notes |
| :--- | :--- | :--- | :--- |
| **Corp-WiFi** | WPA3-Enterprise (or WPA2/WPA3 transition) + 802.1X (RADIUS/ISE) | Corporate User VLANs (dynamic via RADIUS) | Enable 802.11r (FT), 802.11k, 802.11v |
| **Corp-IoT** | WPA2/WPA3-PSK (or MPSK/PPSK) | Segmented IoT VLAN | Strict ACLs; noeast-west traffic |
| **Guest-WiFi** | Open + Captive Portal (OWE/Enhanced Open if supported) | Isolated Guest VLAN / Tunneled to DMZ | Client isolation enabled; bandwidth cap |

---

## 5. Deployment & Cutover Checklist
1. **Pre-Stage:** Import AP serials/MACs into controller or cloud dashboard; assign AP groups, RF profiles, and floorplan locations.
2. **Physical Install:** Mount APs, label both ends of patch cables (`AP-<Floor>-<Num>`), and verify PoE link-up + mGig speed.
3. **Controller/Cloud Join:** Confirm CAPWAP/cloud tunnel establishment, firmware version compliance, and NTP sync.
4. **RRM / Auto-RF Stabilization:** Allow 24 hours for RRM/ARM to settle, or lock static channel/power plan for high-density zones.
5. **Validation Testing:**
   - Verify 802.1X auth, RADIUS accounting, and dynamic VLAN assignment.
   - Test seamless roaming (VoIP/Teams call walk test) across AP boundaries.
   - Verify Guest captive portal redirect, DNS, and RFC 1918 blocking.
   - Run post-install Ekahau/Hamina validation survey and archive report.
