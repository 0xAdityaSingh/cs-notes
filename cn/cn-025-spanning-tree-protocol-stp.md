---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 25
title: "Spanning Tree Protocol (STP)"
difficulty: 
tags: [cn, cn-module-3]
status: todo
---
# Spanning Tree Protocol (STP)

<span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> The **Spanning Tree Protocol (STP, IEEE 802.1D)** builds a **loop-free logical tree** over a switched network with redundant links. Switches elect a **root bridge**, each switch picks its best path to the root, and redundant ports are put into **blocking** state. If an active link fails, STP recalculates and unblocks a backup.

## Key Points

- Switches exchange **BPDUs** (Bridge Protocol Data Units).
- **Root bridge** = lowest **Bridge ID** (priority, default 32768, + MAC address).
- Each non-root switch picks a **root port**: lowest total **path cost** to the root (cost: 10 Gbps = 2, 1 Gbps = 4, 100 Mbps = 19 in 802.1D-1998).
- Each segment picks one **designated port**; all others become **blocking (alternate)**.
- Port states (classic STP): blocking → listening → learning → forwarding; convergence ~30–50 s.
- **RSTP (802.1w)** converges in about a second; **MSTP (802.1s)** runs instances per VLAN group. Edge ports use **PortFast** + **BPDU Guard**.

## Example

```mermaid
flowchart TD
    R["Switch A: root bridge (lowest bridge ID)"]
    B[Switch B]
    C[Switch C]
    R ---|"designated → root port, cost 4"| B
    R ---|"designated → root port, cost 4"| C
    B -.-|"blocked (alternate port on C)"| C
```
Both B and C reach the root directly with cost 4. On the B–C link, B's port becomes designated and C's port is **blocked**, removing the loop. If the A–C link fails, C's blocked port moves to forwarding.

## Interview Questions

> [!question]- How is the root bridge elected in STP?
> The switch with the lowest Bridge ID wins. The Bridge ID is the configurable priority (default 32768) followed by the switch's MAC address, so with equal priorities the lowest MAC wins.

> [!question]- What are root, designated and blocked ports?
> A root port is a non-root switch's best (lowest-cost) port toward the root. A designated port is the port on each segment that forwards toward that segment. All other ports are blocked to break loops.

> [!question]- STP vs RSTP?
> RSTP (802.1w) is a faster evolution of STP with fewer port states, proposal/agreement handshakes and alternate/backup port roles, converging in about a second instead of 30–50 seconds.

---
[[cn-024-why-do-we-need-stp|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-026-network-topologies-and-vlans-introduction|Next →]]
