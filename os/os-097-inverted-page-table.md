---
course: Operating Systems
module: 10
module_name: "Paging and Virtual Memory in Operating System"
order: 97
title: "Inverted Page Table"
difficulty: Core
tags: [os, os-module-10]
status: todo
---
# Inverted Page Table

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 10: Paging and Virtual Memory in Operating System</span>

> [!abstract] Concept
> An **inverted page table** has **one entry per physical frame** instead of one per virtual page per process. Each entry records **which process (PID) and which page** occupies that frame. Its size depends on **physical memory**, not on the number of processes or the virtual address size.

## Key Points

- Entry: `<pid, page number>` (+ control bits). Index of the entry = frame number.
- One table for the whole system.
- Translation needs a **search** for `<pid, p>` → use a **hash table** to make it fast.
- Saves a lot of memory for large 64-bit address spaces.
- Makes **shared memory** awkward (a frame maps to only one `<pid, page>`).
- Used in PowerPC, UltraSPARC and IA-64.

## Example

```mermaid
flowchart LR
    VA["pid | page p | offset d"] --> H{{"hash(pid, p)"}}
    H --> T[(Inverted table: entry i = pid, page)]
    T -->|"match found at index i"| PA["frame i | offset d"]
```

## Interview Questions

> [!question]- What is an inverted page table?
> A single system-wide table with one entry per physical frame, recording which process and virtual page occupies that frame.

> [!question]- Advantage and disadvantage of an inverted page table?
> Advantage: size is proportional to physical memory, saving lots of space. Disadvantage: lookup needs a search (mitigated with hashing), and sharing pages between processes is hard.

> [!question]- How large is an inverted page table for 4 GB RAM, 4 KB frames, 8-byte entries?
> 2³² / 2¹² = 2²⁰ frames × 8 bytes = 8 MB, for the whole system rather than per process.

---
[[os-096-multilevel-paging|← Prev]] · [[00-os-index|Operating Systems]] · [[os-098-tlb-in-operating-system|Next →]]
