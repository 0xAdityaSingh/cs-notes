---
course: Operating Systems
module: 3
module_name: "CPU Scheduling Algorithms in Operating System"
order: 16
title: "Highest Response Ratio Next (HRRN) Scheduling"
difficulty: Core
tags: [os, os-module-3]
status: todo
---
# Highest Response Ratio Next (HRRN) Scheduling

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 3: CPU Scheduling Algorithms in Operating System</span>

> [!abstract] Concept
> **Highest Response Ratio Next (HRRN)** is a non-preemptive algorithm that fixes SJF's starvation. For every waiting process it computes a **response ratio**, and picks the highest:
>
> `Response Ratio = (Waiting Time + Burst Time) / Burst Time`
>
> Short jobs get a high ratio quickly, but a long job's ratio keeps growing as it waits, so it eventually runs.

## Key Points

- Non-preemptive.
- Favours short jobs like SJF, but **ages** long jobs automatically.
- **No starvation.**
- Still needs burst time estimates.
- Ratio is recomputed each time the CPU becomes free.

## Example

| Process | AT | BT |
|---|---|---|
| P1 | 0 | 3 |
| P2 | 2 | 6 |
| P3 | 4 | 4 |
| P4 | 6 | 5 |
| P5 | 8 | 2 |

P1 runs 0–3, then P2 (the only one waiting) 3–9.
At t=9: P3 = (5+4)/4 = **2.25**, P4 = (3+5)/5 = 1.6, P5 = (1+2)/2 = 1.5 → **P3** runs 9–13.
At t=13: P4 = (7+5)/5 = 2.4, P5 = (5+2)/2 = **3.5** → **P5** runs 13–15, then P4 15–20.

![[gantt-b08227f0.svg]]

## Interview Questions

> [!question]- What is the response ratio formula?
> (Waiting time + Burst time) / Burst time. It's always ≥ 1, and grows as a process waits longer.

> [!question]- How does HRRN prevent starvation?
> A waiting process's ratio increases with its waiting time, so even a long job eventually has the highest ratio and gets scheduled.

> [!question]- Is HRRN preemptive?
> No. The ratio is evaluated only when the running process finishes.

---
[[os-015-shortest-remaining-time-first-srtf-scheduling|← Prev]] · [[00-os-index|Operating Systems]] · [[os-017-round-robin-rr-scheduling|Next →]]
