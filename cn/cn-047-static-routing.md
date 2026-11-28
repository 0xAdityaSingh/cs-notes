---
course: Computer Networks
module: 6
module_name: "Network Layer: Routing"
order: 47
title: "Static Routing"
difficulty: Basic
tags: [cn, cn-module-6]
status: todo
---
# Static Routing

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 6: Network Layer: Routing</span>

> [!abstract] Concept
> **Static routing** means an administrator **manually configures** routes on each router. Routes don't change unless someone edits them, and routers don't exchange any routing information. It's simple, predictable and uses no bandwidth or CPU for protocols, but it **doesn't adapt** to failures and doesn't scale to large networks.

## Key Points

- Configured by hand: `ip route 192.168.2.0 255.255.255.0 10.0.0.2` (Cisco), `ip route add 192.168.2.0/24 via 10.0.0.2` (Linux).
- **Pros:** no protocol overhead, predictable paths, secure (nothing advertised), full control.
- **Cons:** manual work grows with network size, no automatic failover, easy to misconfigure.
- Common uses: small networks, **stub networks** (one way out), default routes towards an ISP, specific overrides.
- **Floating static route:** a static route with a higher administrative distance used only as a backup when the dynamic route disappears.
- Administrative distance of static routes is 1 (more trusted than any dynamic protocol).

## Example

```mermaid
flowchart LR
    LAN1["LAN 192.168.1.0/24"] --- R1[R1]
    R1 ---|"10.0.0.0/30"| R2[R2]
    R2 --- LAN2["LAN 192.168.2.0/24"]
```

```bash
# On R1: reach LAN2 via R2
ip route add 192.168.2.0/24 via 10.0.0.2
# On R2: reach LAN1 via R1
ip route add 192.168.1.0/24 via 10.0.0.1
```
Both directions need a route, or replies can't get back.

## Interview Questions

> [!question]- What is static routing and when is it appropriate?
> Routes entered manually by an administrator. It suits small or stable networks, stub networks with a single exit, default routes to an ISP and cases needing strict control or security.

> [!question]- What is a floating static route?
> A static route configured with a higher administrative distance than the dynamic route to the same prefix, so it is only installed if the dynamic route is lost, acting as a backup.

> [!question]- What are the disadvantages of static routing?
> It doesn't react to link failures or topology changes, requires manual updates on every router, and becomes error-prone and unmanageable as the network grows.

---
[[cn-046-routing-tables-basics|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-048-dynamic-routing|Next →]]
