---
course: Computer Networks
module: 1
module_name: "CN Foundations"
order: 5
title: "How data moves in packets"
difficulty: Basic
tags: [cn, cn-module-1]
status: todo
---
# How data moves in packets

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 1: CN Foundations</span>

> [!abstract] Concept
> Data isn't sent across a network as one big stream. It's split into small chunks called **packets**, each carrying a **header** (source, destination, sequence and control info) plus a piece of the **payload**. Packets travel independently through routers, may take different paths, and are **reassembled** at the destination.

## Key Points

- **Packet switching:** links are shared; each packet is forwarded hop by hop using its destination address.
- **Store-and-forward:** a router receives the whole packet, then forwards it on the next link.
- Packets can arrive **out of order**, be **delayed**, **duplicated** or **lost**; protocols like TCP fix this end to end.
- Small packets let many users share a link fairly and let a lost piece be resent without resending everything.
- Typical Ethernet payload limit (**MTU**) is **1500 bytes**; larger data is split across many packets.
- Delay per hop = processing + queuing + transmission (size / bandwidth) + propagation (distance / signal speed).

## Example

Sending a 1500-byte packet on a **100 Mbps** link over **2000 km** of fibre (signal speed ≈ 2 × 10⁸ m/s):

- Transmission delay = 1500 × 8 / 100,000,000 = **120 µs** (time to push the bits onto the wire)
- Propagation delay = 2,000,000 / 200,000,000 = **10 ms** (time for a bit to travel the distance)

```mermaid
flowchart LR
    S[Sender] -->|"P1, P2, P3"| R1[Router A]
    R1 -->|P1, P3| R2[Router B]
    R1 -->|P2| R3[Router C]
    R2 --> D[Receiver]
    R3 --> D
    D --> RE["Reassemble in order: P1 P2 P3"]
```

## Interview Questions

> [!question]- Why is data split into packets?
> So that links can be shared fairly among many users, lost data can be retransmitted in small pieces, routers can forward data with limited buffers, and packets can take different paths around failures.

> [!question]- What does a packet header contain?
> Control information such as source and destination addresses, sequence numbers, length, protocol type, TTL and error-detection fields.

> [!question]- Difference between transmission delay and propagation delay?
> Transmission delay is the time to put all the packet's bits on the link (packet size / bandwidth). Propagation delay is the time for a bit to travel from one end of the link to the other (distance / propagation speed).

---
[[cn-004-clients-servers-and-peers|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-006-why-do-we-need-layered-architecture|Next →]]
