---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 38
title: "Race Conditions in Operating Systems"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Race Conditions in Operating Systems

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> A **race condition** happens when two or more threads or processes access **shared data** concurrently, at least one of them **writes**, and the final result depends on the **timing** of their execution. Even `counter++` isn't atomic: it's a **load**, an **add** and a **store**, and two threads can interleave between those steps.

## Key Points

- Needs three ingredients: shared data, concurrent access, at least one write.
- Results are **non-deterministic**: the bug may appear only rarely or under load.
- Classic symptom: **lost updates** (two increments, value goes up by one).
- Fixed by making the conflicting code a **critical section** protected by mutual exclusion (locks, semaphores, atomics).
- Not every data race is a race condition and vice versa, but in interviews the terms are usually used together.

## Example

Two threads run `counter++` with `counter = 5`:

![[gantt-cc946874.svg]]

Both stored 6, so the final value is **6, not 7**: one update is lost.

## Interview Questions

> [!question]- What is a race condition?
> A situation where several threads access shared data concurrently, at least one writes, and the outcome depends on the order in which their operations interleave.

> [!question]- Why is `count++` not safe across threads?
> It compiles to load, add and store. Another thread can run between those steps and its update gets overwritten.

> [!question]- How do you prevent race conditions?
> Make the shared-data access a critical section with mutual exclusion (mutex, semaphore, monitor), or use atomic operations, or avoid sharing mutable state.

---
[[os-037-thread-safety-reentrancy-and-race-condition|← Prev]] · [[00-os-index|Operating Systems]] · [[os-039-critical-section-problem-and-mutual-exclusion|Next →]]
