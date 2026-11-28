---
course: Computer Networks
module: 5
module_name: "Network Layer: IP Addressing"
order: 33
title: "Introduction to Network Layer"
difficulty: Basic
tags: [cn, cn-module-5]
status: todo
---
# Introduction to Network Layer

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 5: Network Layer: IP Addressing</span>

> [!abstract] Concept
> The **network layer** (OSI Layer 3) gets packets from the **source host to the destination host across multiple networks**. Its two core jobs are **addressing** (giving every host a logical IP address) and **routing/forwarding** (choosing the path and moving packets hop by hop through routers).

## Key Points

- Main protocol: **IP** (IPv4 / IPv6); helpers: **ICMP** (errors, ping), **ARP** (IP → MAC), routing protocols (OSPF, BGP).
- **Forwarding:** per-router action, moving a packet from input to output port using the forwarding table.
- **Routing:** network-wide process that computes the paths and fills those tables.
- Service is **best effort**, **connectionless**: no delivery, order or timing guarantees (TCP adds reliability above).
- Handles **fragmentation** (IPv4) when a packet exceeds a link's MTU.
- Unit of data: **packet** (datagram).

## Example

```mermaid
flowchart LR
    H1[Host A 10.0.1.5] --> R1[Router 1]
    R1 --> R2[Router 2]
    R2 --> R3[Router 3]
    R3 --> H2[Host B 192.168.2.9]
```
Each router looks up the destination IP in its forwarding table and passes the packet one hop closer.

## Interview Questions

> [!question]- What are the main functions of the network layer?
> Logical addressing (IP), routing (computing paths between networks), forwarding (moving packets hop by hop), and fragmentation when needed.

> [!question]- Difference between routing and forwarding?
> Forwarding is the local action of moving a packet from a router's input to the right output using its table. Routing is the network-wide process (algorithms and protocols) that builds those tables.

> [!question]- Is IP reliable?
> No. IP is best effort and connectionless: packets can be lost, duplicated or reordered. Reliability is added by higher layers such as TCP.

---
[[cn-032-switching-vs-routing|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-034-ipv4-introduction|Next →]]
