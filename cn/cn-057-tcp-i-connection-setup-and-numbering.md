---
course: Computer Networks
module: 7
module_name: "Transport Layer"
order: 57
title: "TCP-I: Connection Setup and Numbering"
difficulty: Core
tags: [cn, cn-module-7]
status: todo
---
# TCP-I: Connection Setup and Numbering

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 7: Transport Layer</span>

> [!abstract] Concept
> **TCP** is connection-oriented: before sending data, client and server perform a **three-way handshake** to agree on starting **sequence numbers** and options. TCP numbers **every byte** it sends. The **sequence number** of a segment is the number of its first byte, and the **acknowledgement number** is the next byte the receiver expects (a **cumulative ACK**).

## Key Points

- Handshake: **SYN** (client's ISN) → **SYN-ACK** (server's ISN, ACK = client ISN + 1) → **ACK**.
- Each side picks a random **Initial Sequence Number (ISN)** to avoid confusion with old segments and to resist spoofing.
- The SYN and FIN flags each consume **one** sequence number, even though they carry no data.
- ACK number = sequence number of the next byte expected.
- Options negotiated in the SYN: **MSS** (max segment size), window scaling, SACK permitted, timestamps.
- Header is 20 bytes minimum (up to 60 with options).
- **SYN flood** attacks exhaust half-open connection slots; defended with **SYN cookies**.

## Example

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: SYN, seq = 1000
    S->>C: SYN-ACK, seq = 5000, ack = 1001
    C->>S: ACK, seq = 1001, ack = 5001
    Note over C,S: Connection established
```

The client then sends three data segments of 500 bytes each:

| Segment | Sequence number | Bytes | ACK the server sends back |
|---|---|---|---|
| 1 | 1001 | 500 | 1501 |
| 2 | 1501 | 500 | 2001 |
| 3 | 2001 | 500 | 2501 |

The SYN consumed sequence number 1000, so the first data byte is 1001.

## Interview Questions

> [!question]- Explain the TCP three-way handshake.
> The client sends SYN with its initial sequence number x. The server replies SYN-ACK with its own ISN y and ack = x + 1. The client sends ACK with ack = y + 1. Both sides now know each other's starting sequence numbers and the connection is established.

> [!question]- Why is a three-way handshake needed instead of two?
> Both directions need their sequence numbers acknowledged. Three messages let each side confirm the other's ISN and also protect against old, delayed duplicate SYNs creating bogus connections.

> [!question]- A segment has seq = 2001 and carries 500 bytes. What ACK number does the receiver send?
> 2501: the sequence number of the next byte it expects.

---
[[cn-056-udp|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-058-tcp-ii-reliability-flow-control-and-sliding-window|Next →]]
