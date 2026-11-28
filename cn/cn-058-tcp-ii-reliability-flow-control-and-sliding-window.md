---
course: Computer Networks
module: 7
module_name: "Transport Layer"
order: 58
title: "TCP-II: Reliability, Flow Control and Sliding Window"
difficulty: Core
tags: [cn, cn-module-7]
status: todo
---
# TCP-II: Reliability, Flow Control and Sliding Window

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 7: Transport Layer</span>

> [!abstract] Concept
> TCP delivers a **reliable, ordered byte stream** over an unreliable network. It uses **acknowledgements**, **retransmission timers** and **checksums** for reliability, and a **sliding window** so many segments can be in flight at once. **Flow control** stops a fast sender from overwhelming a slow receiver: the receiver advertises its free buffer space as the **receive window (rwnd)**.

## Key Points

- **Cumulative ACKs:** ACK n means "I've received every byte before n".
- **Retransmission:** on a **timeout (RTO)**, computed from smoothed RTT and its variance, or on **3 duplicate ACKs** (fast retransmit).
- **SACK** (selective acknowledgement) lets the receiver report exactly which blocks arrived, so only missing ones are resent.
- **Sliding window:** the sender may have up to `min(rwnd, cwnd)` unacknowledged bytes in flight.
- **Flow control:** the receiver advertises rwnd in each ACK; **rwnd = 0** pauses the sender, which then sends **window probes**.
- Sliding-window protocols: **Go-Back-N** (resend everything from the lost segment) vs **Selective Repeat** (resend only the lost one). TCP with SACK behaves like selective repeat.
- Throughput limit: at most one window per RTT, so max throughput ≈ window / RTT.

## Example

Window of 4 segments; segment 2 is lost.

```mermaid
sequenceDiagram
    participant S as Sender
    participant R as Receiver
    S->>R: Seg 1
    S-xR: Seg 2 (lost)
    S->>R: Seg 3
    S->>R: Seg 4
    R->>S: ACK 2 (expecting seg 2)
    R->>S: ACK 2 (duplicate)
    R->>S: ACK 2 (duplicate)
    Note over S: Duplicate ACKs or timeout: retransmit
    S->>R: Seg 2 (retransmitted)
    R->>S: ACK 5 (segments 3 and 4 were buffered)
```

- **Go-Back-N** would resend segments 2, 3 and 4.
- **Selective Repeat** (TCP with SACK, and buffering at the receiver) resends only segment 2.

## Interview Questions

> [!question]- How does TCP ensure reliable delivery?
> Sequence numbers to order and detect missing data, checksums to detect corruption, acknowledgements to confirm receipt, and retransmission on timeout or triple duplicate ACK. Duplicates are discarded using sequence numbers.

> [!question]- What is TCP flow control?
> A mechanism that stops the sender overrunning the receiver's buffer: the receiver advertises its available buffer space (rwnd) in every ACK, and the sender keeps unacknowledged data within that window.

> [!question]- Go-Back-N vs Selective Repeat?
> Go-Back-N retransmits the lost segment and every segment sent after it, and the receiver discards out-of-order segments. Selective Repeat retransmits only the lost segment, and the receiver buffers out-of-order segments, which uses bandwidth better but needs more buffering and bookkeeping.

---
[[cn-057-tcp-i-connection-setup-and-numbering|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-059-tcp-iii-congestion-control-and-connection-closing|Next →]]
