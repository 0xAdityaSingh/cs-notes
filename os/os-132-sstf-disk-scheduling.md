---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 132
title: "SSTF Disk Scheduling"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# SSTF Disk Scheduling

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> **SSTF (Shortest Seek Time First)** always serves the pending request **closest to the current head position**. It's a greedy version of SJF for disks: much less head movement than FCFS, but requests far from the head can **starve** if new nearby requests keep arriving.

## Key Points

- Pick the request with minimum |request − head| each time.
- Greatly reduces total seek distance compared to FCFS.
- **Not optimal:** greedy choices can still lead to extra movement.
- **Starvation** of distant requests under continuous load.
- High variance in response time.

## Example

Request queue `98, 183, 37, 122, 14, 124, 65, 67`, head at **53**, cylinders 0–199.

Service order: 53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183. Total head movement = **236 cylinders** (FCFS: 640).

![[disk-29f4827d.svg]]

## Interview Questions

> [!question]- How does SSTF choose the next request?
> It picks the pending request with the smallest seek distance from the current head position.

> [!question]- Is SSTF optimal?
> No. It's greedy, so it minimises the next seek but not necessarily the total. Going to 37 and 14 first and then sweeping up would be shorter here (SCAN/LOOK-style).

> [!question]- Why can SSTF cause starvation?
> If requests keep arriving near the current head position, a request at a far cylinder is never the closest and can wait indefinitely.

---
[[os-131-fcfs-disk-scheduling|← Prev]] · [[00-os-index|Operating Systems]] · [[os-133-scan-and-c-scan-disk-scheduling|Next →]]
