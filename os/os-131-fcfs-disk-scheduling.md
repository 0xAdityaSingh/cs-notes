---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 131
title: "FCFS Disk Scheduling"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# FCFS Disk Scheduling

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> **FCFS (First Come First Serve)** disk scheduling serves requests **in the order they arrive**. It's simple and fair (no starvation), but ignores head position, so the arm can swing wildly back and forth across the disk.

## Key Points

- Implemented with a FIFO queue of requests.
- No starvation; every request is served in arrival order.
- High total seek distance under heavy random load.
- Acceptable when the load is light (queue rarely has more than one request).
- Basis for comparison with smarter algorithms.

## Example

Request queue `98, 183, 37, 122, 14, 124, 65, 67`, head at **53**, cylinders 0–199.

Service order: 53 → 98 → 183 → 37 → 122 → 14 → 124 → 65 → 67. Total head movement = **640 cylinders**.

![[disk-3a544ba5.svg]]

Note the wide swings such as 122 → 14 → 124: the arm crosses most of the disk twice.

## Interview Questions

> [!question]- How does FCFS disk scheduling work?
> It services disk requests strictly in arrival order, regardless of where they are on the disk.

> [!question]- What is the advantage and disadvantage of FCFS?
> Advantage: simple and fair, with no starvation. Disadvantage: high total seek distance and poor throughput, because the head zig-zags across the disk.

> [!question]- Compute FCFS head movement for queue 98, 183, 37, 122, 14, 124, 65, 67 with head at 53.
> |53−98| + |98−183| + |183−37| + |37−122| + |122−14| + |14−124| + |124−65| + |65−67| = 640 cylinders.

---
[[os-130-disk-scheduling-algorithms|← Prev]] · [[00-os-index|Operating Systems]] · [[os-132-sstf-disk-scheduling|Next →]]
