---
course: Computer Networks
module: 7
module_name: "Transport Layer"
order: 59
title: "TCP-III: Congestion Control and Connection Closing"
difficulty: Core
tags: [cn, cn-module-7]
status: todo
---
# TCP-III: Congestion Control and Connection Closing

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 7: Transport Layer</span>

> [!abstract] Concept
> **Congestion control** protects the **network** (flow control protects the receiver). The sender keeps a **congestion window (cwnd)** and may only have `min(cwnd, rwnd)` bytes unacknowledged. It probes for bandwidth by growing cwnd and **cuts it back when it detects loss**, treating loss as a sign of congestion. When the conversation ends, TCP closes each direction separately with **FIN** segments.

## Key Points

- **Slow start:** cwnd starts at 1 MSS (10 in modern Linux) and **doubles every RTT** until it reaches **ssthresh**.
- **Congestion avoidance (AIMD):** above ssthresh, cwnd grows by **1 MSS per RTT** (additive increase).
- **Timeout:** ssthresh = cwnd / 2, cwnd = 1, back to slow start.
- **3 duplicate ACKs:** **Tahoe** resets cwnd to 1; **Reno** halves cwnd (ssthresh = cwnd / 2, cwnd = ssthresh) and stays in congestion avoidance (**fast recovery**).
- Modern algorithms: **CUBIC** (Linux default) and **BBR** (models bandwidth and RTT instead of reacting to loss).
- Closing: **FIN → ACK, FIN → ACK** (four-way). The side that closes first waits in **TIME_WAIT** for 2 × MSL so late segments die out and its final ACK can be resent.
- A **RST** aborts a connection immediately.

## Example

Initial ssthresh = 8 segments; three duplicate ACKs arrive in round 7 when cwnd = 11.

![[chart-93e3adda.svg]]

| Round | Reno cwnd | Tahoe cwnd |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 4 | 4 |
| 4 | 8 | 8 |
| 5 | 9 | 9 |
| 6 | 10 | 10 |
| 7 | 11 | 11 |
| 8 | 5 | 1 |
| 9 | 6 | 2 |
| 10 | 7 | 4 |
| 11 | 8 | 5 |
| 12 | 9 | 6 |
| 13 | 10 | 7 |
| 14 | 11 | 8 |

After the loss, ssthresh becomes half of 11, rounded down: 5. Reno continues from 5 and grows linearly; Tahoe restarts slow start from 1 up to the new ssthresh.

Connection close:

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: FIN
    S->>C: ACK
    Note over S: Server may still send remaining data
    S->>C: FIN
    C->>S: ACK
    Note over C: TIME_WAIT for 2 x MSL, then closed
```

## Interview Questions

> [!question]- Explain slow start and congestion avoidance.
> In slow start, cwnd begins small and doubles every RTT (exponential growth) to find available bandwidth quickly. Once cwnd reaches ssthresh, congestion avoidance grows it by one segment per RTT (linear growth). On loss, ssthresh is set to half the window and cwnd is reduced.

> [!question]- TCP Tahoe vs Reno?
> On three duplicate ACKs, Tahoe sets cwnd to 1 and re-enters slow start. Reno uses fast recovery: it halves cwnd (cwnd = ssthresh = cwnd / 2) and continues in congestion avoidance. Both reset cwnd to 1 on a timeout.

> [!question]- Why does TCP have a TIME_WAIT state?
> The side that closes first waits for 2 × MSL so it can retransmit the final ACK if the other side's FIN is resent, and so delayed segments from the old connection expire before the same 4-tuple can be reused.

---
[[cn-058-tcp-ii-reliability-flow-control-and-sliding-window|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-060-when-to-choose-tcp-udp|Next →]]
