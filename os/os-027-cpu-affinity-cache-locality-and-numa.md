---
course: Operating Systems
module: 4
module_name: "Kernel, OS Structures, and Advanced Scheduling"
order: 27
title: "CPU Affinity, Cache Locality, and NUMA"
difficulty: Pro
tags: [os, os-module-4]
status: todo
---
# CPU Affinity, Cache Locality, and NUMA

<span class="badge pro">Pro</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 4: Kernel, OS Structures, and Advanced Scheduling</span>

> [!abstract] Concept
> A process runs faster on a core whose **cache already holds its data**. **CPU affinity** is the tendency, or rule, to keep a process on the same core. On large machines with **NUMA** (Non-Uniform Memory Access), each CPU socket has its own local memory, so it's also faster to run a process near the memory it uses.

## Key Points

- **Soft affinity:** the OS tries to keep a process on the same core but may migrate it.
- **Hard affinity:** the process is pinned to specific cores (Linux `sched_setaffinity`, `taskset`).
- **Cache locality:** migrating loses L1/L2 cache contents → cache misses.
- **NUMA:** local memory access is faster than remote; the scheduler and allocator try to keep a thread and its memory on the same node.
- Affinity and load balancing pull in opposite directions; the scheduler balances them.

## Example

```bash
taskset -c 0,1 ./server     # run only on CPUs 0 and 1
numactl --cpunodebind=0 --membind=0 ./db   # CPU + memory on NUMA node 0
```

## Interview Questions

> [!question]- What is processor affinity?
> The preference or requirement for a process to keep running on the same CPU, so it can reuse data already in that CPU's caches.

> [!question]- Soft vs hard affinity?
> Soft affinity is a best effort by the OS to avoid migration; hard affinity is an explicit restriction to a set of CPUs set by the program or the administrator.

> [!question]- What is NUMA and why does it matter for scheduling?
> Non-Uniform Memory Access: memory is attached to specific CPU sockets, and accessing local memory is faster than remote memory. Schedulers try to keep threads on the node where their memory lives.

---
[[os-026-load-balancing-in-os|← Prev]] · [[00-os-index|Operating Systems]] · [[os-028-threads-in-operating-system|Next →]]
