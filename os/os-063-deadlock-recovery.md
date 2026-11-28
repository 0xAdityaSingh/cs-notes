---
course: Operating Systems
module: 7
module_name: "Deadlock, Starvation, and Concurrency Bugs"
order: 63
title: "Deadlock Recovery"
difficulty: Core
tags: [os, os-module-7]
status: todo
---
# Deadlock Recovery

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 7: Deadlock, Starvation, and Concurrency Bugs</span>

> [!abstract] Concept
> Once a deadlock is detected, the OS must **break it**, either by **terminating processes** or by **preempting resources**. Both approaches have costs and must avoid repeatedly picking the same victim.

## Key Points

- **Abort all** deadlocked processes: simple, but expensive (lost work).
- **Abort one at a time** until the cycle breaks: re-run detection after each abort.
- Victim selection factors: priority, how long it has run, resources held, resources needed, interactive vs batch.
- **Resource preemption:** take resources from a victim, **roll back** it to a safe checkpoint (or restart).
- **Starvation:** the same process may be chosen repeatedly. Fix: include the number of rollbacks in the cost.
- Databases roll back one transaction and retry it.

## Interview Questions

> [!question]- What are the two ways to recover from deadlock?
> Process termination (abort all deadlocked processes or one at a time) and resource preemption (take resources away from some processes and roll them back).

> [!question]- What factors decide which process to terminate?
> Priority, time already computed, time left, resources held and needed, how many processes must be killed, and whether it's interactive or batch.

> [!question]- What is the starvation issue in recovery?
> The same process might be selected as the victim every time. Counting rollbacks in the victim cost prevents this.

---
[[os-062-deadlock-detection|← Prev]] · [[00-os-index|Operating Systems]] · [[os-064-starvation-vs-deadlock-vs-livelock|Next →]]
