---
course: Operating Systems
module: 7
module_name: "Deadlock, Starvation, and Concurrency Bugs"
order: 55
title: "Deadlock in Operating Systems"
difficulty: Core
tags: [os, os-module-7]
status: todo
---
# Deadlock in Operating Systems

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 7: Deadlock, Starvation, and Concurrency Bugs</span>

> [!abstract] Concept
> A **deadlock** is a situation where a set of processes are **all blocked forever**, each **holding** a resource and **waiting** for a resource held by another process in the set. None can proceed, so none will ever release what it holds.

## Key Points

- Resources: CPU cycles, memory, files, locks, I/O devices. Each can have one or more **instances**.
- Process resource usage: **request → use → release**.
- Deadlock needs all four Coffman conditions (next topic) to hold at once.
- Strategies: **prevention**, **avoidance**, **detection + recovery**, or **ignore** (the ostrich approach, used by most general-purpose OSes for user resources).
- Deadlock ≠ starvation: deadlocked processes can **never** proceed; a starving one might, eventually.

## Example

```mermaid
flowchart LR
    T1((Thread 1)) -- holds --> A[Lock A]
    T1 -. waits for .-> B[Lock B]
    T2((Thread 2)) -- holds --> B
    T2 -. waits for .-> A
```
Thread 1 locks A then B; Thread 2 locks B then A. If each grabs its first lock, both wait forever.

## Interview Questions

> [!question]- What is a deadlock?
> A state where every process in a set is waiting for a resource held by another process in the set, so none of them can ever continue.

> [!question]- What are the ways to handle deadlocks?
> Prevention (break one of the four necessary conditions), avoidance (only grant safe requests, e.g. Banker's algorithm), detection and recovery, or ignoring the problem (ostrich algorithm).

> [!question]- Why do most OSes 'ignore' deadlocks?
> Deadlocks are rare in practice, and prevention or avoidance is expensive. It's cheaper to let administrators or users restart stuck processes.

---
[[os-054-dining-philosophers-problem|← Prev]] · [[00-os-index|Operating Systems]] · [[os-056-conditions-for-deadlock|Next →]]
