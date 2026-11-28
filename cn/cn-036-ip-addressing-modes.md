---
course: Computer Networks
module: 5
module_name: "Network Layer: IP Addressing"
order: 36
title: "IP Addressing Modes"
difficulty: Basic
tags: [cn, cn-module-5]
status: todo
---
# IP Addressing Modes

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 5: Network Layer: IP Addressing</span>

> [!abstract] Concept
> **IP addressing modes** describe **who receives** a packet: **unicast** (one specific host), **broadcast** (every host on the network), **multicast** (a subscribed group of hosts) and, in IPv6 and some services, **anycast** (the nearest of several hosts sharing the same address).

## Key Points

- **Unicast:** one-to-one; normal traffic like web browsing.
- **Broadcast:** one-to-all in a subnet. Limited broadcast `255.255.255.255` (not routed); directed broadcast = the subnet's last address (usually blocked by routers). Used by ARP and DHCP discovery.
- **Multicast:** one-to-many subscribers; IPv4 range `224.0.0.0/4` (class D). Hosts join groups with **IGMP**. Used for IPTV, routing protocols (OSPF uses 224.0.0.5).
- **Anycast:** one-to-nearest; the same address is announced from many places and routing delivers to the closest. Used by DNS root servers and CDNs.
- **IPv6 has no broadcast**; it uses multicast (e.g. all-nodes `ff02::1`) instead.

## Example

```mermaid
flowchart LR
    subgraph Unicast
        S1[Sender] --> U1[Host]
    end
    subgraph Broadcast
        S2[Sender] --> B1[Host]
        S2 --> B2[Host]
        S2 --> B3[Host]
    end
    subgraph Multicast
        S3[Sender] --> M1[Member]
        S3 --> M2[Member]
        X1[Non-member]
    end
    subgraph Anycast
        S4[Sender] --> N1[Nearest server]
        F1[Farther server]
    end
```

## Interview Questions

> [!question]- Difference between broadcast and multicast?
> Broadcast goes to every host on the local network whether interested or not; multicast goes only to hosts that have joined the group, and can cross routers that support multicast routing.

> [!question]- What is anycast and where is it used?
> Several servers share one IP address and routing sends each packet to the topologically nearest one. It's used by DNS root servers, public resolvers like 1.1.1.1 and CDNs.

> [!question]- Does IPv6 support broadcast?
> No. IPv6 replaces broadcast with multicast groups such as ff02::1 (all nodes on the link).

---
[[cn-035-ipv4-datagram|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-037-private-vs-public-ip|Next →]]
