---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 134
title: "LOOK and C-LOOK Disk Scheduling"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# LOOK and C-LOOK Disk Scheduling

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> **LOOK** and **C-LOOK** are the practical versions of SCAN and C-SCAN. Instead of travelling to the **physical end** of the disk, the head only goes as far as the **last request** in the current direction before reversing (LOOK) or jumping back to the farthest request at the other end (C-LOOK).

## Key Points

- LOOK: reverse at the last pending request, not at cylinder 0 or 199.
- C-LOOK: after the last request in one direction, jump to the farthest pending request at the other end and continue in the same direction.
- Less head movement than SCAN / C-SCAN; same fairness benefits.
- The variants most often used in practice among the classic algorithms.
- As with C-SCAN, whether the C-LOOK jump counts depends on convention.

## Example

Request queue `98, 183, 37, 122, 14, 124, 65, 67`, head at **53**, cylinders 0–199. Head moving **toward 0** first.

**LOOK:** 53 → 37 → 14 → 65 → 67 → 98 → 122 → 124 → 183 → total **208** cylinders (SCAN: 236).

![[disk-e8dd00b3.svg]]

**C-LOOK:** 53 → 37 → 14 → 183 → 124 → 122 → 98 → 67 → 65 → total **326** cylinders, counting the 14 → 183 jump (157 without it).

![[disk-572a5083.svg]]

## Interview Questions

> [!question]- How does LOOK differ from SCAN?
> LOOK only travels as far as the last pending request in each direction before reversing, while SCAN always goes to the physical end of the disk.

> [!question]- How does C-LOOK work?
> It serves requests in one direction up to the last one, then jumps directly to the farthest request at the other end (not the disk edge) and continues serving in the same direction.

> [!question]- Which is better in practice, SCAN or LOOK?
> LOOK, because it avoids pointless travel to the disk edge when no requests are there, reducing total head movement with the same fairness.

---
[[os-133-scan-and-c-scan-disk-scheduling|← Prev]] · [[00-os-index|Operating Systems]] · [[os-135-raid-in-operating-system|Next →]]
