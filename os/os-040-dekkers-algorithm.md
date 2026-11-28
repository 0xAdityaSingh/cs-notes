---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 40
title: "Dekker's Algorithm"
difficulty: Pro
tags: [os, os-module-6]
status: todo
---
# Dekker's Algorithm

<span class="badge pro">Pro</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> **Dekker's algorithm** was the first correct **software** solution to the critical section problem for **two processes**. It combines **intent flags** (`flag[i]`: I want to enter) with a **turn** variable that decides who backs off when both want in at the same time.

## Key Points

- Two processes, P0 and P1; shared `bool flag[2]` and `int turn`.
- A process sets its flag, then waits while the other's flag is set.
- If it's not its turn, it **lowers its flag**, waits for its turn, then raises it again.
- Satisfies mutual exclusion, progress and bounded waiting.
- More complicated than Peterson's algorithm, which achieves the same thing more simply.
- Like all pure software solutions, it can break on modern CPUs without **memory barriers** (instruction reordering).

## Example

```c
// Process i (j = 1 - i)
flag[i] = true;
while (flag[j]) {
    if (turn == j) {
        flag[i] = false;        // back off
        while (turn == j) ;     // wait for my turn
        flag[i] = true;
    }
}
/* critical section */
turn = j;
flag[i] = false;
```

## Interview Questions

> [!question]- What problem does Dekker's algorithm solve?
> Mutual exclusion for two processes using only shared memory reads and writes, without special hardware instructions.

> [!question]- What is the role of the turn variable?
> It breaks ties when both processes want to enter: the process whose turn it isn't backs off by lowering its flag.

> [!question]- Why don't pure software algorithms like Dekker's work reliably on modern hardware?
> CPUs and compilers reorder memory operations, so one process may not see the other's flag write in time. Memory fences or atomic instructions are needed.

---
[[os-039-critical-section-problem-and-mutual-exclusion|← Prev]] · [[00-os-index|Operating Systems]] · [[os-041-petersons-algorithm|Next →]]
