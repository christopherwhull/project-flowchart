# Guest Portal & Enterprise ISP Deployment Guide

## 1. Purpose & Scope
This guide covers the architecture, security controls, and ISP/WAN integration required to deploy an enterprise Guest Wi-Fi network with a Captive Portal, isolated from corporate internal networks.

---

## 2. Guest Network Architecture

### 2.1 Traffic Isolation Models
| Model | How It Works | Best For |
| :--- | :--- | :--- |
| **Dedicated Guest ISP (Physical/VLAN)** | Guest VLAN terminates on a dedicated firewall/router interface connected to a separate broadband/business ISP | Zero-risk separation from corporate WAN; offloads guest bandwidth |
| **Centralized DMZ Tunneling** | APs/controllers tunnel guest traffic (CAPWAP/GRE/VxLAN) to a DMZ anchor controller | Multi-branch consistency; centralized captive portal & content filtering |
| **Local Breakout with Firewall Zone** | Guest VLAN breaks out locally at the branch firewall into a dedicated `GUEST` security zone | SD-WAN / dual-ISP branches using policy-based routing (PBR) |

### 2.2 Mandatory Security Controls
- **Client-to-Client Isolation:** Enable L2 client isolation / peer-to-peer blocking on the Guest SSID and switch/firewall so guests cannot scan or attack each other.
- **RFC 1918 / Internal Blocking:** Explicitly deny Guest-to-Corporate (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`) at the firewall/ACL, allowing only DNS, DHCP, and HTTP/HTTPS to the captive portal and internet.
- **Rate Limiting:** Apply per-client bandwidth caps (e.g., 10–25 Mbps down / 5–10 Mbps up) and aggregate guest SSID caps so guests cannot starve corporate traffic.
- **DNS & Content Filtering:** Point guest DHCP to filtered DNS (e.g., Umbrella, Cloudflare for Families/Gateway, Quad9) to block malware and C2 domains.

---

## 3. Captive Portal Design & Troubleshooting

### 3.1 Captive Portal Flow
1. Client associates to `Guest-WiFi` and receives an IP, subnet mask, gateway, and DNS via DHCP.
2. Client OS sends a Captive Network Assistant (CNA) probe (e.g., `captive.apple.com`, `connectivitycheck.gstatic.com`, `www.msftconnecttest.com`).
3. Network intercepts HTTP/DNS and returns an HTTP 302 redirect to the Captive Portal URL.
4. User accepts the Acceptable Use Policy (AUP) or completes sponsor/voucher auth.
5. Firewall/controller moves client from `Pre-Auth` to `Post-Auth` role and grants internet access.

### 3.2 Common Captive Portal Pitfalls
- **HSTS / HTTPS Redirect Failures:** Modern browsers block HTTPS interception. Always use a **publicly trusted TLS certificate** on the captive portal FQDN and allow DNS resolution of that FQDN in the `Pre-Auth` ACL.
- **Walled Garden Gaps:** If using external IdPs (Okta, Google, Entra ID) or cloud portals, whitelist all required CDN/auth domains and OCSP/CRL endpoints in the `Pre-Auth` walled garden.
- **Short DHCP Leases:** Use 30–60 minute DHCP leases on high-turnover guest subnets (e.g., `/22` or `/21`) to prevent IP pool exhaustion.

---

## 4. Enterprise ISP Handoff & Validation Checklist
1. **Circuit Handoff:** Verify ISP demarcation (RJ45 vs. SFP/SFP+ fiber), static IP/subnet (`/30` or `/29`), default gateway, and BGP/static routing details.
2. **Duplex & Speed:** Hard-code or verify auto-negotiation matches ISP CPE (avoid 100/Full vs. Auto mismatch).
3. **NAT & PAT:** Configure outbound PAT for the Guest subnet; verify port-exhaustion thresholds if supporting 500+ concurrent guests.
4. **End-to-End Test:**
   - Connect a test device (iOS, Android, Windows, macOS) to `Guest-WiFi`.
   - Confirm CNA popup appears automatically.
   - Complete portal login and verify internet reachability + speed cap.
   - Attempt `ping`/`curl` to an internal corporate IP and confirm it is **blocked**.
