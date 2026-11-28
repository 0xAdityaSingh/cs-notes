---
course: Operating Systems
module: 4
module_name: "Kernel, OS Structures, and Advanced Scheduling"
order: 26
title: "Load Balancing in OS"
difficulty: Pro
tags: [os, os-module-4]
status: todo
---
# Load Balancing in OS

<span class="badge pro">Pro</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 4: Kernel, OS Structures, and Advanced Scheduling</span>

> [!abstract] Concept
> With per-core run queues, some cores can end up overloaded while others sit idle. **Load balancing** moves tasks between cores to keep work evenly spread. It's done by **push migration** (a periodic task pushes work off busy cores) and **pull migration** (an idle core steals work from a busy one).

## Key Points

- **Push migration:** a kernel task periodically checks loads and moves tasks from busy to idle cores.
- **Pull migration (work stealing):** an idle core pulls a waiting task from another core's queue.
- Linux uses both, balancing within **scheduling domains** (SMT siblings → cores → sockets/NUMA nodes).
- Migrating a task loses its **cache warmth**, so balancing trades off against affinity.
- Balancing too often is overhead; too rarely leaves cores idle.

## Interview Questions

> [!question]- What is load balancing in multiprocessor scheduling?
> Spreading runnable tasks evenly across cores, by moving tasks from busy cores to idle or lightly loaded ones.

> [!question]- Push vs pull migration?
> Push: a periodic routine actively moves tasks off overloaded cores. Pull: an idle core takes a task from a busy core's queue.

> [!question]- Why can load balancing hurt performance?
> Moving a task to another core invalidates its warm cache and possibly its NUMA-local memory, so the migrated task initially runs slower.

---
[[os-025-multicore-scheduling|← Prev]] · [[00-os-index|Operating Systems]] · [[os-027-cpu-affinity-cache-locality-and-numa|Next →]]
