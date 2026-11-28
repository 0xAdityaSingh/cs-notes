---
course: Operating Systems
module: 7
module_name: "Deadlock, Starvation, and Concurrency Bugs"
order: 64
title: "Starvation vs Deadlock vs Livelock"
difficulty: Core
tags: [os, os-module-7]
status: todo
---
# Starvation vs Deadlock vs Livelock

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 7: Deadlock, Starvation, and Concurrency Bugs</span>

> [!abstract] Concept
> **Deadlock**, **livelock** and **starvation** all mean a process isn't making progress, but for different reasons. In **deadlock** processes are **blocked** forever waiting on each other. In **livelock** they keep **running and changing state** in response to each other but get nowhere. In **starvation** a process **waits indefinitely** because others keep getting the resource first.

## Key Points

- **Deadlock:** blocked, no CPU used, cycle of waits; never resolves without intervention.
- **Livelock:** active, CPU used, no progress (e.g. two people stepping aside in a corridor in sync).
- **Starvation:** others progress; one process is perpetually overlooked (e.g. low priority, unlucky in spinlock races).
- Fix deadlock: prevent / avoid / detect + recover. Fix livelock: **randomised backoff**. Fix starvation: **aging**, fair queues.
- Every deadlock causes starvation of the processes involved, but starvation doesn't imply deadlock.

## Example

| | Deadlock | Livelock | Starvation |
|---|---|---|---|
| Process state | Blocked | Running | Waiting (ready or blocked) |
| CPU usage | None | Wasted | Others use it |
| Others progress? | No (in the cycle) | No | Yes |
| Fix | Break a Coffman condition | Random backoff | Aging / fairness |

## Interview Questions

> [!question]- Difference between deadlock and livelock?
> In deadlock, processes are blocked waiting for each other. In livelock, processes are not blocked; they keep responding to each other's actions, but no one makes progress.

> [!question]- Difference between deadlock and starvation?
> Deadlock is a circular wait where no involved process can ever proceed. Starvation is when a process waits indefinitely because others are continually favoured, while the system as a whole still makes progress.

> [!question]- How do you fix livelock?
> Introduce randomness, e.g. random backoff times before retrying, so the processes stop reacting in lockstep.

---
[[os-063-deadlock-recovery|← Prev]] · [[00-os-index|Operating Systems]] · [[os-065-priority-inversion|Next →]]
