---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 46
title: "Locks, Mutexes, and Types of Locks"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Locks, Mutexes, and Types of Locks

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> A **lock** ensures only one thread enters a critical section at a time. A **mutex** (mutual exclusion lock) is a lock with **ownership**: only the thread that locked it may unlock it. Locks differ in how they wait (spin vs sleep) and what access they allow (exclusive vs shared).

## Key Points

- **Spinlock:** busy-waits; good for very short critical sections on multicore; wastes CPU otherwise.
- **Sleeping mutex:** blocks the thread (no CPU use) until the lock is free; costs a context switch.
- **Adaptive mutex:** spins briefly, then sleeps (Linux futex-based mutexes, Solaris).
- **Recursive (reentrant) mutex:** the same thread can lock it multiple times.
- **Read-write lock:** many readers OR one writer.
- **Ticket lock:** FIFO fairness; **try-lock:** non-blocking attempt.
- Rules: lock for the shortest time possible, always unlock (RAII), and use a consistent lock order to avoid deadlock.

## Example

```cpp
#include <mutex>
std::mutex m;
int balance = 0;

void deposit(int x) {
    std::lock_guard<std::mutex> guard(m);  // unlocks automatically
    balance += x;
}
```

## Interview Questions

> [!question]- Spinlock vs mutex?
> A spinlock busy-waits in a loop, so it's cheap for very short waits but burns CPU. A mutex puts the waiting thread to sleep, saving CPU but paying for a context switch.

> [!question]- When would you use a spinlock?
> On multicore systems for very short critical sections where the wait is shorter than a context switch, and in kernel code that can't sleep (e.g. interrupt handlers).

> [!question]- What is a recursive mutex?
> A mutex the owning thread can lock again without deadlocking itself; it must be unlocked the same number of times.

---
[[os-045-compare-and-swap|← Prev]] · [[00-os-index|Operating Systems]] · [[os-047-semaphores|Next →]]
