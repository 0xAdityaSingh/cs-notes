---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 130
title: "Data Transfer and Bottlenecks, BDP"
difficulty: Pro
tags: [cn, cn-module-14]
status: todo
---
# Data Transfer and Bottlenecks, BDP

<span class="badge pro">Pro</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> Moving data takes time for two reasons: **pushing bits onto the link** (limited by bandwidth) and **waiting for them to travel** (latency). The **Bandwidth-Delay Product (BDP)** is the amount of data "in flight" that fills the pipe: `BDP = bandwidth × RTT`. A sender must be allowed to have at least a BDP of unacknowledged data outstanding, or the link sits partly idle.

## Key Points

- Transfer time ≈ `RTT-related setup + size / bottleneck bandwidth`.
- **Bottleneck:** the slowest link on the path caps end-to-end throughput.
- **BDP = bandwidth × RTT**, in bits (divide by 8 for bytes).
- TCP max throughput ≈ `window size / RTT`; a window smaller than the BDP leaves capacity unused.
- Fix for high-BDP paths (long fat networks): **TCP window scaling**, bigger socket buffers, parallel streams.
- Other bottlenecks: CPU, disk, NIC, server concurrency, not just the network.

## Example

**Transfer time:** a 1 GB file (8 × 10⁹ bits) over a 100 Mbps bottleneck takes 8 × 10⁹ / 10⁸ = **80 s**, ignoring setup.

**Bottleneck:** a path with links of 100, 10 and 50 Mbps delivers at most **10 Mbps**.

**BDP:** a 1 Gbps link with 50 ms RTT has BDP = 10⁹ × 0.05 = 5 × 10⁷ bits = **6.25 MB** in flight.

**Window limit:** with the classic 64 KB TCP window (65,535 bytes) on that path, max throughput = 65,535 × 8 / 0.05 s ≈ **10.5 Mbps**: about 1% of the link. Window scaling lets the window grow to the 6.25 MB needed.

## Interview Questions

> [!question]- What is the bandwidth-delay product?
> Bandwidth multiplied by round-trip time: the amount of data that must be in flight to keep the link fully used.

> [!question]- Why can't a TCP connection with a 64 KB window fill a 1 Gbps, 50 ms link?
> Throughput is limited to window / RTT = 65,535 × 8 / 0.05 ≈ 10.5 Mbps. The sender stops and waits for ACKs long before the pipe is full. Window scaling is needed to reach the 6.25 MB BDP.

> [!question]- How do you find the bottleneck of a path?
> End-to-end throughput can't exceed the slowest link, so measure throughput (iperf3) and per-hop behaviour (mtr) and check non-network limits too: CPU, disk, NIC and application concurrency.

---
[[cn-129-metrics-deep-dive|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-131-latency-sources-delay-and-ttfb|Next →]]
