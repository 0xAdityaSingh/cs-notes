---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 128
title: "Disk Structure: Tracks, Sectors, Cylinders, Blocks, and Pages"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# Disk Structure: Tracks, Sectors, Cylinders, Blocks, and Pages

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> An HDD is made of **platters**, each with two **surfaces** divided into concentric **tracks**. Each track is split into **sectors**, the smallest unit the hardware reads or writes. The set of tracks at the same arm position across all surfaces forms a **cylinder**. The OS groups sectors into **blocks**, and SSDs use their own units: **pages** (read/write) inside **erase blocks**.

## Key Points

- **Sector:** traditionally 512 bytes; modern drives use 4 KB (Advanced Format).
- **Track:** one ring on one surface. **Cylinder:** all tracks at the same radius on every surface, reachable without moving the arm.
- **Block / cluster:** the file system's allocation unit, one or more sectors (often 4 KB).
- Drives expose **Logical Block Addresses (LBA)**: a flat array of sectors; the drive maps LBAs to cylinder/head/sector internally.
- Outer tracks hold more sectors (zoned bit recording), so they transfer faster.
- Capacity = surfaces × tracks per surface × sectors per track × bytes per sector.
- SSD: **page** = read/program unit (4–16 KB), **block** = erase unit (e.g. 256 pages).

## Example

```mermaid
flowchart TD
    D[Disk] --> P[Platters]
    P --> S["Surfaces (2 per platter)"]
    S --> T["Tracks (concentric rings)"]
    T --> SE["Sectors (512 B or 4 KB)"]
    T -. "same radius on all surfaces" .-> C[Cylinder]
    SE --> B["File-system blocks (groups of sectors)"]
```

**Capacity numerical:** 8 platters (16 surfaces), 1024 tracks per surface, 256 sectors per track, 512 bytes per sector.
Capacity = 16 × 1024 × 256 × 512 = 2⁴ × 2¹⁰ × 2⁸ × 2⁹ = 2³¹ bytes = **2 GB**. There are **1024 cylinders**, each with 16 tracks.

## Interview Questions

> [!question]- What is a cylinder?
> The set of tracks at the same radius on all surfaces of the disk. They can all be read without moving the arm, so data placed in one cylinder avoids seeks.

> [!question]- Sector vs block?
> A sector is the smallest unit the disk hardware reads or writes (512 B or 4 KB). A block is the file system's allocation unit, made of one or more contiguous sectors.

> [!question]- How do you compute disk capacity?
> Surfaces × tracks per surface × sectors per track × bytes per sector.

---
[[os-127-hdd-vs-ssd|← Prev]] · [[00-os-index|Operating Systems]] · [[os-129-disk-access-time|Next →]]
