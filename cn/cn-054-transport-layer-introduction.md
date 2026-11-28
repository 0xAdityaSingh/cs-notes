---
course: Computer Networks
module: 7
module_name: "Transport Layer"
order: 54
title: "Transport Layer Introduction"
difficulty: Basic
tags: [cn, cn-module-7]
status: todo
---
# Transport Layer Introduction

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 7: Transport Layer</span>

> [!abstract] Concept
> The **transport layer** (layer 4) provides **process-to-process** communication. The network layer (IP) only delivers packets from one **host** to another, unreliably. The transport layer adds **ports** to deliver data to the right **application**, and, depending on the protocol, **reliability**, **ordering**, **flow control** and **congestion control**. The two main protocols are **TCP** and **UDP**.

## Key Points

- **Multiplexing / demultiplexing:** many applications share one IP address; port numbers identify which process gets each segment.
- **TCP:** connection-oriented, reliable, ordered byte stream, flow and congestion control.
- **UDP:** connectionless, best-effort datagrams, minimal overhead.
- Unit of data: **segment** (TCP) or **datagram** (UDP).
- End-to-end: transport protocols run only on the hosts, not on routers in between.
- Other transport protocols: **SCTP**, and **QUIC** (reliable streams built on top of UDP, used by HTTP/3).

## Example

```mermaid
flowchart TB
    subgraph Host["Host 192.168.1.10"]
        B["Browser: port 51000"]
        M["Mail client: port 51001"]
        G["Game: port 51002"]
    end
    T["Transport layer: TCP / UDP demultiplexing by port"]
    I["Network layer: IP delivers to host 192.168.1.10"]
    I --> T
    T --> B
    T --> M
    T --> G
```

## Interview Questions

> [!question]- What is the role of the transport layer?
> It provides logical communication between processes on different hosts: multiplexing via ports, and optionally reliable, ordered delivery with flow and congestion control (TCP), or lightweight best-effort delivery (UDP).

> [!question]- Network layer vs transport layer?
> The network layer delivers packets between hosts (host-to-host, IP addresses). The transport layer delivers data between applications on those hosts (process-to-process, ports), and may add reliability.

> [!question]- What is demultiplexing?
> Delivering an incoming segment to the correct socket using header fields: the destination port for UDP, and the full 4-tuple (source IP, source port, destination IP, destination port) for TCP.

---
[[cn-053-border-gateway-protocol|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-055-port-and-sockets|Next →]]
