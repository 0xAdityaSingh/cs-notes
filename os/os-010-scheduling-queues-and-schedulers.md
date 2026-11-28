---
course: Operating Systems
module: 3
module_name: "CPU Scheduling Algorithms in Operating System"
order: 10
title: "Scheduling Queues and Schedulers"
difficulty: Core
tags: [os, os-module-3]
status: todo
---
# Scheduling Queues and Schedulers

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 3: CPU Scheduling Algorithms in Operating System</span>

> [!abstract] Concept
> The OS keeps processes in **queues** according to their state, and **schedulers** move them between queues. The **long-term** scheduler decides which jobs enter memory, the **short-term** (CPU) scheduler picks the next ready process to run, and the **medium-term** scheduler swaps processes out of and back into memory.

## Key Points

- **Job queue:** all processes in the system.
- **Ready queue:** processes in memory waiting for the CPU.
- **Device (I/O) queues:** processes waiting for a specific device.
- **Long-term scheduler:** controls the **degree of multiprogramming**; runs infrequently.
- **Short-term scheduler:** runs very often (milliseconds), so it must be fast.
- **Medium-term scheduler:** swapping, to reduce memory pressure or rebalance the CPU/I/O mix.
- A good mix of **CPU-bound** and **I/O-bound** processes keeps both the CPU and devices busy.
- The **dispatcher** gives the CPU to the process the short-term scheduler chose (context switch, switch to user mode, jump).

## Example

| Scheduler | Moves | Frequency |
|---|---|---|
| Long-term | New → Ready | Seconds/minutes |
| Short-term | Ready → Running | Milliseconds |
| Medium-term | Memory ↔ Disk (swap) | In between |

## Interview Questions

> [!question]- Explain the three types of schedulers.
> Long-term (job scheduler) admits processes into memory and controls the degree of multiprogramming; short-term (CPU scheduler) picks the next ready process to run; medium-term swaps processes between memory and disk.

> [!question]- What is the degree of multiprogramming?
> The number of processes in memory at once. The long-term scheduler controls it.

> [!question]- What is the dispatcher and what is dispatch latency?
> The dispatcher hands the CPU to the selected process: it does the context switch, switches to user mode and jumps to the right instruction. Dispatch latency is the time this takes.

---
[[os-009-process-creation-and-termination|← Prev]] · [[00-os-index|Operating Systems]] · [[os-011-context-switching-in-os|Next →]]
