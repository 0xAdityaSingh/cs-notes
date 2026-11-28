---
course: Operating Systems
module: 9
module_name: "Memory Management in Operating System"
order: 87
title: "Contiguous Memory Allocation"
difficulty: Core
tags: [os, os-module-9]
status: todo
---
# Contiguous Memory Allocation

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 9: Memory Management in Operating System</span>

> [!abstract] Concept
> In **contiguous memory allocation**, each process gets **one single continuous block** of physical memory. It's simple and fast to translate (base + offset), but it leads to **fragmentation** and makes it hard to grow processes.

## Key Points

- Memory is split between the OS (often low memory) and user processes.
- Protection with **base (relocation) + limit** registers.
- Can be **fixed partitions** or **variable (dynamic) partitions**.
- Choosing a hole: first fit, best fit, worst fit, next fit.
- Problems: **external fragmentation** (variable) or **internal fragmentation** (fixed).
- Solved in modern systems by **paging**, which lets a process be non-contiguous.

## Example

![[layers-71bc00e9.svg]]

## Interview Questions

> [!question]- What is contiguous memory allocation?
> Each process occupies a single continuous region of physical memory, located with a base register and bounded by a limit register.

> [!question]- What is the main drawback of contiguous allocation?
> Fragmentation: free memory ends up in small, scattered holes that can't satisfy larger requests even when the total free memory is enough.

> [!question]- How do base and limit registers provide protection?
> Every logical address is checked against the limit register (must be smaller), then added to the base register. Any address outside the range causes a trap.

---
[[os-086-swapping-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-088-fixed-vs-variable-partitioning|Next →]]
