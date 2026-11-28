---
course: Computer Networks
module: 4
module_name: "Network Topologies and VLANs"
order: 32
title: "Switching vs Routing"
difficulty: Core
tags: [cn, cn-module-4]
status: todo
---
# Switching vs Routing

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 4: Network Topologies and VLANs</span>

> [!abstract] Concept
> **Switching** moves frames **within** a network using **MAC addresses** (Layer 2). **Routing** moves packets **between** networks using **IP addresses** (Layer 3). A switch connects devices in one LAN; a router connects LANs to each other and to the internet.

## Key Points

- Switch: Layer 2, MAC table, one broadcast domain (per VLAN), forwards in hardware at wire speed.
- Router: Layer 3, routing table, separates broadcast domains, picks paths, does NAT, filtering, etc.
- Switches flood unknown destinations; routers **drop** packets with no matching route.
- Routers decrement the IP **TTL**; switches don't touch the IP header.
- **Layer 3 switches** do both: switching within VLANs and routing between them in hardware.
- MAC addresses change at every router hop; source/destination IPs stay the same (ignoring NAT).

## Example

| | Switching | Routing |
|---|---|---|
| OSI layer | 2 (Data Link) | 3 (Network) |
| Address used | MAC | IP |
| Table | MAC address (CAM) table | Routing table |
| Scope | Within a LAN / VLAN | Between networks |
| Broadcasts | Forwarded (flooded) | Not forwarded |
| Unknown destination | Flood | Drop (or default route) |
| Device | Switch | Router (or L3 switch) |

## Interview Questions

> [!question]- Difference between a switch and a router?
> A switch forwards frames inside a LAN using MAC addresses; a router forwards packets between different networks using IP addresses and routing tables, and separates broadcast domains.

> [!question]- What happens to MAC and IP addresses as a packet crosses routers?
> The source and destination IP addresses stay the same end to end (without NAT), but the Layer 2 frame is rebuilt at each hop with new source and destination MAC addresses.

> [!question]- What is a Layer 3 switch?
> A switch that can also route between VLANs/subnets in hardware, combining fast Layer 2 switching with Layer 3 routing, typically used inside campus and data-centre networks.

---
[[cn-031-virtual-lans|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-033-introduction-to-network-layer|Next →]]
