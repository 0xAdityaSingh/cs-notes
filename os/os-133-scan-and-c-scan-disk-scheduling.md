---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 133
title: "SCAN and C-SCAN Disk Scheduling"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# SCAN and C-SCAN Disk Scheduling

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> **SCAN (the elevator algorithm)** moves the head in one direction serving every request on the way, goes **all the way to the end** of the disk, then reverses and serves requests on the way back. **C-SCAN (Circular SCAN)** serves requests in **one direction only**: on reaching the end it **jumps back** to the other end without serving anything, giving more uniform waiting times.

## Key Points

- SCAN: no starvation; bounded wait (at most about two full sweeps).
- SCAN treats the middle cylinders better than the edges (they're passed twice per cycle).
- C-SCAN treats the disk as circular → **more uniform waiting time**.
- Whether the C-SCAN return jump counts toward head movement varies by textbook; state your assumption.
- Both go to the physical end (0 or 199) even if no request is there; LOOK variants fix that.

## Example

Request queue `98, 183, 37, 122, 14, 124, 65, 67`, head at **53**, cylinders 0–199. Head moving **toward 0** first.

**SCAN:** 53 → 37 → 14 → 0 → 65 → 67 → 98 → 122 → 124 → 183 → total **236** cylinders (53 down to 0, then 0 up to 183).

![[disk-8f1bc169.svg]]

**C-SCAN:** 53 → 37 → 14 → 0 → 199 → 183 → 124 → 122 → 98 → 67 → 65 → total **386** cylinders, counting the 0 → 199 return jump (187 without it).

![[disk-740ffa76.svg]]

## Interview Questions

> [!question]- Why is SCAN called the elevator algorithm?
> Like an elevator, the head moves in one direction serving all requests along the way until it reaches the end, then reverses direction.

> [!question]- SCAN vs C-SCAN?
> SCAN serves requests in both directions; C-SCAN serves in one direction only and jumps back to the start after reaching the end, which gives more uniform waiting times across cylinders.

> [!question]- Why does C-SCAN give more uniform waiting times than SCAN?
> With SCAN, a request just behind the head after a reversal waits for a full return trip, and middle cylinders are visited more often than edges. C-SCAN visits every cylinder once per cycle in the same direction.

---
[[os-132-sstf-disk-scheduling|← Prev]] · [[00-os-index|Operating Systems]] · [[os-134-look-and-c-look-disk-scheduling|Next →]]
