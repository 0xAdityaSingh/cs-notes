---
course: Computer Networks
module: 10
module_name: "Switching Techniques"
order: 92
title: "Comparisons between all 3"
difficulty: Core
tags: [cn, cn-module-10]
status: todo
---
# Comparisons between all 3

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 10: Switching Techniques</span>

> [!abstract] Concept
> Comparing the three techniques side by side shows the trade-off between **guarantees** and **efficiency**. Circuit switching gives guaranteed, constant service but wastes capacity. Message switching needs no setup but has huge per-hop delays. Packet switching shares capacity efficiently and pipelines across hops, at the cost of variable delay and possible loss.

## Key Points

- Setup: circuit **yes**; message **no**; packet **no** (datagram) / **yes** (virtual circuit).
- Store-and-forward: circuit **no**; message and packet **yes**.
- Unit sent: bit stream / whole message / small packets.
- Delay: circuit lowest after setup; packet low with pipelining; message highest.
- Bandwidth use: circuit wasteful for bursty data; message and packet efficient.
- With the shared example: circuit 22 ms, packet 18 ms, message 36 ms.

## Example

| | Circuit switching | Message switching | Packet switching |
|---|---|---|---|
| Path setup | Required | None | None (datagram) / required (VC) |
| Dedicated path | Yes | No | No |
| Unit of transfer | Continuous stream | Whole message | Packets |
| Store-and-forward | No | Yes | Yes |
| Buffer needed at nodes | None | Very large | Small |
| Bandwidth usage | Wasteful when idle | Efficient | Efficient |
| Delay | Setup, then constant | High (full message per hop) | Low, variable |
| In-order delivery | Yes | Yes | Not guaranteed (datagram) |
| Example | Telephone network | Early telegraph / email relays | Internet (IP) |
| Shared example total | 22 ms | 36 ms | 18 ms |

12,000-bit message, 1 Mbps links, path **source → R1 → R2 → destination** (3 links), propagation ignored, circuit setup **10 ms**, packets of 3,000 bits.

## Interview Questions

> [!question]- Rank the three techniques by end-to-end delay for a large message over many hops.
> Usually circuit switching is lowest once set up (or close to packet switching including setup), packet switching is next thanks to pipelining, and message switching is highest because every hop waits for the full message.

> [!question]- Which techniques need buffers at intermediate nodes?
> Message switching (large buffers for whole messages) and packet switching (small buffers for packets). Circuit switching needs none.

> [!question]- Which technique wastes bandwidth and why?
> Circuit switching, because the reserved capacity can't be used by anyone else even when the connection is idle.

---
[[cn-091-why-packet-switching-became-backbone-of-internet|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-093-faqs-switching|Next →]]
