# Install an F5 VIP and iRule Project Template

A practical, ITIL 4-aligned project template for deploying an **F5 BIG-IP LTM Virtual Server (VIP)**, including Nodes, Pool, Health Monitor, ClientSSL/ServerSSL profiles, SNAT Pool, iRule, and pre/post-change verification.

---

## 1. Design & Pre-Requisites

| Parameter | Example / Requirement | Owner |
| :--- | :--- | :--- |
| **VIP IP & Port** | `10.10.20.50:443` (TCP) | NetOps |
| **DNS / FQDN** | `app.example.com` -> VIP IP | DNS / App Team |
| **Backend Pool Members** | `10.20.30.11:8443`, `10.20.30.12:8443` | App Team |
| **Health Monitor** | Custom HTTPS monitor (`/healthz` -> `200 OK`) | NetOps / App Team |
| **TLS Certificates** | ClientSSL cert/key/chain uploaded to BIG-IP | Security / NetOps |
| **SNAT** | Dedicated SNAT Pool (avoid `AutoMap` for high-concurrency) | NetOps |
| **iRule** | Approved & syntax-checked iRule (e.g., HTTP->HTTPS redirect or header injection) | NetOps |

---

## 2. Phase 1: Pre-Change Checks

- [ ] **Check HA & Sync status:** Confirm BIG-IP pair is `In Sync` and Active/Standby roles are clear.
- [ ] **Create UCS backup:** Save a pre-change UCS archive before modifying configuration.

```bash
tmsh show cm sync-status
tmsh save sys ucs /var/local/ucs/pre-vip-install-$(date +%Y%m%d).ucs
```

- [ ] **Verify backend reachability:** Confirm Self-IP / SNAT IP can reach pool members on service port (`curl -vk` or `nc -zv`).

---

## 3. Phase 2: Build Objects (Nodes, Monitor, Pool, Profiles)

1. **Create Health Monitor:**
   - Type: `HTTPS` (or `HTTP`), Interval: `5`, Timeout: `16`.
   - Send String: `GET /healthz HTTP/1.1\r\nHost: app.example.com\r\nConnection: Close\r\n\r\n`
   - Receive String: `200 OK`
2. **Create Pool & Nodes:**
   - Load Balancing Method: `Least Connections (member)`
   - Action On Service Down: `Reselect` (or `Reject` for stateful/fast-failover)
   - Attach Health Monitor and add backend nodes.
3. **Create Profiles:**
   - **TCP Profile:** `tcp-wan-optimized` (client-side) / `tcp-lan-optimized` (server-side)
   - **HTTP Profile:** `http` (with `X-Forwarded-For` enabled if needed)
   - **ClientSSL Profile:** Attach cert, key, and intermediate chain; enforce TLS 1.2/1.3.
   - **ServerSSL Profile:** Attach `serverssl` (if end-to-end TLS is required).
4. **Create SNAT Pool:**
   - Add dedicated SNAT translation IP(s) in the backend VLAN.

---

## 4. Phase 3: Create iRule & Virtual Server (VIP)

- [ ] **Create & validate iRule:**

```tcl
when HTTP_REQUEST {
    HTTP::header insert "X-Forwarded-Proto" "https"
}
```

- [ ] **Create Virtual Server (`vs_app_example_443`):**
  - Destination: `10.10.20.50:443`
  - Profiles: `tcp-wan-optimized` (client), `tcp-lan-optimized` (server), `http`, `clientssl_app_example`, `serverssl`
  - Source Address Translation: `SNAT Pool` (`snat_app_example`)
  - Default Pool: `pool_app_example_8443`
  - iRules: `irule_xff_proto`

---

## 5. Phase 4: Post-Change Validation & Rollback

- [ ] **Verify Pool & VIP status:**

```bash
tmsh show ltm virtual vs_app_example_443
tmsh show ltm pool pool_app_example_8443 members
```

- [ ] **End-to-end test:** Test via `curl -vk https://app.example.com/healthz` (or host-header override) and verify `200 OK` + expected headers.
- [ ] **Check logs:** Tail `/var/log/ltm` for any TCL iRule runtime errors or monitor flaps.
- [ ] **ConfigSync:** Sync configuration to Standby unit (`tmsh run cm config-sync to-group <device-group>`).

### Rollback
If the VIP or iRule causes errors:
1. Detach the iRule or disable the Virtual Server (`tmsh modify ltm virtual vs_app_example_443 disabled`).
2. If needed, restore the pre-change UCS (`tmsh load sys ucs /var/local/ucs/pre-vip-install-YYYYMMDD.ucs`).
