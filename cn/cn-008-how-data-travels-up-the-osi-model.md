---
course: Computer Networks
module: 2
module_name: "Network Models"
order: 8
title: "How Data Travels Up the OSI Model"
difficulty: Core
tags: [cn, cn-module-2]
status: todo
---
# How Data Travels Up the OSI Model

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 2: Network Models</span>

> [!abstract] Concept
> When data arrives, the receiver passes it **up the stack**. Each layer reads and **removes its own header**, checks it, and hands the remaining payload to the right protocol above, using fields like the EtherType, IP protocol number and port number to decide where it goes. This is **decapsulation**.

## Key Points

- **Physical:** converts signals back into bits and hands a stream of bits to the NIC.
- **Data Link:** checks the **destination MAC** and the **FCS (CRC)**; drops bad frames; reads **EtherType** (e.g. 0x0800 = IPv4).
- **Network:** checks the **destination IP** and header checksum; reassembles fragments; reads the **protocol** field (6 = TCP, 17 = UDP).
- **Transport:** uses the **destination port** to find the socket; TCP reorders, acknowledges and removes duplicates.
- **Upper layers:** decrypt (TLS), decode the format, and deliver the message to the application (e.g. the HTTP request to the web server).
- Each layer only trusts and reads **its own header**; the rest is opaque payload.

## Example

```mermaid
flowchart BT
    W["Signals on the wire"] --> L1["Physical: bits"]
    L1 --> L2["Data Link: check MAC + CRC, strip Ethernet header (EtherType 0x0800)"]
    L2 --> L3["Network: check dest IP, strip IP header (protocol 6 = TCP)"]
    L3 --> L4["Transport: port 443 selects the socket, TCP reorders and ACKs"]
    L4 --> L5["Session / Presentation: TLS decrypts"]
    L5 --> L7["Application: web server reads the HTTP request"]
```

## Interview Questions

> [!question]- How does each layer know which protocol above should receive the data?
> Through demultiplexing fields in its header: EtherType at the link layer, the protocol number in the IP header, and the destination port at the transport layer.

> [!question]- What happens if a frame fails its CRC check?
> The data link layer discards it silently. Higher layers (e.g. TCP) detect the loss and retransmit if reliability is needed.

> [!question]- What does a host do with a frame whose destination MAC isn't its own?
> Normally the NIC drops it (unless it's broadcast, a subscribed multicast, or the NIC is in promiscuous mode).

---
[[cn-007-osi-model|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-009-tcp-ip-model|Next →]]
