---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 129
title: "Disk Access Time"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# Disk Access Time

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> The time to read or write a block on an HDD is the **disk access time**: **seek time** (move the arm to the right track) + **rotational latency** (wait for the sector to come under the head) + **transfer time** (read the data), plus any controller overhead. Seek and rotation dominate, which is why disk scheduling tries to minimise head movement.

## Key Points

- **Seek time:** arm movement; average 3–10 ms.
- **Rotational latency:** on average **half a rotation**: `(1/2) × (60 / RPM)` seconds.
- **Transfer time:** `bytes to transfer / transfer rate`, or (sectors read / sectors per track) × rotation time.
- **Access time = seek + rotational latency + transfer (+ controller overhead + queueing).**
- At 7200 RPM one rotation = 60/7200 s = **8.33 ms**, so average latency = **4.17 ms**.
- Sequential reads skip the seek and most of the rotation for every block after the first.

## Example

**Given:** 7200 RPM, average seek 5 ms, transfer rate 100 MB/s, controller overhead 0.1 ms. Read one 4 KB block.

| Component | Calculation | Time |
|---|---|---|
| Rotation time | 60 / 7200 s | 8.33 ms |
| Avg rotational latency | 8.33 / 2 | **4.17 ms** |
| Seek | given | **5 ms** |
| Transfer | 4096 B / 100,000,000 B/s | **0.041 ms** |
| Controller | given | **0.1 ms** |
| **Total** | 5 + 4.17 + 0.041 + 0.1 | **≈ 9.31 ms** |

The 4 KB transfer itself is under 1% of the total: almost all the time goes to mechanical delays.

## Interview Questions

> [!question]- What are the components of disk access time?
> Seek time, rotational latency and transfer time, plus controller overhead and any queueing delay.

> [!question]- What is the average rotational latency of a 15,000 RPM disk?
> One rotation is 60/15000 s = 4 ms, so the average latency (half a rotation) is 2 ms.

> [!question]- Why is transferring a large sequential file much faster per byte than random small reads?
> The seek and rotational delay are paid once at the start; after that the head reads consecutive sectors at full transfer rate. Random reads pay the mechanical delays for every block.

---
[[os-128-disk-structure-tracks-sectors-cylinders-blocks-and-pages|← Prev]] · [[00-os-index|Operating Systems]] · [[os-130-disk-scheduling-algorithms|Next →]]
