---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 127
title: "HDD vs SSD"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# HDD vs SSD

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> A **hard disk drive (HDD)** stores data magnetically on **spinning platters** read by a **moving arm**, so every access pays for mechanical motion. A **solid-state drive (SSD)** stores data in **NAND flash** chips with no moving parts, so random access is orders of magnitude faster. The OS treats both as block devices, but tunes scheduling, caching and wear differently.

## Key Points

- HDD latency is dominated by **seek time** and **rotational latency** (milliseconds); SSD random reads take tens of **microseconds**.
- HDD sequential and random performance differ hugely; SSD random I/O is nearly as fast as sequential.
- SSDs read and write in **pages** (4–16 KB) but erase in **blocks** (hundreds of pages), so they can't overwrite in place.
- The SSD's **Flash Translation Layer (FTL)** remaps writes, does **garbage collection** and **wear levelling** (cells survive limited program/erase cycles).
- The OS sends **TRIM/discard** so the SSD knows which blocks are free.
- HDDs are cheaper per GB and good for bulk storage; SSDs win on latency, power and shock resistance.
- Disk scheduling (SCAN, LOOK…) matters for HDDs; SSDs usually use a simple FIFO-style (`none`/`mq-deadline`) scheduler.

## Example

| | HDD | SSD |
|---|---|---|
| Storage medium | Magnetic platters | NAND flash |
| Moving parts | Yes (platters, arm) | No |
| Random read latency | ~5–10 ms | ~50–100 µs |
| Sequential throughput | ~100–250 MB/s | ~500 MB/s (SATA) to 7+ GB/s (NVMe) |
| Overwrite in place | Yes | No (erase block first) |
| Wear | Mechanical failure | Limited P/E cycles per cell |
| Cost per GB | Low | Higher |

## Interview Questions

> [!question]- Why are SSDs faster than HDDs for random access?
> An HDD must physically move its arm to the right track (seek) and wait for the sector to rotate under the head, which takes milliseconds. An SSD has no moving parts and reads any flash page electronically in microseconds.

> [!question]- What is wear levelling?
> Flash cells endure a limited number of program/erase cycles, so the SSD's controller spreads writes evenly across all blocks instead of repeatedly rewriting the same physical cells.

> [!question]- What is TRIM and why does the OS send it?
> TRIM tells the SSD which logical blocks the file system no longer uses. The SSD can then erase them during garbage collection instead of copying stale data around, keeping write performance and lifespan up.

---
[[os-126-backup-recovery-and-network-file-systems|← Prev]] · [[00-os-index|Operating Systems]] · [[os-128-disk-structure-tracks-sectors-cylinders-blocks-and-pages|Next →]]
