---
course: Operating Systems
module: 10
module_name: "Paging and Virtual Memory in Operating System"
order: 99
title: "Effective Access Time with TLB"
difficulty: Core
tags: [os, os-module-10]
status: todo
---
# Effective Access Time with TLB

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 10: Paging and Virtual Memory in Operating System</span>

> [!abstract] Concept
> **Effective Access Time (EAT)** is the average time per memory access once you account for **TLB hits and misses**. On a hit you pay the TLB lookup plus one memory access; on a miss you pay the TLB lookup, the page-table access(es) and then the memory access.

## Key Points

- Single-level paging: `EAT = h·(t + m) + (1 − h)·(t + 2m)`.
- `h` = TLB hit ratio, `t` = TLB lookup time, `m` = memory access time.
- For k-level paging, a miss costs `t + (k + 1)·m`.
- If the TLB time is negligible, drop `t`: `EAT = h·m + (1 − h)·2m`.
- Some questions assume the TLB and memory are accessed in parallel; read the question carefully.

## Example

**Given:** TLB lookup `t = 20 ns`, memory access `m = 100 ns`, hit ratio `h = 80%`, single-level paging.

- Hit: 20 + 100 = **120 ns**
- Miss: 20 + 100 (page table) + 100 (data) = **220 ns**
- **EAT = 0.8 × 120 + 0.2 × 220 = 96 + 44 = 140 ns**

Without paging an access takes 100 ns, so this is a **40% slowdown**. With h = 98%: EAT = 0.98 × 120 + 0.02 × 220 = **122 ns** (22% slowdown).

## Interview Questions

> [!question]- Write the effective access time formula with a TLB.
> EAT = h(t + m) + (1 − h)(t + 2m) for single-level paging, where h is the hit ratio, t the TLB time and m the memory access time.

> [!question]- With m = 100 ns, negligible TLB time and a 90% hit ratio, what is the EAT?
> 0.9 × 100 + 0.1 × 200 = 110 ns.

> [!question]- How does a two-level page table change the miss cost?
> A miss needs two page-table accesses plus the data access: t + 3m.

---
[[os-098-tlb-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-100-virtual-memory-in-operating-system|Next →]]
