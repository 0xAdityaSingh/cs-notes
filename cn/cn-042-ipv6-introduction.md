---
course: Computer Networks
module: 5
module_name: "Network Layer: IP Addressing"
order: 42
title: "IPv6 Introduction"
difficulty: Basic
tags: [cn, cn-module-5]
status: todo
---
# IPv6 Introduction

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 5: Network Layer: IP Addressing</span>

> [!abstract] Concept
> **IPv6** is the successor to IPv4, created mainly because IPv4 ran out of addresses. Its addresses are **128 bits** long (about 3.4 × 10³⁸ addresses), written as eight groups of four hex digits. It also simplifies the header, drops broadcast, and builds in autoconfiguration.

## Key Points

- Format: `2001:0db8:0000:0000:0000:ff00:0042:8329` → shortened `2001:db8::ff00:42:8329` (drop leading zeros; replace **one** run of zero groups with `::`).
- Typical split: **/64** network prefix + 64-bit **interface ID**.
- Address types: **global unicast** (`2000::/3`), **link-local** (`fe80::/10`, always present), **unique local** (`fc00::/7`, like private), **multicast** (`ff00::/8`), loopback `::1`.
- **No broadcast**, **no NAT needed** (every device can have a global address).
- **SLAAC:** hosts build their own address from the router's prefix (DHCPv6 is optional).
- **NDP** (Neighbor Discovery, ICMPv6) replaces ARP.

## Example

| | IPv4 | IPv6 |
|---|---|---|
| Address size | 32 bits | 128 bits |
| Notation | Dotted decimal | Hex groups with `:` |
| Header | 20–60 bytes, variable | 40 bytes, fixed |
| Broadcast | Yes | No (multicast) |
| Address config | Manual / DHCP | SLAAC / DHCPv6 |
| IP → MAC resolution | ARP | NDP (ICMPv6) |
| Fragmentation | Routers and hosts | Source host only |

## Interview Questions

> [!question]- Why was IPv6 introduced?
> Mainly because IPv4's 32-bit address space was exhausted. IPv6's 128-bit space removes the need for NAT, and it also brings a simpler header and autoconfiguration.

> [!question]- Shorten 2001:0db8:0000:0000:0000:ff00:0042:8329.
> 2001:db8::ff00:42:8329: remove leading zeros in each group and replace the longest run of all-zero groups with :: (only once).

> [!question]- What replaces ARP in IPv6?
> Neighbor Discovery Protocol (NDP), which uses ICMPv6 Neighbor Solicitation and Advertisement messages.

---
[[cn-041-cidr-classless-addressing|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-043-ipv6-datagram|Next →]]
