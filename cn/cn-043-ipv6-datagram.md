---
course: Computer Networks
module: 5
module_name: "Network Layer: IP Addressing"
order: 43
title: "IPv6 Datagram"
difficulty: Core
tags: [cn, cn-module-5]
status: todo
---
# IPv6 Datagram

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 5: Network Layer: IP Addressing</span>

> [!abstract] Concept
> The **IPv6 datagram** has a **fixed 40-byte base header** with only eight fields, which makes routing faster. Optional information moves into **extension headers** chained after the base header through the **Next Header** field.

## Key Points

- Fields: **Version** (6), **Traffic Class** (QoS), **Flow Label** (identifies a flow), **Payload Length**, **Next Header**, **Hop Limit** (like TTL), **Source** and **Destination** (128 bits each).
- **No header checksum** (link and transport layers already check errors).
- **No fragmentation fields:** only the source host fragments, using a Fragment extension header; routers drop oversized packets and send ICMPv6 Packet Too Big (path MTU discovery).
- Extension headers: Hop-by-Hop Options, Routing, Fragment, Destination Options, Authentication (AH), ESP.
- Minimum link MTU is **1,280 bytes**.

## Example

| Field | Bits | IPv4 equivalent |
|---|---|---|
| Version | 4 | Version |
| Traffic Class | 8 | DSCP / ECN |
| Flow Label | 20 | (none) |
| Payload Length | 16 | Total Length (minus header) |
| Next Header | 8 | Protocol |
| Hop Limit | 8 | TTL |
| Source Address | 128 | Source (32) |
| Destination Address | 128 | Destination (32) |

```mermaid
flowchart LR
    B["IPv6 base header (Next Header = 44)"] --> F["Fragment header (Next Header = 6)"]
    F --> T[TCP segment]
```

## Interview Questions

> [!question]- How big is the IPv6 header?
> The base header is a fixed 40 bytes; optional data goes into extension headers that follow it.

> [!question]- Which IPv4 header fields were removed in IPv6?
> Header length (IHL), header checksum, and the identification/flags/fragment offset fields (fragmentation moved to an extension header), plus options (moved to extension headers).

> [!question]- Who fragments packets in IPv6?
> Only the source host. Routers never fragment; they drop packets that are too big and send an ICMPv6 Packet Too Big message so the source can adjust.

---
[[cn-042-ipv6-introduction|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-044-ipv6-over-ipv4|Next →]]
