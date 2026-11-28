---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 41
title: "Peterson's Algorithm"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Peterson's Algorithm

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> **Peterson's algorithm** is a simple, classic **two-process** software solution. Each process announces it wants to enter (`flag[i] = true`) and politely gives the other priority (`turn = j`). It then waits only while the other process **wants in and has the turn**.

## Key Points

- Shared: `bool flag[2]`, `int turn`.
- Satisfies **mutual exclusion**, **progress** and **bounded waiting**.
- Whoever writes `turn` **last** waits, which breaks ties.
- Uses **busy waiting** (spinning), wasting CPU.
- Only for two processes (generalisations exist, e.g. the filter lock).
- Needs memory barriers on modern CPUs to be correct.

## Example

```c
// Process i (j = 1 - i)
flag[i] = true;          // I want to enter
turn = j;                // but you go first
while (flag[j] && turn == j)
    ;                    // busy wait
/* critical section */
flag[i] = false;         // I'm done
/* remainder section */
```

## Interview Questions

> [!question]- How does Peterson's algorithm guarantee mutual exclusion?
> For both to be inside, both flags must be true and each must have seen `turn` favouring itself, but `turn` holds only one value. The process that wrote `turn` last waits.

> [!question]- Does Peterson's algorithm satisfy bounded waiting?
> Yes. After a process exits, if the other is waiting, setting turn means the waiting process enters before the first one can enter again.

> [!question]- What are the drawbacks of Peterson's algorithm?
> It works for only two processes, uses busy waiting, and isn't guaranteed correct on modern hardware without memory barriers.

---
[[os-040-dekkers-algorithm|← Prev]] · [[00-os-index|Operating Systems]] · [[os-042-bakery-algorithm|Next →]]
