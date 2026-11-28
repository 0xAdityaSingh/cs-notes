---
course: Computer Networks
module: 10
module_name: "Switching Techniques"
order: 89
title: "Circuit Switching vs. Virtual Packet Switching"
difficulty: Core
tags: [cn, cn-module-10]
status: todo
---
# Circuit Switching vs. Virtual Packet Switching

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 10: Switching Techniques</span>

> [!abstract] Concept
> **Circuit switching** and **virtual circuit packet switching** both set up a path before sending, and both keep data in order. The difference is in **resource use**: a circuit **reserves bandwidth exclusively** for the whole call, while a virtual circuit only fixes the **route**; its packets still **share** links with other traffic and are stored and forwarded.

## Key Points

- Both: setup phase, fixed path, in-order delivery, teardown.
- Circuit: dedicated bandwidth, no queuing, constant delay; idle capacity is wasted.
- Virtual circuit: shared links (statistical multiplexing), per-packet store-and-forward, variable delay.
- Circuit carries a continuous bit stream; VC carries packets with a small VC identifier header.
- VC can **optionally reserve** some resources for QoS, but doesn't have to.

## Example

| | Circuit switching | Virtual circuit packet switching |
|---|---|---|
| Setup needed | Yes | Yes |
| Path | Fixed | Fixed |
| Bandwidth | Reserved exclusively | Shared on demand |
| Unit of data | Continuous bit stream | Packets with a VCI |
| Store-and-forward | No | Yes |
| Delay | Constant | Variable (queuing) |
| Idle capacity | Wasted | Used by others |
| Examples | Telephone network (PSTN) | ATM, Frame Relay, MPLS |

## Interview Questions

> [!question]- How is a virtual circuit different from a real circuit?
> A virtual circuit fixes the path but doesn't reserve the link bandwidth exclusively; its packets share links with other traffic and are stored and forwarded at each hop. A real circuit dedicates the bandwidth for the whole connection.

> [!question]- Which gives more predictable delay, and why?
> Circuit switching, because there's no queuing: the reserved capacity is always available. Virtual circuit packets can wait in router queues.

> [!question]- What do circuit switching and virtual circuits have in common?
> Both need a connection setup and teardown, use a single path for the whole session, and deliver data in order.

---
[[cn-088-mpls|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-090-message-switching|Next →]]
