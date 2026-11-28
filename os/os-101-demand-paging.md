---
course: Operating Systems
module: 10
module_name: "Paging and Virtual Memory in Operating System"
order: 101
title: "Demand Paging"
difficulty: Core
tags: [os, os-module-10]
status: todo
---
# Demand Paging

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 10: Paging and Virtual Memory in Operating System</span>

> [!abstract] Concept
> **Demand paging** loads a page into memory **only when it's first accessed**, rather than loading the whole program at start. A **lazy swapper (pager)** never brings in a page unless it's needed. Accessing a page that isn't in memory triggers a **page fault**, and the OS loads it then.

## Key Points

- Pages start **invalid** (not present) in the page table.
- **Pure demand paging:** start with zero pages in memory; fault in every page on first use.
- Works well because of **locality of reference**: programs use a small set of pages at a time.
- Hardware support: valid/invalid bit, page table, swap space, ability to **restart** an instruction after a fault.
- **Prepaging:** load some pages in advance to reduce startup faults (trade-off: may load unused pages).

## Interview Questions

> [!question]- What is demand paging?
> Loading pages into memory only when a process actually references them, triggered by page faults, instead of loading the whole program at once.

> [!question]- What is pure demand paging?
> Starting a process with no pages in memory, so even the first instruction causes a page fault, and every page is brought in only on demand.

> [!question]- Why does demand paging work well in practice?
> Locality of reference: at any time a program actively uses only a small subset of its pages, so most pages are never or rarely needed.

---
[[os-100-virtual-memory-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-102-page-fault-in-operating-system|Next →]]
