# Data Center Redo Project Template

A practical, ITIL 4-aligned project template for **Data Center Modernization / Redo**, covering dual-homing, vPC / StackWise Virtual (SVL), migration/cutover sequencing, validation, and rollback.

---

## 1. Architecture & Pre-Cutover Readiness

| Workstream | Deliverable | Owner |
| :--- | :--- | :--- |
| **Target Topology** | Approved L1/L2/L3 design (Spine-Leaf or Collapsed Core, vPC / SVL) | Network Architect |
| **IP / VLAN / VRF Plan** | Subnet, VLAN, HSRP/VRRP, BGP/OSPF ASN & area mapping | NetOps |
| **Dual-Homing Matrix** | Server/firewall/F5 LACP port-channel mapping across Peer-1 & Peer-2 | DC Ops / NetOps |
| **Change & Backout Plan** | Step-by-step MOP with timed checkpoints and hard go/no-go gates | Change Manager |

---

## 2. Phase 1: Parallel Build & Staging

- [ ] **Deploy new core/aggregation pair:** Rack, power, and cable new Nexus 9000 (vPC) or Catalyst 9500/9600 (SVL) pair.
- [ ] **Configure vPC / SVL:**
  - Dedicated `peer-keepalive` (out-of-band/mgmt VRF).
  - Dual-link `peer-link` (port-channel, 10G/40G/100G).
  - Consistent `vpc domain`, `peer-switch`, `auto-recovery`, and `delay restore`.
- [ ] **Pre-stage configs:** Apply VLANs, SVIs, FHRP (HSRP/VRRP), routing protocols, QoS, and ACLs.
- [ ] **Verify vPC / SVL health:**

```text
! Cisco NX-OS vPC verification
show vpc brief
show vpc consistency-parameters global
show port-channel summary
```

---

## 3. Phase 2: Dual-Homing & L2/L3 Interconnect

- [ ] **Establish L3 transit:** Bring up OSPF/BGP uplinks to WAN/Firewall core with higher cost/MED (drain state) until cutover.
- [ ] **Verify routing tables:** Confirm expected prefixes are learned without asymmetric paths.
- [ ] **Pre-cable server/F5/firewall second legs:** Connect secondary NICs/ports to new switch pair in `suspend` or `shut` state if migrating live.

---

## 4. Phase 3: Migration / Cutover Execution

- [ ] **T-0 Baseline:** Capture `show ip route`, `show bgp summary`, `show mac address-table count`, and `show vpc` on legacy and new gear.
- [ ] **Shift L3 gateway / FHRP:** Lower HSRP/VRRP priority on legacy core; verify new core becomes Active.
- [ ] **Shift routing cost:** Remove elevated OSPF cost / BGP AS-prepend on new core; verify traffic shifts cleanly.
- [ ] **Migrate dual-homed hosts:** Move remaining single-homed or legacy-homed port-channels to new vPC/SVL pair.
- [ ] **Clear stale ARP/MAC:** Trigger GARP or clear ARP/CAM where needed for fast convergence.

---

## 5. Phase 4: Post-Cutover Validation

- [ ] **Control plane:** `show bgp all summary`, `show ip ospf neighbor`, `show hsrp brief` — all `Established`/`FULL`/`Active`.
- [ ] **Data plane:** Ping/traceroute across all VRFs, DMZs, and WAN; verify zero packet loss.
- [ ] **vPC / SVL symmetry:** Confirm `Consistency status: success` and no orphan-port blackholing.
- [ ] **Application smoke test:** Confirm F5 VIPs, firewall sessions, and critical apps are healthy.

---

## 6. Phase 5: Rollback Plan (Go / No-Go)

!!! warning "Rollback Trigger"
    If critical application traffic fails validation for >15 minutes or a vPC/routing loop occurs, execute rollback immediately.

1. Restore elevated OSPF cost / BGP AS-prepend on new core.
2. Restore HSRP/VRRP priority on legacy core to reclaim Active gateway.
3. Re-enable legacy port-channels / shut new migration ports.
4. Verify traffic returns to legacy path and notify stakeholders.
