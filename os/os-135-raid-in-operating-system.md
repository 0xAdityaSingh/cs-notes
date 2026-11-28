---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 135
title: "RAID in Operating System"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# RAID in Operating System

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> **RAID (Redundant Array of Independent Disks)** combines several disks into one logical unit for **performance** (striping), **reliability** (mirroring or parity), or both. Each RAID level is a different trade-off between speed, usable capacity and how many disk failures it survives.

## Key Points

- **RAID 0 (striping):** data split across disks. Fastest, full capacity, **no redundancy**: one failure loses everything.
- **RAID 1 (mirroring):** identical copies. Survives a disk failure; 50% capacity; fast reads.
- **RAID 5 (striping + distributed parity):** survives **1** failure; capacity (n − 1) disks; small writes pay a parity penalty.
- **RAID 6 (double parity):** survives **2** failures; capacity (n − 2) disks.
- **RAID 10 (1 + 0):** stripe across mirrored pairs. Fast and reliable; 50% capacity.
- Parity uses XOR: any missing block = XOR of the remaining blocks in the stripe.
- RAID is **not a backup**: deletions and corruption are replicated too.

## Example

| Level | Technique | Min disks | Usable capacity (n disks) | Failures tolerated |
|---|---|---|---|---|
| RAID 0 | Striping | 2 | n | 0 |
| RAID 1 | Mirroring | 2 | n / 2 (for pairs) | 1 per mirror |
| RAID 5 | Striping + parity | 3 | n − 1 | 1 |
| RAID 6 | Striping + double parity | 4 | n − 2 | 2 |
| RAID 10 | Mirrored pairs, striped | 4 | n / 2 | 1 per pair |

**Example:** 5 × 4 TB disks in RAID 5 → (5 − 1) × 4 = **16 TB** usable; in RAID 6 → **12 TB**.

```mermaid
flowchart LR
    subgraph R5["RAID 5 stripe across 3 disks"]
        A["Disk 1: A1"] --- B["Disk 2: A2"] --- C["Disk 3: Ap = A1 XOR A2"]
    end
```

## Interview Questions

> [!question]- Explain RAID 0, 1 and 5.
> RAID 0 stripes data across disks for speed with no redundancy. RAID 1 mirrors data on two disks for redundancy. RAID 5 stripes data with distributed parity, surviving one disk failure while using only one disk's worth of capacity for parity.

> [!question]- How does RAID 5 rebuild a failed disk?
> Each stripe's parity block is the XOR of its data blocks, so the missing block can be recomputed by XOR-ing the surviving blocks of that stripe.

> [!question]- Is RAID a backup?
> No. RAID protects against disk hardware failure, but accidental deletion, corruption, ransomware or controller failure affect all disks at once. You still need separate backups.

---
[[os-134-look-and-c-look-disk-scheduling|← Prev]] · [[00-os-index|Operating Systems]] · [[os-136-fragmentation-swap-space-and-bad-blocks|Next →]]
