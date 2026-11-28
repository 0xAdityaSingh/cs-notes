---
course: Computer Networks
module: 13
module_name: "Wireless Networking"
order: 124
title: "How Wi-Fi avoids Collisions"
difficulty: Core
tags: [cn, cn-module-13]
status: todo
---
# How Wi-Fi avoids Collisions

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 13: Wireless Networking</span>

> [!abstract] Concept
> Wi-Fi uses **CSMA/CA (Carrier Sense Multiple Access with Collision Avoidance)**. Since a radio can't detect collisions while transmitting, it tries to **avoid** them: listen first, wait a fixed gap (**DIFS**) plus a **random backoff**, then send, and expect an **ACK** after a short gap (**SIFS**). No ACK means assume a collision and retry with a larger backoff window. **RTS/CTS** handles the **hidden node** problem.

## Key Points

- **Carrier sense:** physical (energy on the channel) and virtual (**NAV**, a timer set from the Duration field of overheard frames).
- **Backoff:** a random number of slots from the contention window; the countdown pauses while the medium is busy.
- **Binary exponential backoff:** the contention window doubles after each failed attempt (up to a maximum).
- **SIFS < DIFS**, so an ACK always gets the medium before any new transmission.
- **Hidden node:** A and C both reach the AP but can't hear each other, so their frames collide at the AP.
- **RTS/CTS:** the sender asks (RTS), the AP grants (CTS); everyone hearing the CTS stays silent for the stated duration.
- Wi-Fi 6 adds **OFDMA** scheduling by the AP, reducing contention. More in [[cn-021-medium-access-and-csma|Medium Access and CSMA]].

## Example

One successful transmission (durations not to scale):

![[gantt-7d28964d.svg]]

Hidden-node fix with RTS/CTS:

```mermaid
sequenceDiagram
    participant A as Station A
    participant AP as Access point
    participant C as Station C (can't hear A)
    A->>AP: RTS (duration)
    AP->>A: CTS (duration)
    AP-->>C: CTS overheard, C sets NAV and stays silent
    A->>AP: DATA
    AP->>A: ACK
```

## Interview Questions

> [!question]- How does CSMA/CA differ from CSMA/CD?
> CSMA/CD (wired Ethernet) transmits and detects collisions while sending, then backs off. CSMA/CA (Wi-Fi) tries to avoid collisions beforehand with inter-frame spaces, random backoff and optional RTS/CTS, and infers collisions from missing ACKs.

> [!question]- What is the hidden node problem and how does RTS/CTS solve it?
> Two stations can both reach the AP but can't hear each other, so carrier sense fails and their frames collide at the AP. With RTS/CTS the AP's CTS is heard by every station in its range, so hidden stations defer for the announced duration.

> [!question]- Why is SIFS shorter than DIFS?
> So that the response frames of an ongoing exchange (ACK, CTS) get priority over stations waiting to start a new transmission, keeping the exchange atomic.

---
[[cn-123-why-wi-fi-speed-drops-in-real-life|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-125-wi-fi-frame-types|Next →]]
