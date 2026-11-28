---
course: Computer Networks
module: 6
module_name: "Network Layer: Routing"
order: 50
title: "Routing Loop and Prevention"
difficulty: Core
tags: [cn, cn-module-6]
status: todo
---
# Routing Loop and Prevention

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 6: Network Layer: Routing</span>

> [!abstract] Concept
> Distance vector routers trust what neighbours tell them without knowing the topology, so when a link fails they can keep believing in a route that actually loops back through themselves. Two routers then bounce packets between each other while their advertised costs slowly climb, the **count-to-infinity** problem. Several mechanisms **prevent or limit** these **routing loops**.

## Key Points

- **Count to infinity:** after a failure, routers keep increasing each other's cost by 1 per exchange until reaching "infinity" (16 in RIP).
- **Maximum metric (defining infinity):** RIP caps hop count at 16, so the counting stops eventually.
- **Split horizon:** never advertise a route back out of the interface you learned it from.
- **Poison reverse:** advertise it back, but with an infinite metric, explicitly telling the neighbour "not through me".
- **Route poisoning:** when a route fails, advertise it immediately with an infinite metric.
- **Triggered updates:** send changes immediately instead of waiting for the 30 s timer; **hold-down timers** ignore worse news about a recently failed route for a while.
- IP's **TTL** field stops individual looping packets from circulating forever.

## Example

Chain A — B — C. The link B — C fails. Without split horizon, A still advertises "C is 2 hops away from me":

```mermaid
sequenceDiagram
    participant A
    participant B
    Note over B: Link B-C fails, B's route to C = unreachable
    A->>B: I can reach C in 2 hops
    Note over B: B: then C is 3 hops via A
    B->>A: I can reach C in 3 hops
    Note over A: A: then C is 4 hops via B
    A->>B: C in 4 hops
    Note over A,B: ...counts up to 16 = unreachable (RIP)
```

With **split horizon**, A never advertises the route to C back to B (it learned it from B), so B correctly concludes C is unreachable.

## Interview Questions

> [!question]- What is the count-to-infinity problem?
> After a link failure in distance vector routing, routers keep learning the dead route from each other, each time adding 1 to the metric, so the cost rises slowly towards infinity while packets loop between them.

> [!question]- Split horizon vs poison reverse?
> Split horizon simply doesn't advertise a route back out the interface it was learned on. Poison reverse does advertise it back, but with an infinite metric, which explicitly kills any alternative path through the sender.

> [!question]- Why does RIP use 16 as infinity?
> A small maximum metric bounds count-to-infinity: the routers stop counting at 16 and declare the destination unreachable. The trade-off is that networks can be at most 15 hops wide.

---
[[cn-049-distance-vector-routing-and-rip|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-051-link-state-routing-and-ospf|Next →]]
