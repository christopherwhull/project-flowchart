# Vendor Selection Guide

Evaluating network hardware and security vendors requires balancing technical fit, Total Cost of Ownership (TCO), supply-chain lead times, licensing predictability, and operational support maturity. This guide covers the primary enterprise networking and security vendors: **Cisco**, **Arista**, **Juniper**, **F5**, **Palo Alto Networks**, and **Fortinet**.

---

## 1. Evaluation Criteria

| Criterion | Key Questions to Ask |
| :--- | :--- |
| **Technical Fit** | Does the platform support required protocols (EVPN/VXLAN, BGP, MPLS, SD-WAN, TLS inspection) at the needed scale and port density? |
| **Total Cost of Ownership (TCO)** | What is the 5-year cost including hardware, mandatory subscriptions/licensing, optics, power/cooling, and SmartNet/support? |
| **Lead Times & Supply Chain** | Are standard SKUs available within 2–6 weeks, or do custom/high-density chassis have 12–26+ week lead times? |
| **Licensing Model** | Is licensing perpetual, term-based (3/5/7 yr), or subscription-gated (features stop working if expired)? |
| **Automation & Telemetry** | Does the OS expose gNMI/OpenConfig, RESTCONF/NETCONF, streaming telemetry, and Ansible/Terraform modules? |
| **Support & TAC Quality** | How responsive is vendor TAC for Sev-1 outages, RMA replacement (4-hour vs. NBD), and bug-fix turnaround? |
| **Team Familiarity** | Does the operations team already know the CLI/GUI, or is training/certification required? |

---

## 2. Vendor Profiles

### Cisco Systems (Catalyst / Nexus / IOS-XR / Meraki)
- **Strengths:** Broadest enterprise portfolio (campus access, data center, WAN, wireless, security), deep TAC ecosystem, mature SmartNet RMA logistics, and extensive third-party integration.
- **Watch-outs:** Complex DNA/Essentials/Advantage licensing tiers; recurring subscription renewals can inflate 5-year TCO; IOS-XE vs. NX-OS vs. IOS-XR command divergence.
- **Best For:** Standardized enterprise campuses, regulated environments requiring proven global RMA, and mixed Catalyst/Nexus/ASA/FTD estates.

### Arista Networks (EOS / CloudVision)
- **Strengths:** Single, consistent Linux-based OS (**EOS**) across leaf/spine, campus, and routing; industry-leading streaming telemetry (CloudVision); clean, predictable licensing; strong EVPN/VXLAN and 100G/400G/800G data center performance.
- **Watch-outs:** Smaller campus wireless/branch footprint compared to Cisco/Fortinet; CloudVision adds cost if adopted for full-lifecycle management.
- **Best For:** Data center leaf-spine fabrics, high-frequency/low-latency networks, and automation-first engineering teams.

### Juniper Networks (Junos / Mist AI)
- **Strengths:** Unified **Junos OS** with commit/rollback and candidate configs; **Mist AI** leads in wireless AIOps and campus/branch automation; strong carrier/service-provider routing (MX/PTX) and EVPN.
- **Watch-outs:** Smaller enterprise campus market share than Cisco; HPE acquisition integration roadmap should be monitored for long-term SKU alignment.
- **Best For:** Service provider/core routing, AI-driven wireless campus deployments (Mist), and teams that value Junos commit-confirmed safety.

### F5 Networks (BIG-IP LTM / GTM / APM / NGINX)
- **Strengths:** Gold standard for enterprise Application Delivery Controllers (ADC), complex L4–L7 iRules traffic steering, SSL/TLS offloading, and hybrid/multi-cloud load balancing.
- **Watch-outs:** High acquisition and renewal cost; steep learning curve for iRules and TMOS; hardware-to-VE/rSeries migration planning required.
- **Best For:** Mission-critical L7 load balancing, SSL inspection/offload, global server load balancing (DNS/GTM), and legacy-to-modern app bridging.

### Palo Alto Networks (PA-Series / Panorama / Prisma)
- **Strengths:** Market-leading Next-Generation Firewall (NGFW) with App-ID, User-ID, and Threat Prevention; strong centralized management via **Panorama**; cohesive SASE/SASE-cloud integration (Prisma).
- **Watch-outs:** Premium pricing (hardware + Threat/URL/WildFire/DNS subscriptions); commit times on Panorama/PA-series can be slow on large rulebases.
- **Best For:** Perimeter and data-center segmentation, zero-trust enforcement, and organizations standardizing on Panorama + Prisma SASE.

### Fortinet (FortiGate / FortiSwitch / FortiAP)
- **Strengths:** Exceptional price-to-performance ratio driven by custom **SPU/ASIC** hardware acceleration; unified Security Fabric (firewall + switch + AP); competitive lead times and lower TCO.
- **Watch-outs:** Rapid FortiOS release cadence requires disciplined patching/firmware lifecycle management; occasional security advisories on SSL-VPN/management interfaces require strict OOB/hardening.
- **Best For:** Cost-sensitive distributed branches, SD-WAN deployments, mid-market/enterprise edge firewalls, and consolidated branch stacks.

---

## 3. TCO & Lead-Time Checklist

1. **Always model 5-year TCO** (CapEx + 5 years of OpEx/subscriptions + spares + optics).
2. **Verify third-party optics policy** — Arista and Juniper are generally permissive; Cisco/Palo Alto/Fortinet may require `service unsupported-transceiver` or vendor-coded optics for TAC support.
3. **Confirm RMA SLA** — Mission-critical core/perimeter pairs should carry 4-hour or Next-Business-Day (NBD) hardware replacement plus on-site cold spares for remote sites.
4. **Lock in lead times early** — Obtain written distributor/VAR lead-time estimates before finalizing project schedules.
