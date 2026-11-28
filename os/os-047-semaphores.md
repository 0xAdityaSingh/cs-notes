---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 47
title: "Semaphores"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Semaphores

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> A **semaphore** is an integer variable accessed only through two **atomic** operations: **`wait()`** (also `P`, down) decrements it and blocks if the result is negative or it was zero, and **`signal()`** (also `V`, up) increments it and wakes a waiter. Semaphores handle both mutual exclusion and **signalling/ordering** between threads.

## Key Points

- **Binary semaphore:** values 0/1; similar to a lock (but without ownership).
- **Counting semaphore:** value = number of available resources (e.g. 5 DB connections).
- Classic definition: `wait(S) { while (S <= 0) ; S--; }`, `signal(S) { S++; }`.
- Real implementations **block** waiters in a queue instead of busy-waiting.
- In the blocking version, a negative value's magnitude = number of waiting processes.
- Used for ordering: initialise to 0, B does `wait`, A does `signal` → B runs after A.
- Pitfalls: wrong order of wait calls → deadlock; a missing signal → threads stuck forever.

## Example

```c
#include <semaphore.h>
sem_t slots;
sem_init(&slots, 0, 3);   // 3 identical resources

void use_resource() {
    sem_wait(&slots);      // take one (blocks if none left)
    /* use it */
    sem_post(&slots);      // give it back
}
```

## Interview Questions

> [!question]- What are wait and signal on a semaphore?
> wait (P) decrements the semaphore and blocks the caller if no resource is available; signal (V) increments it and wakes a blocked process if any are waiting. Both are atomic.

> [!question]- Binary vs counting semaphore?
> A binary semaphore takes only 0 or 1 and is used for mutual exclusion or simple signalling; a counting semaphore can take any non-negative value and tracks multiple identical resources.

> [!question]- If a semaphore is 4 and we do 6 waits and 3 signals, what's its value?
> 4 − 6 + 3 = 1.

---
[[os-046-locks-mutexes-and-types-of-locks|← Prev]] · [[00-os-index|Operating Systems]] · [[os-048-mutex-vs-semaphores|Next →]]
