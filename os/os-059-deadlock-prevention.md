---
course: Operating Systems
module: 7
module_name: "Deadlock, Starvation, and Concurrency Bugs"
order: 59
title: "Deadlock Prevention"
difficulty: Core
tags: [os, os-module-7]
status: todo
---
# Deadlock Prevention

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 7: Deadlock, Starvation, and Concurrency Bugs</span>

> [!abstract] Concept
> **Deadlock prevention** designs the system so that **at least one of the four necessary conditions can never hold**. It's done through rules on how processes request resources, at the cost of lower utilisation or throughput.

## Key Points

- **Mutual exclusion:** make resources shareable where possible (e.g. read-only files). Not possible for locks or printers.
- **Hold and wait:** request **all** resources at once before starting, or release everything before requesting more. Low utilisation; possible starvation.
- **No preemption:** if a request can't be granted, release what you hold (or let the OS take resources from waiting processes). Works for CPU registers and memory, not printers.
- **Circular wait:** impose a **total ordering** of resource types and request in increasing order. Most practical.
- Prevention is static: it restricts how requests are made, regardless of the current state.

## Example

| Condition | How to break it | Downside |
|---|---|---|
| Mutual exclusion | Share resources (spooling, read-only) | Not always possible |
| Hold and wait | Request everything up front | Low utilisation, starvation |
| No preemption | Take resources away from waiting processes | Only for state that can be saved |
| Circular wait | Global lock ordering | Must know ordering in advance |

## Interview Questions

> [!question]- How can you prevent the hold-and-wait condition?
> Require processes to request all needed resources at once before execution, or to release all held resources before requesting new ones.

> [!question]- What is the most practical prevention technique?
> Breaking circular wait by assigning a global order to resources and requiring every process to acquire them in increasing order.

> [!question]- Why is prevention often undesirable?
> It reduces resource utilisation and throughput, may cause starvation, and requires processes to know their needs in advance.

---
[[os-058-wait-for-graph-safe-state-and-unsafe-state|← Prev]] · [[00-os-index|Operating Systems]] · [[os-060-deadlock-avoidance|Next →]]
