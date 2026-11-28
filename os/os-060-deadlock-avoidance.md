---
course: Operating Systems
module: 7
module_name: "Deadlock, Starvation, and Concurrency Bugs"
order: 60
title: "Deadlock Avoidance"
difficulty: Core
tags: [os, os-module-7]
status: todo
---
# Deadlock Avoidance

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 7: Deadlock, Starvation, and Concurrency Bugs</span>

> [!abstract] Concept
> **Deadlock avoidance** lets processes request resources dynamically, but the OS **checks each request** and grants it only if the system will **remain in a safe state**. It needs advance knowledge of each process's **maximum** resource needs.

## Key Points

- Each process declares its **maximum claim** up front.
- On each request, the OS simulates granting it and runs a **safety check**.
- Safe → grant. Unsafe → make the process wait, even if the resources are free.
- Single instance per resource: **RAG with claim edges** (grant only if no cycle forms).
- Multiple instances: **Banker's algorithm**.
- Less restrictive than prevention, but has run-time overhead and needs max claims, which are rarely known in practice.

## Interview Questions

> [!question]- Difference between deadlock prevention and avoidance?
> Prevention structurally ensures one of the four conditions never holds. Avoidance allows all conditions but decides at runtime to grant only requests that keep the system in a safe state.

> [!question]- What information does deadlock avoidance require?
> The maximum number of instances of each resource type each process may need, plus the current allocation and availability.

> [!question]- Why might avoidance deny a request when resources are available?
> Granting it could move the system into an unsafe state from which deadlock might become unavoidable.

---
[[os-059-deadlock-prevention|← Prev]] · [[00-os-index|Operating Systems]] · [[os-061-bankers-algorithm|Next →]]
