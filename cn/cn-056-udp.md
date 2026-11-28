---
course: Computer Networks
module: 7
module_name: "Transport Layer"
order: 56
title: "UDP"
difficulty: Basic
tags: [cn, cn-module-7]
status: todo
---
# UDP

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 7: Transport Layer</span>

> [!abstract] Concept
> **UDP (User Datagram Protocol)** is a **connectionless**, **best-effort** transport protocol. It adds only ports and a checksum on top of IP: no handshake, no acknowledgements, no retransmission, no ordering, no flow or congestion control. That makes it **fast and lightweight**, ideal when speed matters more than perfect delivery, or when the application handles reliability itself.

## Key Points

- Header is only **8 bytes**: source port, destination port, length, checksum.
- No connection setup: the first datagram carries data immediately.
- **Message-oriented:** each `send` is one datagram; boundaries are preserved (unlike TCP's byte stream).
- Datagrams may be **lost, duplicated or reordered**.
- Supports **broadcast and multicast**; TCP doesn't.
- Used by DNS, DHCP, VoIP, video calls, online games, streaming, SNMP, NTP, and QUIC / HTTP/3.

## Example

![[layers-49f3bc16.svg]]

## Interview Questions

> [!question]- What is UDP and when would you use it?
> A connectionless, unreliable transport protocol with minimal overhead. It's used when low latency matters more than guaranteed delivery (voice, video, games), for simple request-response (DNS), for broadcast/multicast, or when the application implements its own reliability (QUIC).

> [!question]- What fields are in the UDP header?
> Four 16-bit fields, 8 bytes total: source port, destination port, length and checksum.

> [!question]- Why is DNS usually over UDP?
> DNS queries and responses are small and fit in one datagram, so avoiding TCP's handshake halves the latency. If a reply is too large or for zone transfers, DNS falls back to TCP.

---
[[cn-055-port-and-sockets|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-057-tcp-i-connection-setup-and-numbering|Next →]]
