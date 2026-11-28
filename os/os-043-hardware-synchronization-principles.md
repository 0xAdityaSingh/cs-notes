---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 43
title: "Hardware Synchronization Principles"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Hardware Synchronization Principles

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> Software solutions are slow and fragile on modern CPUs, so hardware provides **atomic instructions**: operations that read and modify memory as **one indivisible step**. These are the building blocks for locks, semaphores and lock-free data structures.

## Key Points

- **Disabling interrupts:** works on a single CPU only, and is privileged.
- **Atomic read-modify-write instructions:** `test_and_set`, `compare_and_swap`, `fetch_and_add`, `exchange`.
- **Memory barriers (fences):** stop the CPU and compiler reordering loads and stores across a point.
- Atomicity is enforced by the CPU (cache coherence, bus locking) even across cores.
- Building block for **spinlocks**, and the fast path of mutexes.
- Spinning is fine for short critical sections on multicore; sleeping locks suit long waits.

## Interview Questions

> [!question]- Why are hardware instructions needed for synchronization?
> Ordinary loads and stores can interleave or be reordered. Atomic read-modify-write instructions make 'check and update' one indivisible step across all CPUs.

> [!question]- Why doesn't disabling interrupts work on multiprocessors?
> It only stops preemption on the current CPU; threads on other CPUs can still enter the critical section. It's also slow to coordinate and a privileged operation.

> [!question]- What is a memory barrier?
> An instruction that forces memory operations before it to complete (become visible) before those after it, preventing CPU or compiler reordering.

---
[[os-042-bakery-algorithm|← Prev]] · [[00-os-index|Operating Systems]] · [[os-044-test-and-set|Next →]]
