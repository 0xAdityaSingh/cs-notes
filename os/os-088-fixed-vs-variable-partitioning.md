---
course: Operating Systems
module: 9
module_name: "Memory Management in Operating System"
order: 88
title: "Fixed vs. Variable Partitioning"
difficulty: Core
tags: [os, os-module-9]
status: todo
---
# Fixed vs. Variable Partitioning

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 9: Memory Management in Operating System</span>

> [!abstract] Concept
> **Fixed partitioning** divides memory into partitions of predetermined sizes at boot; each partition holds one process. **Variable (dynamic) partitioning** creates partitions of **exactly the size a process needs** when it arrives. Fixed suffers from **internal fragmentation**; variable suffers from **external fragmentation**.

## Key Points

- **Fixed:** simple; the degree of multiprogramming = number of partitions; a process larger than the biggest partition can't run.
- Fixed partitions can be equal or unequal sizes.
- **Variable:** no internal fragmentation; holes form as processes leave → external fragmentation.
- Variable needs a placement algorithm (first/best/worst/next fit) and may need **compaction**.
- Both were used before paging; today they appear in embedded systems.

## Example

| | Fixed partitioning | Variable partitioning |
|---|---|---|
| Partition size | Set in advance | Equal to process size |
| Internal fragmentation | Yes | No |
| External fragmentation | No (mostly) | Yes |
| Max process size | Largest partition | Largest free hole |
| Complexity | Low | Higher (hole tracking, compaction) |

## Interview Questions

> [!question]- Fixed vs variable partitioning?
> Fixed partitioning uses predefined partitions, wasting space inside partitions (internal fragmentation). Variable partitioning allocates exactly what's needed but leaves scattered holes (external fragmentation).

> [!question]- What limits the degree of multiprogramming in fixed partitioning?
> The number of partitions: each holds at most one process.

> [!question]- How is external fragmentation in variable partitioning fixed?
> With compaction (shuffling processes to merge free holes), which requires dynamic relocation, or by moving to non-contiguous schemes like paging.

---
[[os-087-contiguous-memory-allocation|← Prev]] · [[00-os-index|Operating Systems]] · [[os-089-first-fit-best-fit-worst-fit-and-next-fit|Next →]]
