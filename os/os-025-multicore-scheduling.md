---
course: Operating Systems
module: 4
module_name: "Kernel, OS Structures, and Advanced Scheduling"
order: 25
title: "Multicore Scheduling"
difficulty: Pro
tags: [os, os-module-4]
status: todo
---
# Multicore Scheduling

<span class="badge pro">Pro</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 4: Kernel, OS Structures, and Advanced Scheduling</span>

> [!abstract] Concept
> **Multicore (multiprocessor) scheduling** decides not only **which** process runs next, but also **on which core**. The two main designs are a **single shared ready queue** for all cores, or **per-core run queues**. Modern OSes use per-core queues plus load balancing.

## Key Points

- **Asymmetric multiprocessing:** one master core does all scheduling; simple but a bottleneck.
- **Symmetric multiprocessing (SMP):** each core schedules itself; the standard today.
- **Shared queue:** naturally balanced, but needs locking (contention) and hurts cache locality.
- **Per-core queues:** no contention, good cache reuse; needs **load balancing**.
- **Hardware threads (SMT / Hyper-Threading):** one core runs two threads; the OS sees them as logical CPUs.
- **Gang scheduling:** threads of one parallel job are scheduled together on different cores.

## Interview Questions

> [!question]- What is SMP?
> Symmetric multiprocessing: every processor is equal and runs its own scheduler, picking work from its own or a shared ready queue.

> [!question]- Shared run queue vs per-core run queues?
> A shared queue balances load automatically but needs locking and loses cache affinity. Per-core queues avoid contention and keep caches warm, but require explicit load balancing.

> [!question]- What is simultaneous multithreading (SMT)?
> A hardware feature where a single physical core runs two or more hardware threads, sharing execution units to hide stalls. The OS treats each as a logical CPU.

---
[[os-024-why-os-schedulers-cant-implement-textbook-scheduling-algorithms|← Prev]] · [[00-os-index|Operating Systems]] · [[os-026-load-balancing-in-os|Next →]]
