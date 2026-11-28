---
course: Computer Networks
module: 10
module_name: "Switching Techniques"
order: 86
title: "Datagram Packet Switching"
difficulty: Basic
tags: [cn, cn-module-10]
status: todo
---
# Datagram Packet Switching

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 10: Switching Techniques</span>

> [!abstract] Concept
> **Datagram packet switching** is **connectionless**: there's no setup phase, and **each packet is routed independently** using the destination address in its header. Packets of the same message may take **different paths** and arrive **out of order**, so the receiver (or a higher layer like TCP) reorders them. The Internet's IP layer works this way.

## Key Points

- No connection setup or teardown; the first packet can go immediately.
- Every packet carries the **full destination address**; routers look it up in their **forwarding table** per packet.
- Routers keep **no per-flow state** → simple, scalable, robust.
- If a link or router fails, later packets are simply routed around it.
- Packets can arrive **out of order**, be **duplicated** or be **lost**; reliability is left to end hosts (TCP).
- Delay varies per packet (different paths and queues).

## Example

```mermaid
flowchart LR
    A[Source] --> R1((R1))
    R1 -->|"P1, P3"| R2((R2))
    R1 -->|"P2"| R3((R3))
    R2 --> R4((R4))
    R3 --> R4
    R4 --> B[Destination]
```
P2 takes a different route, so it can arrive after P3; TCP at the destination puts them back in order.

## Interview Questions

> [!question]- What is datagram switching?
> Connectionless packet switching where each packet carries the full destination address and is routed independently, with no path set up in advance.

> [!question]- Why can datagram packets arrive out of order?
> Each packet is routed independently, so packets may take different paths with different delays, or be queued differently at the same router.

> [!question]- Advantages of the datagram approach?
> No setup delay, no per-connection state in routers, and resilience: if a router fails, packets are routed around it without re-establishing anything.

---
[[cn-085-packet-switching|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-087-virtual-circuit-packet-switching|Next →]]
