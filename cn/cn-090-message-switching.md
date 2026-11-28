---
course: Computer Networks
module: 10
module_name: "Switching Techniques"
order: 90
title: "Message Switching"
difficulty: Basic
tags: [cn, cn-module-10]
status: todo
---
# Message Switching

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 10: Switching Techniques</span>

> [!abstract] Concept
> In **message switching**, the **entire message** is sent as one unit. Each intermediate node **stores the whole message**, checks it, and then forwards it to the next node when the link is free. There's no setup and no reserved path. It was used in early telegraph and email-relay systems, but its huge per-hop delays and buffer needs made it obsolete for general networking.

## Key Points

- Store-and-forward at message granularity; no connection setup.
- Each node needs storage for **whole messages** (possibly very large, often on disk).
- Delay per hop = full message transmission time → no pipelining across hops.
- A long message blocks a link for a long time, delaying short messages behind it.
- Allows priority handling and delivery when the destination is temporarily unavailable.
- Packet switching is essentially message switching with the message chopped into small pieces.

## Example

12,000-bit message, 1 Mbps links, path **source → R1 → R2 → destination** (3 links), propagation ignored, circuit setup **10 ms**, packets of 3,000 bits.

![[gantt-e2b9453e.svg]]

Each link must carry the full message before the next link can start: 3 × 12 ms = **36 ms**, double packet switching's 18 ms.

## Interview Questions

> [!question]- What is message switching?
> A store-and-forward technique where each node receives an entire message, stores it, and forwards it as a whole to the next node, with no dedicated path.

> [!question]- Why was message switching replaced by packet switching?
> Whole-message storage needs large buffers, long messages monopolise links, and there's no pipelining, so end-to-end delay grows with message size times the number of hops.

> [!question]- What is the delay for a message of L bits over k links of rate R (no propagation)?
> k × L/R, since each hop must receive the complete message before forwarding it.

---
[[cn-089-circuit-switching-vs-virtual-packet-switching|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-091-why-packet-switching-became-backbone-of-internet|Next →]]
