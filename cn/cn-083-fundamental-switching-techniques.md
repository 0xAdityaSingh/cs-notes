---
course: Computer Networks
module: 10
module_name: "Switching Techniques"
order: 83
title: "Fundamental Switching Techniques"
difficulty: Basic
tags: [cn, cn-module-10]
status: todo
---
# Fundamental Switching Techniques

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 10: Switching Techniques</span>

> [!abstract] Concept
> The three fundamental switching techniques differ in **when resources are reserved** and **what unit is forwarded**. **Circuit switching** reserves a dedicated path before sending. **Message switching** sends the **entire message** hop by hop, storing it fully at each node. **Packet switching** splits data into **packets** that are stored and forwarded individually, sharing links with other traffic.

## Key Points

- **Circuit switching:** setup → data transfer → teardown; bandwidth reserved even when idle.
- **Message switching:** no setup; whole message is **stored and forwarded**; needs big buffers; large delays.
- **Packet switching:** data broken into packets; **statistical multiplexing** of links; pipelining across hops.
- Packet switching has two flavours: **datagram** (each packet routed independently) and **virtual circuit** (path set up, packets follow it).
- Store-and-forward applies to message and packet switching, not to circuit switching.

## Example

```mermaid
flowchart TD
    S[Switching techniques] --> C[Circuit switching]
    S --> M[Message switching]
    S --> P[Packet switching]
    P --> DG[Datagram]
    P --> VC[Virtual circuit]
```

## Interview Questions

> [!question]- Which switching techniques use store-and-forward?
> Message switching and packet switching. Circuit switching sends data straight through the reserved path without storing it at intermediate nodes.

> [!question]- What are the two types of packet switching?
> Datagram (connectionless, each packet routed independently) and virtual circuit (connection-oriented, a logical path is set up and all packets follow it).

> [!question]- Which technique reserves resources in advance?
> Circuit switching (and, to a lesser extent, virtual circuits, which may reserve buffers or bandwidth at setup).

---
[[cn-082-what-is-switching-and-why|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-084-circuit-switching|Next →]]
