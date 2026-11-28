---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 48
title: "Mutex vs Semaphores"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Mutex vs Semaphores

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> A **mutex** is a **locking** mechanism with **ownership**: the thread that locks it must unlock it, and it protects a critical section. A **semaphore** is a **signalling** mechanism: a counter any thread can increment or decrement, used to control access to N resources or to make one thread wait for another.

## Key Points

- Mutex: owner-based, binary state (locked/unlocked).
- Semaphore: no owner; any thread can `signal`. Can count beyond 1.
- A binary semaphore looks like a mutex, but lacks ownership, so no priority inheritance and no detection of wrong unlocks.
- Use a **mutex** to protect shared data; use a **semaphore** to limit concurrency (pools) or signal events.
- Mutexes often support **priority inheritance** to avoid priority inversion.

## Example

| | Mutex | Semaphore |
|---|---|---|
| Purpose | Mutual exclusion | Signalling / counting resources |
| Ownership | Yes (only the owner unlocks) | No |
| Values | Locked / unlocked | 0 … N |
| Typical use | Protect a shared variable | Connection pool, producer-consumer |

## Interview Questions

> [!question]- Main difference between a mutex and a semaphore?
> A mutex has ownership and is used for mutual exclusion; a semaphore is a counter without ownership, used for signalling and managing multiple resource instances.

> [!question]- Is a binary semaphore the same as a mutex?
> Functionally similar, but not the same: a binary semaphore can be released by any thread, while a mutex can only be unlocked by the thread that locked it (enabling features like priority inheritance).

> [!question]- When would you prefer a semaphore over a mutex?
> When controlling access to a pool of N identical resources, or when one thread must signal another that an event has happened.

---
[[os-047-semaphores|← Prev]] · [[00-os-index|Operating Systems]] · [[os-049-producer-consumer-problem|Next →]]
