---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 131
title: "Latency Sources, Delay, and TTFB"
difficulty: Core
tags: [cn, cn-module-14]
status: todo
---
# Latency Sources, Delay, and TTFB

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> **Latency** is the sum of several delays at every hop: **processing** (inspecting the packet), **queueing** (waiting in a buffer), **transmission** (pushing the bits onto the link) and **propagation** (the signal travelling the distance). For web requests, **Time To First Byte (TTFB)** adds DNS, TCP and TLS setup plus server think time.

## Key Points

- **Transmission delay** = packet size / link bandwidth.
- **Propagation delay** = distance / signal speed (~2 × 10⁸ m/s in fibre, about 5 µs per km).
- **Queueing delay**: varies with load; the main cause of jitter.
- **Processing delay**: usually microseconds in modern routers.
- **TTFB** = DNS + TCP handshake + TLS handshake + request travel + server processing + first response byte travel.
- Cut TTFB with: DNS caching, connection reuse / keep-alive, TLS 1.3 or QUIC (fewer round trips), CDN edges close to users, faster backends.

## Example

**Per-hop delays:** a 1,500-byte packet on a 10 Mbps link over 2,000 km of fibre.
- Transmission: 12,000 bits / 10⁷ bps = **1.2 ms** (only 12 µs at 1 Gbps)
- Propagation: 2,000 km / (2 × 10⁸ m/s) = **10 ms**

**TTFB** for an HTTPS request with a 30 ms RTT (DNS 20 ms, TLS 1.3, server 50 ms):

![[gantt-62a6589c.svg]]

TTFB ≈ **160 ms**, of which only 50 ms is the server.

## Interview Questions

> [!question]- What are the four components of packet delay?
> Processing delay, queueing delay, transmission delay (size / bandwidth) and propagation delay (distance / signal speed).

> [!question]- Difference between transmission and propagation delay?
> Transmission delay is the time to push all bits of the packet onto the link and depends on packet size and bandwidth. Propagation delay is the time for a bit to travel the link and depends on distance and medium, not on bandwidth.

> [!question]- What is TTFB and how would you reduce it?
> Time To First Byte: the time from sending a request until the first byte of the response arrives, including DNS, TCP, TLS, network travel and server processing. Reduce it with DNS caching, connection reuse, TLS 1.3 or QUIC, a CDN close to users, and faster server-side work.

---
[[cn-130-data-transfer-and-bottlenecks-bdp|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-132-congestion-bufferbloat-and-congestion-collapse-loop|Next →]]
