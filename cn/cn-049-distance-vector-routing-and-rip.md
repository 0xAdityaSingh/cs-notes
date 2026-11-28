---
course: Computer Networks
module: 6
module_name: "Network Layer: Routing"
order: 49
title: "Distance Vector Routing and RIP"
difficulty: Core
tags: [cn, cn-module-6]
status: todo
---
# Distance Vector Routing and RIP

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 6: Network Layer: Routing</span>

> [!abstract] Concept
> In **distance vector routing**, each router knows only the **cost to its direct neighbours**. Periodically it sends its whole **distance vector** (its best known cost to every destination) to its neighbours. Each router updates its table with the **Bellman-Ford** rule: the best route to X is the minimum, over neighbours N, of `cost(me, N) + N's distance to X`. **RIP** (Routing Information Protocol) is the classic distance vector protocol.

## Key Points

- Bellman-Ford: `D(x, y) = min over neighbours v of { c(x, v) + D(v, y) }`.
- Routers know only next hop and distance, never the full topology ("routing by rumour").
- **RIP:** metric = **hop count**, maximum **15** (16 = unreachable), updates every **30 s** via UDP port **520**.
- RIPv1 is classful (no subnet masks); RIPv2 carries masks (classless), supports authentication and uses multicast 224.0.0.9.
- Simple and light, but **slow to converge** and prone to **count-to-infinity** loops (see the next topic).
- Good news (a cheaper path) spreads fast; bad news (a failed link) spreads slowly.

## Example

```mermaid
flowchart LR
    A((A)) ---|1| B((B))
    A ---|4| C((C))
    B ---|2| C
    C ---|1| D((D))
```

A's distance vector after each round of exchanges (every router updates at the same time):

| Round | to A | to B | to C | to D |
|---|---|---|---|---|
| 0 | 0 | 1 | 4 | ∞ |
| 1 | 0 | 1 | 3 | 5 |
| 2 | 0 | 1 | 3 | 4 |

- **Round 0:** A only knows its direct links.
- **Round 1:** A learns D through C (4 + 1 = 5), and a cheaper C through B (1 + 2 = 3).
- **Round 2:** B now advertises D at 3, so A's route to D drops to 1 + 3 = 4 (A → B → C → D). After this nothing changes, so the network has converged.

## Interview Questions

> [!question]- How does distance vector routing work?
> Each router keeps a table of the best known distance to every destination and periodically sends it to its neighbours. On receiving a neighbour's vector, it recomputes each distance as the minimum of (link cost to that neighbour + neighbour's distance), using the Bellman-Ford equation.

> [!question]- What metric and limits does RIP use?
> Hop count, with a maximum of 15 hops; 16 means unreachable. It sends full updates every 30 seconds over UDP port 520.

> [!question]- Why is RIP not used in large networks?
> The 15-hop limit restricts network size, convergence is slow, periodic full-table updates waste bandwidth, and hop count ignores link bandwidth and delay, so it may pick slow paths.

---
[[cn-048-dynamic-routing|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-050-routing-loop-and-prevention|Next →]]
