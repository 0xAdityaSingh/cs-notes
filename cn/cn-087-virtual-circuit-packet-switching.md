---
course: Computer Networks
module: 10
module_name: "Switching Techniques"
order: 87
title: "Virtual Circuit Packet Switching"
difficulty: Core
tags: [cn, cn-module-10]
status: todo
---
# Virtual Circuit Packet Switching

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 10: Switching Techniques</span>

> [!abstract] Concept
> **Virtual circuit (VC) packet switching** is **connection-oriented**: a **logical path** is set up before data is sent, and every router along it records an entry for the connection. Packets then carry only a short **VC identifier (VCI)** instead of the full address, follow the **same path**, and arrive **in order**. Examples: X.25, Frame Relay, ATM, and the idea behind MPLS.

## Key Points

- Three phases like circuit switching: **setup → data transfer → teardown**, but links are still **shared** (not reserved bit-for-bit).
- Each router keeps a **VC table**: incoming (port, VCI) → outgoing (port, VCI); VCIs are swapped hop by hop.
- Packets arrive **in order**; forwarding is a fast table lookup on a small label.
- Resources (buffers, bandwidth) can be reserved at setup → **QoS** guarantees.
- Routers hold **per-connection state**; a router failure breaks every VC through it.
- Setup delay before the first packet; still store-and-forward per packet.

## Example

| Router | Incoming port | Incoming VCI | Outgoing port | Outgoing VCI |
|---|---|---|---|---|
| R1 | 1 | 12 | 2 | 22 |
| R2 | 1 | 22 | 3 | 18 |
| R3 | 2 | 18 | 1 | 7 |

A packet enters R1 labelled 12 and leaves R3 labelled 7; each router only swaps the label and forwards.

## Interview Questions

> [!question]- How does a virtual circuit differ from a datagram network?
> A virtual circuit sets up a path first and every packet follows it using a short VC identifier, arriving in order. In a datagram network each packet carries the full address and is routed independently, with no setup.

> [!question]- Why do VC identifiers change at every hop?
> VCIs only need to be unique per link, so each router maps the incoming VCI to a new outgoing VCI. This avoids needing globally unique identifiers.

> [!question]- What is the main disadvantage of virtual circuits?
> Routers must keep per-connection state, there's setup delay, and a router or link failure breaks every virtual circuit passing through it.

---
[[cn-086-datagram-packet-switching|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-088-mpls|Next →]]
