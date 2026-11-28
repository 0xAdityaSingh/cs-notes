---
course: Computer Networks
module: 2
module_name: "Network Models"
order: 11
title: "Encapsulation and Decapsulation"
difficulty: Core
tags: [cn, cn-module-2]
status: todo
---
# Encapsulation and Decapsulation

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 2: Network Models</span>

> [!abstract] Concept
> **Encapsulation** is what happens on the way **down** the stack: each layer wraps the data from above with its own **header** (and the link layer also adds a **trailer**). **Decapsulation** is the reverse on the way **up** at the receiver: each layer strips its header and passes the payload upward. The result at each layer is called a **PDU** (protocol data unit).

## Key Points

- Application data → **segment** (+ TCP/UDP header) → **packet** (+ IP header) → **frame** (+ Ethernet header and FCS trailer) → **bits**.
- Headers carry each layer's control info: ports, IP addresses, MAC addresses, sequence numbers.
- Routers decapsulate up to Layer 3 and re-encapsulate a **new frame** for the next link: MAC addresses change at every hop, IP addresses don't (without NAT).
- Switches look only at the Layer 2 header.
- Overhead: on Ethernet, TCP/IPv4 adds at least 20 + 20 bytes inside a 1500-byte MTU, plus 18 bytes of Ethernet header and trailer.

## Example

![[layers-3097693f.svg]]

Read bottom-up for encapsulation at the sender, top-down for decapsulation at the receiver.

## Interview Questions

> [!question]- What is encapsulation?
> The process where each layer adds its own header (and sometimes a trailer) to the data received from the layer above before passing it down.

> [!question]- What are the PDUs at each TCP/IP layer?
> Application: message/data; Transport: segment (TCP) or datagram (UDP); Network: packet; Link: frame; Physical: bits.

> [!question]- Which addresses change as a packet crosses routers?
> The source and destination MAC addresses (a new frame per link). The IP addresses stay the same end to end, unless NAT rewrites them.

---
[[cn-010-osi-vs-tcp-ip|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-012-physical-layer|Next →]]
