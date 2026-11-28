---
course: Operating Systems
module: 3
module_name: "CPU Scheduling Algorithms in Operating System"
order: 20
title: "Multilevel Feedback Queue (MLFQ) Scheduling"
difficulty: Core
tags: [os, os-module-3]
status: todo
---
# Multilevel Feedback Queue (MLFQ) Scheduling

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 3: CPU Scheduling Algorithms in Operating System</span>

> [!abstract] Concept
> **Multilevel Feedback Queue (MLFQ)** is like MLQ, but processes **move between queues** based on their behaviour. A process that uses its whole time slice (CPU-heavy) is moved **down**; a process that waits too long can be moved **up** (aging). This automatically favours short, interactive jobs without knowing burst times.

## Key Points

- New processes start in the **top** (highest-priority, smallest quantum) queue.
- Using the full quantum → **demoted** to a lower queue with a larger quantum.
- Giving up the CPU early (I/O-bound) → stays high.
- **Aging / priority boost** moves long-waiting processes up, preventing starvation.
- Defined by: number of queues, algorithm per queue, promotion/demotion rules, entry queue.
- Most flexible and general, but the **hardest to tune**.

## Example

```mermaid
flowchart TD
    N([New job]) --> Q0["Q0: Round Robin, q = 8"]
    Q0 -->|used full quantum| Q1["Q1: Round Robin, q = 16"]
    Q1 -->|used full quantum| Q2["Q2: FCFS"]
    Q2 -.->|aging / priority boost| Q0
```
A job needing 30 ms runs 8 ms in Q0, 16 ms in Q1, then the last 6 ms in Q2.

## Interview Questions

> [!question]- How does MLFQ differ from MLQ?
> In MLFQ, processes move between queues based on their observed CPU usage (and aging); in MLQ they are permanently assigned to one queue.

> [!question]- How does MLFQ approximate SJF without knowing burst times?
> Short and interactive jobs finish or block within the small top-level quantum and stay at high priority, while long CPU-bound jobs get demoted, so short jobs are effectively served first.

> [!question]- How does MLFQ prevent starvation?
> With aging or periodic priority boosts that move processes waiting in low queues back up.

---
[[os-019-multilevel-queue-mlq-scheduling|← Prev]] · [[00-os-index|Operating Systems]] · [[os-021-kernel-in-os|Next →]]
