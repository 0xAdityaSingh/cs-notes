---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 18
title: "Network Device"
difficulty: Basic
tags: [cn, cn-module-3]
status: todo
---
# Network Device

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> **Network devices** connect hosts and networks and move traffic between them. They differ in **which layer they work at**, and so in how smart they are: a **hub** repeats bits, a **switch** forwards frames by MAC address, and a **router** forwards packets between networks by IP address.

## Key Points

- **Repeater (L1):** regenerates a weak signal to extend distance.
- **Hub (L1):** multi-port repeater; sends every bit to all ports; one **collision domain**; obsolete.
- **Bridge (L2):** connects two LAN segments, filters by MAC.
- **Switch (L2):** multi-port bridge; learns MAC → port; each port is its own collision domain; one broadcast domain (unless VLANs).
- **Router (L3):** connects different networks; routes by IP; each interface is its own broadcast domain.
- **Gateway:** translates between different protocols/architectures (often means the default router).
- Others: **access point** (wireless ↔ wired, L2), **modem** (digital ↔ analog), **firewall**, **L3 switch**, **load balancer**.

## Example

| Device | Layer | Forwards based on | Collision domains | Broadcast domains |
|---|---|---|---|---|
| Hub | 1 | Nothing (repeats to all) | 1 for all ports | 1 |
| Switch | 2 | MAC address | 1 per port | 1 (per VLAN) |
| Router | 3 | IP address | 1 per port | 1 per port |

## Interview Questions

> [!question]- Hub vs switch vs router?
> A hub (L1) repeats incoming bits to every port. A switch (L2) learns MAC addresses and forwards frames only to the right port. A router (L3) connects different networks and forwards packets based on IP addresses using a routing table.

> [!question]- What is a collision domain and a broadcast domain?
> A collision domain is the set of devices whose transmissions can collide (all ports of a hub; one port of a switch). A broadcast domain is the set of devices that receive each other's broadcasts; routers (and VLANs) separate them.

> [!question]- What is a Layer 3 switch?
> A switch that can also route between VLANs/subnets in hardware, combining Layer 2 switching with Layer 3 IP routing.

---
[[cn-017-full-duplex-vs-half-duplex|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-019-mac-address|Next →]]
