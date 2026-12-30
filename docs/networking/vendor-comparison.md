# Vendor Comparison Matrix

Side-by-side comparison of **Cisco**, **Arista**, **Juniper**, **F5**, **Palo Alto Networks**, and **Fortinet** across licensing, lead times, automation, support, and primary enterprise use cases.

---

## 1. High-Level Comparison Matrix

| Vendor | Primary Strengths | Licensing Model | Typical Lead Time | Automation / APIs | Best-Fit Use Cases |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Cisco** | Full-stack portfolio, global RMA, deep enterprise ecosystem | Hardware + mandatory DNA/Smart Licensing (3/5/7 yr) | 4–12 weeks (model dependent) | NETCONF/RESTCONF, gNMI, Ansible, Catalyst Center | Enterprise campus, mixed DC/WAN, regulated orgs |
| **Arista** | Single OS (EOS), CloudVision telemetry, low-latency DC | Perpetual base OS + optional CloudVision/feature licenses | 2–8 weeks | eAPI (JSON-RPC), gNMI/OpenConfig, Ansible, AVD | Data center leaf-spine, 100G/400G fabrics, automation-first teams |
| **Juniper** | Junos commit/rollback, Mist AI wireless, carrier routing | Perpetual base + subscription for Mist AI / advanced features | 4–10 weeks | NETCONF/XML, PyEZ, gNMI, Mist API | Core/ISP routing, AI-driven campus wireless, EVPN fabrics |
| **F5** | L4–L7 ADC, iRules flexibility, SSL/TLS offload | Hardware/VE + Good/Better/Best + support renewal | 2–6 weeks (VE immediate) | iControl REST, AS3 (declarative), Terraform | Mission-critical L7 load balancing, GTM/DNS, SSL offload |
| **Palo Alto** | NGFW App-ID, Panorama, Prisma SASE integration | Hardware + annual/multi-year Threat/URL/WildFire/DNS | 3–8 weeks | XML/REST API, Panorama, Terraform, Ansible | Perimeter & DC segmentation, zero-trust, SASE |
| **Fortinet** | Price/performance (ASIC), unified Security Fabric, SD-WAN | Hardware + FortiGuard UTP/Enterprise bundles | 2–6 weeks | FortiOS REST API, FortiManager, Ansible | Distributed branches, SD-WAN, cost-effective NGFW |

---

## 2. Operational & TCO Considerations

### Licensing & Renewal Risk
- **Subscription-Gated (Cisco DNA, Palo Alto, Fortinet):** Advanced security/management features stop updating or functioning if subscriptions lapse. Budget renewals into 5-year OpEx.
- **Perpetual-Friendly (Arista EOS, Juniper Base):** Core routing/switching continues operating even if management/telemetry subscriptions are not renewed, though TAC/RMA still requires active support.

### Optics & Third-Party Transceivers
- **Arista & Juniper:** Generally permissive with MSA-compliant third-party optics.
- **Cisco, Palo Alto, Fortinet:** Often require vendor-coded optics for full TAC support; third-party optics may work with `service unsupported-transceiver` (Cisco) but can be flagged during TAC cases.

### Management & Telemetry
- **Centralized GUI/Cloud:** Cisco Catalyst Center / Meraki, Arista CloudVision, Juniper Mist, Palo Alto Panorama, Fortinet FortiManager.
- **Infrastructure-as-Code (IaC):** Arista AVD (Ansible), F5 AS3 (declarative JSON), Juniper PyEZ/Terraform, and Palo Alto Terraform/Ansible are the most mature for automated GitOps workflows.
