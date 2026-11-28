---
course: Computer Networks
module: 4
module_name: "Network Topologies and VLANs"
order: 26
title: "Network Topologies and VLANs Introduction"
difficulty: Basic
tags: [cn, cn-module-4]
status: todo
---
# Network Topologies and VLANs Introduction

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 4: Network Topologies and VLANs</span>

> [!abstract] Concept
> A network's **topology** is the shape of its connections. The **physical** topology is how cables and devices are actually wired; the **logical** topology is how data actually flows between them. On top of that, **VLANs** let one physical switched network be split into several separate logical networks.

## Key Points

- Physical topology: bus, star, ring, mesh, tree, hybrid.
- Logical topology: how frames travel (broadcast vs token passing), independent of the wiring.
- Topology affects **cost**, **fault tolerance**, **performance** and **ease of troubleshooting**.
- Modern LANs are physically a **star** (devices → switch) and logically a switched network.
- **Switches** forward frames inside a LAN; **routers** connect different networks.
- **VLANs** split one switch (or many) into isolated broadcast domains without new hardware.

## Example

```mermaid
flowchart LR
    T[Topology] --> P[Physical: how it's wired]
    T --> L[Logical: how data flows]
    P --> P1[Bus / Star / Ring / Mesh / Tree / Hybrid]
    L --> L1[Broadcast / Token passing / Switched]
    T --> V[VLANs: logical segments on shared switches]
```

## Interview Questions

> [!question]- What is a network topology?
> The arrangement of devices and links in a network: physically (the cabling layout) and logically (the path data takes).

> [!question]- Physical vs logical topology?
> Physical topology is the actual layout of cables and devices; logical topology is how data flows between nodes. A network can be physically a star but logically a bus (e.g. a hub-based Ethernet).

> [!question]- Why do topology choices matter?
> They determine cost (amount of cabling and ports), reliability (single points of failure), performance (collisions, bottlenecks) and how easy it is to add devices and find faults.

---
[[cn-025-spanning-tree-protocol-stp|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-027-physical-topologies|Next →]]
