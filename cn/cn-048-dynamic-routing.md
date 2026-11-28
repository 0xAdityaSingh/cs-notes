---
course: Computer Networks
module: 6
module_name: "Network Layer: Routing"
order: 48
title: "Dynamic Routing"
difficulty: Core
tags: [cn, cn-module-6]
status: todo
---
# Dynamic Routing

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 6: Network Layer: Routing</span>

> [!abstract] Concept
> **Dynamic routing** lets routers **discover routes automatically** by exchanging information with each other using **routing protocols**. When a link fails or a new network appears, routers update their tables and **converge** on new paths without human intervention.

## Key Points

- Protocol families: **distance vector** (RIP), **link state** (OSPF, IS-IS), **hybrid / advanced distance vector** (EIGRP), **path vector** (BGP).
- **IGPs** (interior gateway protocols) run inside one organisation (an autonomous system): RIP, OSPF, IS-IS, EIGRP.
- **EGP**: BGP runs between autonomous systems, i.e. it routes the Internet.
- **Convergence time:** how long until all routers agree after a change; faster is better.
- Costs: CPU, memory and bandwidth for protocol messages; more complex to secure and troubleshoot.
- Metrics differ: hop count (RIP), cost based on bandwidth (OSPF), composite bandwidth + delay (EIGRP), path attributes and policy (BGP).

## Example

| | Static | Dynamic |
|---|---|---|
| Configuration | Manual | Automatic via protocol |
| Adapts to failures | No | Yes |
| Overhead | None | CPU, memory, bandwidth |
| Scalability | Poor | Good |
| Predictability / control | High | Lower (protocol decides) |
| Typical use | Small / stub networks | Enterprise, ISP, Internet |

## Interview Questions

> [!question]- What is dynamic routing?
> Routing where routers automatically learn and maintain routes by exchanging information through routing protocols, adapting to topology changes without manual configuration.

> [!question]- What is convergence?
> The state where all routers have consistent, up-to-date routing information after a change. Convergence time is how long it takes to reach that state; during it, loops or black holes can occur.

> [!question]- Distance vector vs link state, in one line each?
> Distance vector: each router shares its whole table (distances) with its neighbours and trusts their view. Link state: each router floods information about its own links to everyone, builds a full map and runs Dijkstra itself.

---
[[cn-047-static-routing|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-049-distance-vector-routing-and-rip|Next →]]
