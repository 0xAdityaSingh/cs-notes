---
course: Operating Systems
module: 7
module_name: "Deadlock, Starvation, and Concurrency Bugs"
order: 56
title: "Conditions for Deadlock"
difficulty: Core
tags: [os, os-module-7]
status: todo
---
# Conditions for Deadlock

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 7: Deadlock, Starvation, and Concurrency Bugs</span>

> [!abstract] Concept
> A deadlock can occur only if **all four Coffman conditions** hold at the same time: **mutual exclusion**, **hold and wait**, **no preemption** and **circular wait**. Breaking any one of them makes deadlock impossible.

## Key Points

- **Mutual exclusion:** at least one resource is non-shareable (only one process can use it at a time).
- **Hold and wait:** a process holds at least one resource while waiting for another.
- **No preemption:** resources can't be forcibly taken; they're released only voluntarily.
- **Circular wait:** a cycle P0 → P1 → … → Pn → P0, where each waits for a resource held by the next.
- These are **necessary**, not sufficient, conditions in general (sufficient when each resource has a single instance).

## Example

```mermaid
flowchart LR
    P0((P0)) -->|waits for| P1((P1))
    P1 -->|waits for| P2((P2))
    P2 -->|waits for| P0
```
A circular wait: each process waits for a resource held by the next.

## Interview Questions

> [!question]- What are the four necessary conditions for deadlock?
> Mutual exclusion, hold and wait, no preemption and circular wait.

> [!question]- Are the four conditions sufficient for deadlock?
> Only when every resource type has a single instance. With multiple instances, a cycle may exist without deadlock.

> [!question]- Which condition is easiest to break in practice?
> Usually circular wait: impose a global ordering on resources (e.g. always lock A before B).

---
[[os-055-deadlock-in-operating-systems|← Prev]] · [[00-os-index|Operating Systems]] · [[os-057-resource-allocation-graph|Next →]]
