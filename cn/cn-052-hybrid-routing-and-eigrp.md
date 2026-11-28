---
course: Computer Networks
module: 6
module_name: "Network Layer: Routing"
order: 52
title: "Hybrid Routing and EIGRP"
difficulty: Pro
tags: [cn, cn-module-6]
status: todo
---
# Hybrid Routing and EIGRP

<span class="badge pro">Pro</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 6: Network Layer: Routing</span>

> [!abstract] Concept
> **Hybrid (advanced distance vector) routing** combines ideas from both families: routers still learn routes from neighbours like distance vector, but they keep extra topology information, send **only incremental updates**, and use a smarter algorithm to avoid loops and converge fast. **EIGRP** (Enhanced Interior Gateway Routing Protocol, originally Cisco-proprietary) is the standard example.

## Key Points

- EIGRP uses the **DUAL** (Diffusing Update Algorithm) to guarantee loop-free paths and fast convergence.
- Keeps three tables: **neighbour table**, **topology table** (all routes learned from neighbours) and **routing table** (best routes).
- **Successor:** the best next hop. **Feasible successor:** a pre-computed loop-free backup, used instantly if the successor fails.
- **Feasibility condition:** a neighbour's reported distance must be less than our current best distance, which guarantees the backup isn't a loop through us.
- Composite metric: by default **bandwidth + delay** (load and reliability can be added).
- Partial, bounded updates sent only on change; Hellos for neighbour liveness; runs over IP protocol **88**.
- Administrative distance 90 (internal), lower than OSPF's 110.

## Example

```mermaid
flowchart LR
    R1((R1)) -->|"successor: best path"| R2((R2)) --> DEST[Destination network]
    R1 -.->|"feasible successor: backup, already loop-free"| R3((R3)) --> DEST
```
If the R1 → R2 link fails, R1 switches to R3 immediately, without recomputing or querying neighbours, because R3 already passed the feasibility condition.

## Interview Questions

> [!question]- Why is EIGRP called a hybrid routing protocol?
> It learns routes from neighbours like a distance vector protocol, but keeps a topology table, sends only partial triggered updates and uses DUAL to stay loop-free and converge quickly, which are traits closer to link state protocols.

> [!question]- What are a successor and a feasible successor?
> The successor is the neighbour on the current best path to a destination. A feasible successor is a backup neighbour whose reported distance is lower than the current best distance, guaranteeing it's loop-free, so it can take over instantly if the successor fails.

> [!question]- What metric does EIGRP use?
> A composite metric based by default on the minimum bandwidth along the path and the cumulative delay; load and reliability can optionally be included.

---
[[cn-051-link-state-routing-and-ospf|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-053-border-gateway-protocol|Next →]]
