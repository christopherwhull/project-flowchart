# Wi-Fi Assessment & Discovery Questionnaire

Use this questionnaire during pre-sales, discovery, or site-refresh scoping to capture all physical, RF, security, and operational requirements before designing a wireless network.

---

## 1. Site & Facility Details
- **Site Name & Address:**
- **Facility Type:** (Corporate Office / Warehouse / Manufacturing / Healthcare / Retail / Campus / Outdoor)
- **Total Square Footage & Number of Floors:**
- **Ceiling Heights & Construction:** (Drop ceiling, open metal deck, concrete/rebar, brick, glass/low-E, racking height)
- **Floorplans Available?** (CAD `.dwg` preferred, or scaled `.pdf` with known dimensions)
- **Hazardous / Special Environments?** (Freezers, NEMA enclosures, Class I Div 2, outdoor weatherproofing)

---

## 2. User, Device & Application Profile
- **Total Concurrent Users / Peak Headcount:**
- **Average Devices per User:** (e.g., laptop + phone + tablet = 3)
- **Critical Applications:**
  - [ ] Voice over Wi-Fi / Microsoft Teams / Zoom
  - [ ] Warehouse RF Scanners / Handhelds (specify models & 2.4 vs 5 GHz support)
  - [ ] Medical / IoT / Building Automation Devices
  - [ ] High-bandwidth CAD / VDI / Large File Transfers
- **Legacy Device Constraints:** Are there any 2.4 GHz-only, 802.11a/b/g, or non-WPA3 devices that must be supported?

---

## 3. Existing Network & Cabling Infrastructure
- **Current Wireless Vendor & AP Models:**
- **Pain Points with Current Wi-Fi:** (Dead zones, roaming drops, slow speeds, auth failures, interference)
- **Switching Infrastructure:**
  - Switch vendor/models at access layer:
  - PoE budget available (802.3af / 802.3at PoE+ / 802.3bt UPOE)?
  - Multi-gigabit (2.5G/5G mGig) ports available?
- **Cabling:**
  - Existing cable type (Cat5e / Cat6 / Cat6A) and certification status:
  - Are new cable drops required, and who is responsible for low-voltage cabling?
- **WAN / Internet Uplink Bandwidth:** (Symmetrical/asymmetrical speed,ISP handoff)

---

## 4. Security, Authentication & Segmentation
- **Required SSIDs (aim for ≤ 3–4 per radio):**
  1. Corporate / Employee:
  2. Guest / Visitor:
  3. IoT / Scanners / Facilities:
- **Authentication Backend:** (Active Directory / Entra ID / Okta / Cisco ISE / ClearPass / FreeRADIUS)
- **Certificate / PKI:** Is an internal PKI (ADCS, SCEP, MDM-pushed certs) available for EAP-TLS?
- **Guest Access Requirements:** (Click-through, sponsored approval, SMS/email registration, voucher, bandwidth limit)

---

## 5. Operations, Compliance & Timeline
- **Management Preference:** (Cloud-managed vs. On-Premises Controller)
- **Compliance Frameworks:** (PCI-DSS, HIPAA, SOX, NIST)
- **Target Go-Live Date & Maintenance Windows:**
- **Post-Install Deliverables Required:** (Validation survey heatmap, as-built Visio/floorplan, runbook)
