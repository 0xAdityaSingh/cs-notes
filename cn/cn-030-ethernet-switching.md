---
course: Computer Networks
module: 4
module_name: "Network Topologies and VLANs"
order: 30
title: "Ethernet Switching"
difficulty: Core
tags: [cn, cn-module-4]
status: todo
---
# Ethernet Switching

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 4: Network Topologies and VLANs</span>

> [!abstract] Concept
> An **Ethernet switch** forwards frames between devices in a LAN using **MAC addresses**. It **learns** which MAC address lives on which port by looking at the **source** address of incoming frames, and stores this in its **MAC address table (CAM table)**. Each switch port is its own **collision domain**.

## Key Points

- **Learn:** record `source MAC → incoming port`.
- **Forward:** destination MAC known → send out that one port only.
- **Flood:** destination unknown, broadcast (`FF:FF:FF:FF:FF:FF`) or multicast → send out all ports except the incoming one.
- **Filter:** destination is on the same port it arrived from → drop.
- Entries **age out** (typically 300 s) so moved devices are re-learned.
- Forwarding modes: **store-and-forward** (checks the FCS), **cut-through** (forwards after reading the destination, lower latency), **fragment-free**.
- Switches break up collision domains but **not broadcast domains** (VLANs or routers do that).

## Example

```mermaid
sequenceDiagram
    participant A as PC A (port 1)
    participant SW as Switch
    participant B as PC B (port 3)
    A->>SW: frame src=A dst=B
    SW->>SW: learn A → port 1, B unknown
    SW-->>B: flood out all other ports
    B->>SW: reply src=B dst=A
    SW->>SW: learn B → port 3, A known
    SW->>A: forward out port 1 only
```

## Interview Questions

> [!question]- How does a switch build its MAC address table?
> It reads the source MAC address of every incoming frame and records which port it arrived on, refreshing the entry's age each time.

> [!question]- What does a switch do with a frame for an unknown destination MAC?
> It floods the frame out of every port except the one it arrived on (unknown unicast flooding), then learns the destination's port when it replies.

> [!question]- Store-and-forward vs cut-through switching?
> Store-and-forward receives the whole frame and checks its FCS before forwarding (drops corrupt frames, more latency). Cut-through starts forwarding once the destination MAC is read (lower latency, but forwards corrupt frames).

---
[[cn-029-logical-topologies|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-031-virtual-lans|Next →]]
