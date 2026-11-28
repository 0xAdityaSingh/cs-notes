---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 129
title: "Metrics Deep Dive"
difficulty: Core
tags: [cn, cn-module-14]
status: todo
---
# Metrics Deep Dive

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> Each performance metric answers a different question. **Bandwidth** is how much the link *could* carry. **Throughput** is how much it actually carries. **Goodput** is the useful application data delivered. **Latency** is how long one bit takes to arrive, **RTT** is the round trip, **jitter** is how much latency varies, and **packet loss** is the fraction of packets that never arrive.

## Key Points

- **Bandwidth:** maximum capacity of a link, in bits per second (e.g. 1 Gbps).
- **Throughput:** measured delivery rate; always at most the bottleneck bandwidth.
- **Goodput:** throughput minus headers, retransmissions and protocol overhead.
- **Latency / RTT:** one-way delay vs round-trip time; `ping` reports RTT.
- **Jitter:** variation in delay between packets; hurts voice, video and gaming more than average latency does.
- **Packet loss:** causes retransmissions (TCP slows down) or glitches (UDP media).
- Use **percentiles** (p50, p95, p99), not just averages: the tail is what users feel.

## Example

| Metric | Unit | Question it answers | Typical tool |
|---|---|---|---|
| Bandwidth | bps | How big is the pipe? | Link spec |
| Throughput | bps | How much is flowing now? | `iperf3` |
| Goodput | bps | How much useful data arrives? | App metrics |
| Latency / RTT | ms | How long does a trip take? | `ping` |
| Jitter | ms | How steady is the delay? | `ping`, VoIP stats |
| Packet loss | % | How many packets vanish? | `ping`, `mtr` |

## Interview Questions

> [!question]- Difference between bandwidth and throughput?
> Bandwidth is the maximum capacity of a link; throughput is the rate actually achieved, which is reduced by the bottleneck link, congestion, loss, protocol limits and overhead.

> [!question]- What is jitter and why does it matter?
> Jitter is the variation in packet delay. Real-time audio and video need packets at a steady pace; high jitter forces bigger playout buffers (more delay) or causes glitches.

> [!question]- Why report p99 latency instead of the average?
> Averages hide outliers. A small fraction of very slow requests can dominate user experience, especially when one page load makes many requests, so tail percentiles show the real worst-case behaviour.

---
[[cn-128-introduction-to-network-performance|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-130-data-transfer-and-bottlenecks-bdp|Next →]]
