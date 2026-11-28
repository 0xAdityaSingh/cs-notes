---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 39
title: "Critical Section Problem and Mutual Exclusion"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Critical Section Problem and Mutual Exclusion

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> A **critical section** is the part of a program that accesses shared resources. The **critical section problem** is to design a protocol so that cooperating processes can use their critical sections safely. Each process follows the pattern: **entry section → critical section → exit section → remainder section**.

## Key Points

- **Mutual exclusion:** at most one process in its critical section at a time.
- **Progress:** if no one is in the critical section, the choice of who enters next can't be postponed indefinitely, and only processes wanting to enter take part.
- **Bounded waiting:** there's a limit on how many times others can enter before a waiting process gets its turn (no starvation).
- Solutions: software (Peterson, Dekker, Bakery), hardware (test-and-set, compare-and-swap), OS primitives (mutexes, semaphores, monitors).
- Assumption: no assumptions about relative speeds or the number of CPUs.

## Example

```c
while (true) {
    entry_section();      // acquire permission
    critical_section();   // use the shared resource
    exit_section();       // release permission
    remainder_section();
}
```

## Interview Questions

> [!question]- What are the three requirements of a critical section solution?
> Mutual exclusion, progress and bounded waiting.

> [!question]- What is the difference between progress and bounded waiting?
> Progress: if the critical section is free and someone wants in, a decision is made in finite time (no deadlock-like stall). Bounded waiting: once a process asks to enter, others can only enter a bounded number of times before it does (no starvation).

> [!question]- Why can't we just disable interrupts to protect a critical section?
> It only works on a single CPU, it's a privileged operation unsafe to give to user programs, and keeping interrupts disabled for long hurts responsiveness.

---
[[os-038-race-conditions-in-operating-systems|← Prev]] · [[00-os-index|Operating Systems]] · [[os-040-dekkers-algorithm|Next →]]
