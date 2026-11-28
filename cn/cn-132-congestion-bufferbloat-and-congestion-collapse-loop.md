---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 132
title: "Congestion, Bufferbloat, and Congestion Collapse Loop"
difficulty: Pro
tags: [cn, cn-module-14]
status: todo
---
# Congestion, Bufferbloat, and Congestion Collapse Loop

<span class="badge pro">Pro</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> **Congestion** happens when traffic arriving at a link exceeds what it can send, so router queues fill up. **Bufferbloat** is when those queues are **too large**: instead of dropping packets early (which tells TCP to slow down), the router holds them, adding hundreds of milliseconds of delay. In the worst case, retransmissions add even more traffic and the network enters **congestion collapse**: links are busy but almost no useful data gets through.

## Key Points

- Signs of congestion: rising RTT, packet loss, falling throughput.
- **Bufferbloat:** large FIFO buffers + loss-based TCP → queues stay full → latency spikes under load (e.g. calls lag while someone uploads).
- Queueing delay of a full buffer = buffer size / link rate.
- **Congestion collapse:** timeouts → retransmits → more load → more drops (seen on the 1986 Internet).
- Fixes: TCP congestion control (AIMD, slow start; BBR models bandwidth and RTT), **Active Queue Management** (RED, **CoDel**, **FQ-CoDel**), **ECN** marking instead of dropping, right-sized buffers.

## Example

**Bufferbloat numbers:** a home router with a 1 MB buffer on a 10 Mbps uplink. When the buffer is full, every packet waits 8 × 10⁶ bits / 10⁷ bps = **800 ms** before it's even sent.

```mermaid
flowchart LR
    A[Too much traffic] --> B[Queues fill]
    B --> C[Delay rises, packets dropped]
    C --> D[Senders time out]
    D --> E[Retransmissions]
    E -->|"adds more load"| A
```

## Interview Questions

> [!question]- What is bufferbloat?
> Excessive buffering in network devices. Oversized queues absorb packets instead of dropping them, so TCP doesn't slow down and latency under load grows to hundreds of milliseconds or more.

> [!question]- What is congestion collapse?
> A state where the network is saturated with retransmissions and duplicate traffic, so links are fully busy but useful throughput drops close to zero. TCP congestion control was introduced to prevent it.

> [!question]- How do AQM algorithms like CoDel help?
> They watch how long packets sit in the queue and drop (or ECN-mark) packets early when delay stays high, signalling senders to slow down before the buffer fills, which keeps latency low.

---
[[cn-131-latency-sources-delay-and-ttfb|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-133-qos-traffic-shaping-and-policing|Next →]]
