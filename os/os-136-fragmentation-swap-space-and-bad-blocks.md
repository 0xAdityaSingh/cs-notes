---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 136
title: "Fragmentation, Swap Space, and Bad Blocks"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# Fragmentation, Swap Space, and Bad Blocks

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> Three practical storage issues: **disk fragmentation** (a file's blocks scattered across the disk, slowing sequential reads on HDDs), **swap space** (disk area used as overflow for RAM pages), and **bad blocks** (sectors that can no longer store data reliably and must be remapped).

## Key Points

- **Fragmentation:** happens as files grow, shrink and get deleted. Hurts HDDs (more seeks); barely matters on SSDs.
- Fixes: **defragmentation**, extent-based allocation, delayed allocation (ext4, XFS), leaving free space.
- **Swap space:** a dedicated partition or a swap file; used for evicted anonymous pages.
- Swap sizing: rules of thumb (e.g. equal to RAM) are outdated; size for hibernation or memory-pressure headroom.
- **Bad blocks:** detected by ECC errors or drive self-tests (SMART).
- Modern drives **remap** bad sectors to **spare sectors** transparently (sector sparing / slipping).
- The OS / file system can also keep a bad-block list (`badblocks`, `e2fsck -c`).

## Example

```mermaid
flowchart LR
    R[Read sector 500] --> E{ECC error?}
    E -->|No| OK[Return data]
    E -->|Yes, correctable| OK
    E -->|Yes, unrecoverable| M[Drive marks sector bad]
    M --> S[Remap LBA 500 to a spare sector]
    S --> W[Future I/O to LBA 500 goes to the spare]
```

## Interview Questions

> [!question]- Why does fragmentation hurt HDDs more than SSDs?
> On an HDD each fragment may need a separate seek and rotational delay. An SSD has no mechanical delays, so scattered blocks cost almost nothing extra (and defragmenting an SSD only adds wear).

> [!question]- What is swap space used for?
> It holds pages evicted from RAM, mostly anonymous memory like heap and stack, so the system can run workloads whose memory exceeds physical RAM, and for hibernation.

> [!question]- How are bad sectors handled?
> The drive's ECC detects errors. Unrecoverable sectors are remapped by the drive controller to spare sectors, so the logical address keeps working; the file system can also record bad blocks and avoid them.

---
[[os-135-raid-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-137-device-drivers-in-operating-system|Next →]]
