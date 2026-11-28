---
course: Computer Networks
module: 10
module_name: "Switching Techniques"
order: 85
title: "Packet Switching"
difficulty: Basic
tags: [cn, cn-module-10]
status: todo
---
# Packet Switching

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 10: Switching Techniques</span>

> [!abstract] Concept
> In **packet switching**, data is split into small **packets**, each carrying a header with addressing information. Packets are **stored and forwarded** hop by hop, and links are **shared on demand** among all users (statistical multiplexing). There's no reserved path, so capacity isn't wasted, but packets can face **queuing delay** and **loss** when links are busy.

## Key Points

- **Store-and-forward:** a router must receive a whole packet before sending it on.
- **Pipelining:** while packet 2 crosses link 1, packet 1 is already on link 2, so multiple hops overlap.
- End-to-end delay for N packets over k links (no propagation/queueing): **(N + k − 1) × L/R**.
- **Statistical multiplexing:** bandwidth goes to whoever has data → supports far more users than circuit switching.
- Downsides: variable delay (jitter), possible loss when buffers overflow, header overhead.
- Two approaches: **datagram** (IP) and **virtual circuit** (ATM, Frame Relay, MPLS).

## Example

12,000-bit message, 1 Mbps links, path **source → R1 → R2 → destination** (3 links), propagation ignored, circuit setup **10 ms**, packets of 3,000 bits.

![[gantt-687f408d.svg]]

Each packet takes 3 ms per link. Delay = (N + k − 1) × t = (4 + 3 − 1) × 3 = **18 ms**, faster than message switching (36 ms) because the hops overlap.

## Interview Questions

> [!question]- What is statistical multiplexing?
> Sharing link capacity on demand: packets from many flows share the link and each gets bandwidth only when it has data, instead of fixed reserved slots.

> [!question]- Why is packet switching faster than message switching over several hops?
> Smaller packets allow pipelining: while one packet is being forwarded on the next link, the following packet is already being sent on the previous link.

> [!question]- What is the end-to-end delay for N packets of L bits over k links of rate R (ignoring propagation and queueing)?
> (N + k − 1) × L/R.

---
[[cn-084-circuit-switching|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-086-datagram-packet-switching|Next →]]
