---
course: Computer Networks
module: 6
module_name: "Network Layer: Routing"
order: 45
title: "Router vs Forwarding"
difficulty: Basic
tags: [cn, cn-module-6]
status: todo
---
# Router vs Forwarding

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 6: Network Layer: Routing</span>

> [!abstract] Concept
> A router does two different jobs. **Routing** is the **control plane**: building the routing table by working out the best paths, either configured by hand or learned from routing protocols. **Forwarding** is the **data plane**: for each arriving packet, looking up its destination in the (already built) table and pushing it out of the right interface. Routing happens occasionally and is "slow thinking"; forwarding happens per packet, in nanoseconds, often in hardware.

## Key Points

- **Routing (control plane):** runs protocols (OSPF, BGP, RIP), computes paths, fills the **RIB** (routing information base).
- **Forwarding (data plane):** per-packet lookup in the **FIB** (forwarding information base) using **longest prefix match**, then sends the packet out.
- Forwarding also decrements the **TTL**, recomputes the IPv4 header checksum and rewrites the layer-2 header for the next hop.
- Forwarding is done in ASICs / TCAM on fast routers; routing runs on the router's CPU.
- **SDN** separates them physically: a central controller computes routes and programs the switches' forwarding tables (e.g. OpenFlow).
- A router with a correct table but a broken forwarding path (or vice versa) shows how the two planes fail independently.

## Example

```mermaid
flowchart LR
    subgraph CP[Control plane: routing]
        P[Routing protocols: OSPF, BGP, static] --> RIB[(Routing table / RIB)]
    end
    subgraph DP[Data plane: forwarding]
        IN[Packet arrives] --> L{"FIB lookup: longest prefix match"}
        L --> OUT[Send out interface, TTL - 1]
    end
    RIB -->|install best routes| FIB[(Forwarding table / FIB)]
    FIB --> L
```

## Interview Questions

> [!question]- What is the difference between routing and forwarding?
> Routing is the control-plane process of determining paths and building the routing table, using static configuration or routing protocols. Forwarding is the data-plane action of taking each incoming packet, looking up its destination in the forwarding table and sending it out the correct interface.

> [!question]- What are the control plane and data plane?
> The control plane makes decisions about where traffic should go (routing protocols, building the RIB). The data plane actually moves packets according to those decisions (FIB lookups and transmission), usually in specialised hardware.

> [!question]- What does a router change in a packet when forwarding it?
> It decrements the IP TTL (dropping the packet if it reaches 0), updates the IPv4 header checksum, and replaces the layer-2 frame header with new source and destination MAC addresses for the next hop. The source and destination IP addresses stay the same (unless NAT is involved).

---
[[cn-044-ipv6-over-ipv4|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-046-routing-tables-basics|Next →]]
