---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 130
title: "Disk Scheduling Algorithms"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# Disk Scheduling Algorithms

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> Many processes issue disk requests at once, and on an HDD the order of service decides how far the arm moves. **Disk scheduling** picks the order of pending requests to minimise **total head movement** (seek time) while keeping waiting times fair. Algorithms trade throughput against starvation.

## Key Points

- **FCFS:** serve in arrival order. Fair, but lots of back-and-forth movement.
- **SSTF:** serve the closest request next. Less movement, but far requests can **starve**.
- **SCAN (elevator):** sweep to one end of the disk, then reverse.
- **C-SCAN:** sweep one way, jump back to the start, sweep again → more uniform waiting times.
- **LOOK / C-LOOK:** like SCAN / C-SCAN, but turn around at the last request instead of the disk edge.
- Metric: total cylinders moved (lower = better); also average and variance of response time.
- Modern Linux schedulers: `mq-deadline`, `bfq`, `kyber`, or `none` for SSDs.

## Example

Request queue `98, 183, 37, 122, 14, 124, 65, 67`, head at **53**, cylinders 0–199.

| Algorithm | Service order | Total head movement |
|---|---|---|
| FCFS | 53 → 98 → 183 → 37 → 122 → 14 → 124 → 65 → 67 | **640** |
| SSTF | 53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183 | **236** |
| SCAN (toward 0) | 53 → 37 → 14 → 0 → 65 → 67 → 98 → 122 → 124 → 183 | **236** |
| C-SCAN (toward 0, jump counted) | 53 → 37 → 14 → 0 → 199 → 183 → 124 → 122 → 98 → 67 → 65 | **386** |
| LOOK (toward 0) | 53 → 37 → 14 → 65 → 67 → 98 → 122 → 124 → 183 | **208** |
| C-LOOK (toward 0, jump counted) | 53 → 37 → 14 → 183 → 124 → 122 → 98 → 67 → 65 | **326** |

## Interview Questions

> [!question]- Why is disk scheduling needed?
> On an HDD, seek time dominates access time. Ordering pending requests to reduce arm movement increases throughput and lowers average response time.

> [!question]- Which disk scheduling algorithm can cause starvation?
> SSTF: requests far from the head can wait indefinitely if new requests keep arriving near the current position.

> [!question]- Does disk scheduling matter for SSDs?
> Much less: SSDs have no seek or rotational delay, so reordering by position gains nothing. OSes use simple FIFO-like or fairness-oriented schedulers for them.

---
[[os-129-disk-access-time|← Prev]] · [[00-os-index|Operating Systems]] · [[os-131-fcfs-disk-scheduling|Next →]]
