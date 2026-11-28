---
course: Operating Systems
module: 3
module_name: "CPU Scheduling Algorithms in Operating System"
order: 19
title: "Multilevel Queue (MLQ) Scheduling"
difficulty: Core
tags: [os, os-module-3]
status: todo
---
# Multilevel Queue (MLQ) Scheduling

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 3: CPU Scheduling Algorithms in Operating System</span>

> [!abstract] Concept
> **Multilevel Queue (MLQ)** scheduling splits the ready queue into **several separate queues**, each for a class of processes (e.g. system, interactive, batch). Each queue has its own scheduling algorithm, and the queues themselves are scheduled against each other, usually by fixed priority. A process is **permanently** assigned to one queue.

## Key Points

- Typical queues: system → interactive (foreground, RR) → batch (background, FCFS).
- Between queues: **fixed priority** (higher queue always first) or **time slicing** (e.g. 80% foreground, 20% background).
- Processes **can't move** between queues.
- Low-overhead and simple, but **inflexible**.
- Lower queues can **starve** under fixed priority.

## Example

![[layers-a163ffa9.svg]]

## Interview Questions

> [!question]- What is multilevel queue scheduling?
> Ready processes are divided into separate queues by type, each with its own algorithm, and the queues are scheduled among themselves, often by fixed priority.

> [!question]- What is the main drawback of MLQ?
> It's inflexible, since processes can't change queues, and lower-priority queues can starve.

> [!question]- How can CPU time be divided between queues?
> Either by fixed priority (serve higher queues completely first) or by time slicing, giving each queue a percentage of CPU time.

---
[[os-018-priority-scheduling|← Prev]] · [[00-os-index|Operating Systems]] · [[os-020-multilevel-feedback-queue-mlfq-scheduling|Next →]]
