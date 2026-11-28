---
course: Operating Systems
module: 7
module_name: "Deadlock, Starvation, and Concurrency Bugs"
order: 62
title: "Deadlock Detection"
difficulty: Core
tags: [os, os-module-7]
status: todo
---
# Deadlock Detection

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 7: Deadlock, Starvation, and Concurrency Bugs</span>

> [!abstract] Concept
> **Deadlock detection** lets deadlocks happen, then **periodically checks** for them. For single-instance resources it searches for a **cycle in the wait-for graph**. For multiple instances it uses a **Banker's-like algorithm** with the current requests instead of max claims.

## Key Points

- Single instance: cycle detection in the wait-for graph, O(n²).
- Multiple instances: `Work = Available`; mark processes with zero allocation as finished; repeatedly finish any process whose current `Request ≤ Work` and add its allocation to Work. **Unfinished processes are deadlocked.**
- How often to run it: on every blocked request (expensive), periodically, or when CPU utilisation drops.
- Used by **databases** (wait-for graph over transactions and locks) and in debugging tools.
- Detection only finds deadlocks; it must be paired with **recovery**.

## Interview Questions

> [!question]- How do you detect deadlock with single-instance resources?
> Maintain a wait-for graph and periodically search it for cycles; any cycle is a deadlock.

> [!question]- How does the detection algorithm for multiple instances differ from the Banker's safety algorithm?
> It uses each process's current outstanding Request instead of its maximum Need, and the processes left unfinished at the end are the deadlocked ones.

> [!question]- How often should deadlock detection run?
> It's a trade-off: running on every blocked request finds deadlocks immediately but is costly; running periodically or when CPU utilisation drops is cheaper but lets deadlocks persist longer.

---
[[os-061-bankers-algorithm|← Prev]] · [[00-os-index|Operating Systems]] · [[os-063-deadlock-recovery|Next →]]
