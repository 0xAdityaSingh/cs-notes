---
course: Computer Networks
module: 5
module_name: "Network Layer: IP Addressing"
order: 41
title: "CIDR - Classless Addressing"
difficulty: Core
tags: [cn, cn-module-5]
status: todo
---
# CIDR - Classless Addressing

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 5: Network Layer: IP Addressing</span>

> [!abstract] Concept
> **CIDR (Classless Inter-Domain Routing)** replaced classful addressing in 1993. Networks can have **any prefix length** (`/0`–`/32`), written as `address/prefix`, so allocations fit actual needs. CIDR also allows **route aggregation (supernetting)**: many contiguous networks advertised as **one** route, shrinking internet routing tables.

## Key Points

- Notation: `203.0.113.0/26` → 26 network bits, 6 host bits (64 addresses, 62 usable).
- No classes: a /22 or /19 is just as valid as a /24.
- **Supernetting:** combine 2ⁿ contiguous, aligned blocks into one shorter prefix.
- **Longest prefix match:** routers choose the most specific route that matches the destination.
- Enables efficient ISP allocation and hierarchical routing.

## Example

**Aggregation:** 200.1.4.0/24, 200.1.5.0/24, 200.1.6.0/24, 200.1.7.0/24 share the first 22 bits → advertise **200.1.4.0/22** instead of four routes.

**Longest prefix match:** a router has routes `10.0.0.0/8 → A`, `10.1.0.0/16 → B` and `10.1.2.0/24 → C`. A packet for `10.1.2.9` matches all three, and goes to **C** (/24 is the longest match). A packet for `10.1.9.9` goes to **B**.

| Prefix | Mask | Addresses | Usable hosts |
|---|---|---|---|
| /22 | 255.255.252.0 | 1,024 | 1,022 |
| /24 | 255.255.255.0 | 256 | 254 |
| /26 | 255.255.255.192 | 64 | 62 |
| /28 | 255.255.255.240 | 16 | 14 |
| /30 | 255.255.255.252 | 4 | 2 |

## Interview Questions

> [!question]- What is CIDR?
> Classless Inter-Domain Routing: addressing with arbitrary prefix lengths instead of fixed classes, plus aggregation of contiguous networks into single routes.

> [!question]- What is longest prefix match?
> When several routes match a destination, the router picks the one with the longest (most specific) prefix.

> [!question]- What is supernetting?
> Combining several contiguous, aligned networks into one larger prefix (e.g. four /24s into a /22) so routers advertise one route instead of many.

---
[[cn-040-common-interview-questions|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-042-ipv6-introduction|Next →]]
