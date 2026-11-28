---
course: Computer Networks
module: 10
module_name: "Switching Techniques"
order: 93
title: "FAQs - Switching"
difficulty: Core
tags: [cn, cn-module-10]
status: todo
---
# FAQs - Switching

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 10: Switching Techniques</span>

> [!abstract] Concept
> A rapid-fire revision of the most common switching interview questions, pulling together circuit, message and packet switching, datagrams, virtual circuits and MPLS.

## Key Points

- Circuit = reserve first, then stream. Message = store whole, forward whole. Packet = chop, store and forward pieces.
- Datagram = connectionless, independent routing. Virtual circuit = connection-oriented, label per hop.
- Packet switching delay for N packets over k links: (N + k − 1) × L/R.
- Message switching delay over k links: k × L/R.
- Circuit switching delay: setup + L/R (+ propagation).
- The Internet is datagram packet switched; MPLS adds virtual-circuit-style label switching in ISP cores.

## Interview Questions

> [!question]- Is the Internet circuit switched or packet switched?
> Packet switched, using datagram forwarding at the IP layer. Telephone calls over the Internet (VoIP) also travel as packets.

> [!question]- Which switching technique is used by the telephone network?
> Traditionally circuit switching (PSTN). Modern carrier networks carry voice over packet networks.

> [!question]- Why do packets in a datagram network need sequence numbers?
> Because packets can take different paths and arrive out of order, duplicated or not at all. Sequence numbers (in TCP) let the receiver reorder data and detect loss.

> [!question]- Is a virtual circuit the same as a circuit?
> No. A virtual circuit fixes the path and keeps order, but packets share link bandwidth with other traffic. A real circuit reserves the bandwidth exclusively.

> [!question]- Why is packet switching better for bursty traffic?
> Bandwidth is shared on demand, so capacity left idle by one user is used by others, which supports many more users than reserving fixed circuits.

> [!question]- What is store-and-forward delay?
> The time a node waits to receive a complete packet (or message) before it can start forwarding it, which is L/R per hop for a unit of L bits on a link of rate R.

> [!question]- What is the difference between a switch and a router in this context?
> A layer-2 switch forwards frames within a LAN using MAC addresses; a router forwards packets between networks using IP addresses (or labels in MPLS). Both are switching nodes in the general sense.

> [!question]- Where is MPLS used?
> Inside ISP and enterprise WAN cores for traffic engineering, VPNs and QoS, by switching on labels instead of doing an IP lookup at every hop.

---
[[cn-092-comparisons-between-all-3|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-094-why-network-security|Next →]]
