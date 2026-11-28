---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 17
title: "Full duplex vs Half duplex"
difficulty: Basic
tags: [cn, cn-module-3]
status: todo
---
# Full duplex vs Half duplex

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> **Transmission mode** describes the direction data can flow on a link. **Simplex** is one-way only. **Half duplex** is both ways but **one at a time** (like a walkie-talkie). **Full duplex** is both ways **simultaneously** (like a phone call).

## Key Points

- **Simplex:** keyboard → computer, TV broadcast.
- **Half duplex:** walkie-talkies, old hub-based Ethernet, Wi-Fi on one channel; needs collision handling (CSMA/CD or CSMA/CA).
- **Full duplex:** switched Ethernet, telephone calls; no collisions on a point-to-point link; up to double the usable throughput.
- Full duplex needs separate paths (separate wire pairs, fibres or frequencies) or echo cancellation.
- A **duplex mismatch** (one side full, the other half) causes late collisions and terrible performance.

## Example

```mermaid
flowchart LR
    subgraph S[Simplex]
        A1[A] -->|one way only| B1[B]
    end
    subgraph H[Half duplex]
        A2[A] <-.->|"both ways, one at a time"| B2[B]
    end
    subgraph F[Full duplex]
        A3[A] -->|send| B3[B]
        B3 -->|send at the same time| A3
    end
```

## Interview Questions

> [!question]- Half duplex vs full duplex?
> Half duplex allows communication in both directions but only one direction at a time; full duplex allows both directions simultaneously.

> [!question]- Why don't full-duplex switched Ethernet links need CSMA/CD?
> Each direction has its own path between exactly two devices, so transmissions can't collide.

> [!question]- What is a duplex mismatch?
> When one end of a link runs full duplex and the other half duplex. The half-duplex side detects collisions (including late ones) and drops frames, causing very poor throughput.

---
[[cn-016-coaxial-cable|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-018-network-device|Next →]]
