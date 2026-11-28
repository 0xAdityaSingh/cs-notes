---
course: Computer Networks
module: 6
module_name: "Network Layer: Routing"
order: 46
title: "Routing Tables Basics"
difficulty: Basic
tags: [cn, cn-module-6]
status: todo
---
# Routing Tables Basics

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 6: Network Layer: Routing</span>

> [!abstract] Concept
> A **routing table** is the list a router (or any host) uses to decide where to send a packet. Each entry maps a **destination network prefix** to a **next hop** and an **outgoing interface**, with a **metric** and the **source** of the route. When several entries match a destination, the router picks the **most specific** one: **longest prefix match**.

## Key Points

- Typical fields: destination prefix (network/mask), next hop (gateway), outgoing interface, metric, administrative distance, route source (connected, static, OSPF...).
- **Directly connected** routes appear automatically for each configured interface.
- **Default route** `0.0.0.0/0` matches everything; it's used when nothing more specific matches (the "gateway of last resort").
- **Longest prefix match:** among all matching entries, choose the one with the longest mask (most specific).
- If two sources offer the same prefix, the lower **administrative distance** wins (connected 0, static 1, eBGP 20, OSPF 110, RIP 120); within one protocol, the lower **metric** wins.
- View it with `ip route` / `route -n` (Linux), `netstat -rn` (macOS), `show ip route` (Cisco).

## Example

Routing table:

| Prefix | Next hop |
|---|---|
| `10.1.2.0/24` | R3 |
| `10.1.0.0/16` | R2 |
| `10.0.0.0/8` | R1 |
| `0.0.0.0/0` | ISP (default route) |

Longest prefix match for some destinations:

| Destination | Longest matching prefix | Sent to |
|---|---|---|
| `10.1.2.7` | `10.1.2.0/24` | R3 |
| `10.1.9.9` | `10.1.0.0/16` | R2 |
| `10.200.0.1` | `10.0.0.0/8` | R1 |
| `8.8.8.8` | `0.0.0.0/0` | ISP (default route) |

`10.1.2.7` matches all four entries, but `/24` is the longest, so it goes to R3.

## Interview Questions

> [!question]- What is longest prefix match?
> When a destination address matches several routing-table entries, the router chooses the entry with the longest subnet mask, because it is the most specific route to that destination.

> [!question]- What is a default route?
> The route 0.0.0.0/0 (or ::/0 in IPv6), which matches every destination. It is used when no more specific route matches, typically pointing towards the ISP or upstream router.

> [!question]- If OSPF and RIP both offer a route to the same prefix, which is used?
> The one with the lower administrative distance: OSPF (110) beats RIP (120). Metrics are only compared between routes from the same protocol.

---
[[cn-045-router-vs-forwarding|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-047-static-routing|Next →]]
