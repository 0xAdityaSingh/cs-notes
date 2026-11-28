---
course: Computer Networks
module: 6
module_name: "Network Layer: Routing"
order: 51
title: "Link State Routing and OSPF"
difficulty: Core
tags: [cn, cn-module-6]
status: todo
---
# Link State Routing and OSPF

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 6: Network Layer: Routing</span>

> [!abstract] Concept
> In **link state routing**, every router learns the **entire topology**. Each router floods **link state advertisements (LSAs)** describing its own links and their costs to all other routers. Everyone builds the same **link state database** (a map of the network) and independently runs **Dijkstra's shortest path first (SPF)** algorithm to compute the best path to every destination. **OSPF** (Open Shortest Path First) is the main link state protocol.

## Key Points

- Steps: discover neighbours (**Hello** packets) → flood LSAs → build the **LSDB** → run **Dijkstra** → install routes.
- Fast convergence and no count-to-infinity: everyone has the full map.
- **OSPF:** metric = **cost**, usually reference bandwidth / interface bandwidth (default 100 Mbps / bandwidth).
- OSPF runs directly over IP (protocol number **89**), uses multicast 224.0.0.5 / 224.0.0.6, sends updates only on changes (plus a 30-minute refresh).
- **Areas:** large OSPF networks are split into areas connected to **backbone area 0**, limiting flooding and SPF work.
- On multi-access networks a **DR** (designated router) and **BDR** reduce the number of adjacencies.
- Cost: more memory and CPU than distance vector (whole map + Dijkstra).

## Example

```mermaid
flowchart LR
    A((A)) ---|2| B((B))
    A ---|5| C((C))
    B ---|1| C
    B ---|4| D((D))
    C ---|1| D
    D ---|3| E((E))
    C ---|6| E
```

Dijkstra from A. Routers are finalised in the order A (0), B (2), C (3), D (4), E (7).

| Destination | Cost | Shortest path |
|---|---|---|
| B | 2 | A → B |
| C | 3 | A → B → C |
| D | 4 | A → B → C → D |
| E | 7 | A → B → C → D → E |

Note that the direct link A — C (cost 5) is not used: A → B → C costs only 3.

## Interview Questions

> [!question]- How does link state routing work?
> Each router floods information about its directly connected links to all routers. Every router then has an identical map of the network (the link state database) and runs Dijkstra's algorithm on it to compute shortest paths to every destination.

> [!question]- Why does OSPF use areas?
> To scale: flooding and SPF calculations are contained within an area, so a change in one area doesn't force every router in the network to recompute. All areas connect through backbone area 0.

> [!question]- OSPF vs RIP?
> OSPF is link state, uses bandwidth-based cost, converges quickly, has no hop limit, supports areas and sends updates only on change. RIP is distance vector, uses hop count (max 15), converges slowly and sends its full table every 30 seconds.

---
[[cn-050-routing-loop-and-prevention|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-052-hybrid-routing-and-eigrp|Next →]]
