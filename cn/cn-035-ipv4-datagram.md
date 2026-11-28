---
course: Computer Networks
module: 5
module_name: "Network Layer: IP Addressing"
order: 35
title: "IPv4 Datagram"
difficulty: Core
tags: [cn, cn-module-5]
status: todo
---
# IPv4 Datagram

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 5: Network Layer: IP Addressing</span>

> [!abstract] Concept
> An **IPv4 datagram** is a **header** followed by the **payload** (e.g. a TCP segment). The header is **20 bytes** minimum and up to **60 bytes** with options. Its fields tell routers where the packet goes, how long it may live, how to reassemble fragments and which protocol is inside.

## Key Points

- **Version** (4) and **IHL** (header length in 32-bit words: 5–15 → 20–60 bytes).
- **Total Length** (16 bits): header + data, max **65,535** bytes.
- **Identification, Flags (DF, MF), Fragment Offset** (in 8-byte units): used for fragmentation and reassembly.
- **TTL:** decremented by every router; at 0 the packet is dropped and an ICMP Time Exceeded is sent (this is how `traceroute` works).
- **Protocol:** what the payload is: 1 = ICMP, 6 = TCP, 17 = UDP.
- **Header Checksum** (header only, recomputed at every hop because TTL changes), **Source** and **Destination** addresses, **Options**.
- **DSCP/ECN** (formerly Type of Service): QoS marking and congestion signalling.

## Example

| Field | Bits | Purpose |
|---|---|---|
| Version | 4 | Always 4 |
| IHL | 4 | Header length in 4-byte words |
| DSCP / ECN | 8 | QoS class, congestion notification |
| Total Length | 16 | Whole datagram size in bytes |
| Identification | 16 | Groups fragments of one datagram |
| Flags | 3 | Reserved, DF (don't fragment), MF (more fragments) |
| Fragment Offset | 13 | Position of this fragment, in 8-byte units |
| TTL | 8 | Hop limit |
| Protocol | 8 | 1 ICMP, 6 TCP, 17 UDP |
| Header Checksum | 16 | Error check on the header |
| Source / Destination IP | 32 + 32 | Addresses |
| Options + padding | 0–320 | Rarely used |

**Fragmentation example:** a 4,000-byte datagram (20 header + 3,980 data) over a 1,500-byte MTU link: each fragment can carry 1,480 data bytes (a multiple of 8). Fragments carry 1,480 + 1,480 + 1,020 data bytes, with offsets **0, 185, 370** and MF = 1, 1, 0.

## Interview Questions

> [!question]- What is the minimum and maximum size of an IPv4 header?
> 20 bytes minimum (IHL = 5) and 60 bytes maximum (IHL = 15) when options are present.

> [!question]- Why is the TTL field needed?
> To stop packets looping forever when routing is broken: each router decrements it and drops the packet at zero, sending an ICMP Time Exceeded message back.

> [!question]- Why is the IPv4 header checksum recomputed at every hop?
> Because routers change header fields, at minimum decrementing the TTL, so the checksum over the header must be updated each time.

---
[[cn-034-ipv4-introduction|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-036-ip-addressing-modes|Next →]]
