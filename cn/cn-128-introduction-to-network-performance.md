---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 128
title: "Introduction to Network Performance"
difficulty: Basic
tags: [cn, cn-module-14]
status: todo
---
# Introduction to Network Performance

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> **Network performance** describes how fast, how reliably and how consistently data moves between two endpoints. A network can have huge bandwidth and still feel slow because of high latency, packet loss or queueing. Performance work means **measuring** the right metrics, finding the **bottleneck**, and fixing that rather than guessing.

## Key Points

- Core metrics: **bandwidth**, **throughput**, **latency (RTT)**, **jitter**, **packet loss**.
- User-facing symptoms: slow page loads, buffering video, laggy calls and games, timeouts.
- End-to-end throughput is limited by the **slowest link** (bottleneck) and by protocol limits such as the TCP window.
- Latency matters more than bandwidth for small transfers (web pages, API calls); bandwidth matters for bulk transfers.
- Main levers: caching and CDNs, compression, fewer round trips (HTTP/2, TLS 1.3, QUIC), right-sized buffers, QoS, load balancing, rate limiting.
- Measure first: `ping`, `traceroute` / `mtr`, `iperf3`, browser dev tools, server-side metrics.

## Example

```mermaid
flowchart LR
    U[Users notice slowness] --> M["Measure: RTT, throughput, loss, jitter"]
    M --> B{Where is the bottleneck?}
    B -->|Distance / round trips| L[Cut round trips, CDN, connection reuse]
    B -->|Link capacity| C[More bandwidth, compression]
    B -->|Queues / congestion| Q[AQM, QoS, rate limiting]
    B -->|Server overload| S[Load balancing, scaling, caching]
```

## Interview Questions

> [!question]- What are the main metrics for network performance?
> Bandwidth (capacity), throughput (actual delivered rate), latency or RTT (delay), jitter (variation in delay) and packet loss rate.

> [!question]- Why can a high-bandwidth connection still feel slow?
> If latency is high or there are many round trips, small transfers like page loads are dominated by waiting time, not data volume. Loss and queueing delay also cut effective throughput.

> [!question]- How would you start debugging a slow network path?
> Measure before changing anything: ping for RTT and loss, traceroute or mtr to find where delay or loss appears, iperf3 for throughput, and application timings (DNS, connect, TLS, TTFB) to see which phase is slow.

---
[[cn-127-packet-flow-opening-a-website-over-wi-fi|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-129-metrics-deep-dive|Next →]]
