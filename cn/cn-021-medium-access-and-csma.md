---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 21
title: "Medium Access and CSMA"
difficulty: Core
tags: [cn, cn-module-3]
status: todo
---
# Medium Access and CSMA

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> When many stations share one channel (a hub, coax bus or Wi-Fi), they need rules for **who transmits when**: this is **medium access control**. **CSMA (Carrier Sense Multiple Access)** means "listen before you talk". **CSMA/CD** (classic Ethernet) also detects collisions while sending and backs off. **CSMA/CA** (Wi-Fi) tries to **avoid** collisions, because a wireless radio can't hear a collision while transmitting.

## Key Points

- **ALOHA:** send any time (pure: 18.4% max efficiency) or at slot starts (slotted: 36.8%).
- **1-persistent / non-persistent / p-persistent CSMA:** what to do when the channel is busy.
- **CSMA/CD:** sense → transmit → if a collision is detected, send a jam signal, then wait a random **binary exponential backoff** (k × slot time, k random in 0 … 2ⁿ − 1).
- CSMA/CD rule: frame transmission time ≥ **2 × propagation delay**, so the sender is still sending when a collision echoes back → **minimum frame size** (64 bytes in Ethernet).
- **CSMA/CA:** wait DIFS + random backoff, transmit, wait for an **ACK**; optional **RTS/CTS** handles hidden terminals.
- Switched full-duplex Ethernet has no shared medium, so CSMA/CD is effectively unused today.

## Example

**Minimum frame size:** 10 Mbps Ethernet, 2500 m max length plus repeaters → round-trip slot time = **51.2 µs**.
Minimum frame = 10,000,000 × 51.2 × 10⁻⁶ = **512 bits = 64 bytes**.

```mermaid
flowchart TD
    A[Frame ready] --> B{Channel idle?}
    B -->|No| B
    B -->|Yes| C[Transmit and listen]
    C --> D{Collision detected?}
    D -->|No| E[Success]
    D -->|Yes| F[Send jam signal]
    F --> G["Wait random backoff: k × slot time, k in 0 … 2^n − 1"]
    G --> B
```

## Interview Questions

> [!question]- CSMA/CD vs CSMA/CA?
> CSMA/CD (wired Ethernet) detects collisions during transmission and retransmits after a random backoff. CSMA/CA (Wi-Fi) tries to avoid collisions with random backoff before sending and ACKs (and optionally RTS/CTS), because wireless stations can't detect collisions while transmitting.

> [!question]- Why does Ethernet have a minimum frame size?
> So a sender is still transmitting when a collision from the far end of the cable propagates back, letting it detect the collision. The frame's transmission time must be at least twice the propagation delay; for 10 Mbps Ethernet that's 512 bits (64 bytes).

> [!question]- What is binary exponential backoff?
> After the nth collision, a station waits k slot times where k is random in 0 … 2ⁿ − 1 (capped at 1023), doubling the range each time to reduce repeated collisions.

---
[[cn-020-error-detection|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-022-address-resolution-protocol|Next →]]
