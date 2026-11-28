---
course: Computer Networks
module: 10
module_name: "Switching Techniques"
order: 84
title: "Circuit Switching"
difficulty: Basic
tags: [cn, cn-module-10]
status: todo
---
# Circuit Switching

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 10: Switching Techniques</span>

> [!abstract] Concept
> In **circuit switching**, a **dedicated end-to-end path** (circuit) is established between sender and receiver **before** any data flows, and its bandwidth is reserved for the whole session. Data then flows at a constant rate with no per-hop processing, and the circuit is released at the end. It's how the classic telephone network (PSTN) works.

## Key Points

- Three phases: **connection setup → data transfer → teardown**.
- Resources are divided with **FDM** (frequency slots) or **TDM** (time slots).
- Guaranteed bandwidth and **constant, predictable delay**: good for real-time voice.
- **Wasteful** for bursty data: reserved capacity sits idle during silences.
- Setup time adds delay before the first bit; if no circuit is free, the call is **blocked**.
- No headers needed on each unit once the path exists; no store-and-forward.

## Example

12,000-bit message, 1 Mbps links, path **source → R1 → R2 → destination** (3 links), propagation ignored, circuit setup **10 ms**, packets of 3,000 bits.

![[gantt-e8ff2701.svg]]

Total = setup 10 ms + transmission 12 ms = **22 ms**. Once the circuit exists, bits flow straight through every link with no per-hop storage.

## Interview Questions

> [!question]- What are the phases of circuit switching?
> Circuit establishment (reserve a path and resources), data transfer over the dedicated circuit, and circuit disconnect (release the resources).

> [!question]- Why is circuit switching inefficient for data traffic?
> Data is bursty. The reserved bandwidth stays allocated during idle periods, so link capacity is wasted that other users could have used.

> [!question]- What is the advantage of circuit switching?
> Guaranteed bandwidth and constant, low delay with no queuing at intermediate nodes, which suits continuous real-time traffic like voice.

---
[[cn-083-fundamental-switching-techniques|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-085-packet-switching|Next →]]
