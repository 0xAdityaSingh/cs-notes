---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 113
title: "File System in Operating System"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# File System in Operating System

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> A **file system** is the part of the OS that organises data on storage into **files** and **directories**, keeps track of where each file's blocks live, and provides a uniform interface (`open`, `read`, `write`, `close`) regardless of the underlying device. It turns a raw array of disk blocks into named, persistent, protected data.

## Key Points

- Responsibilities: naming, directory structure, block allocation, free-space tracking, metadata, protection, consistency.
- Layered design: application → logical file system (metadata, directories) → file-organisation module (logical → physical blocks) → basic file system (buffers, caching) → device drivers → disk.
- On-disk structures: **boot block**, **superblock** (file system size, free counts), **inode / FCB table**, **data blocks**.
- In-memory structures: mount table, directory cache, system-wide **open-file table**, per-process **file descriptor table**.
- **VFS (Virtual File System)** layer lets one API cover ext4, XFS, NTFS, FAT, NFS, procfs.
- Examples: ext4, XFS, Btrfs (Linux), NTFS (Windows), APFS (macOS), FAT32/exFAT (USB drives).

## Example

```mermaid
flowchart TD
    A[Application: open, read, write] --> V[VFS: common interface]
    V --> E[ext4]
    V --> N[NFS]
    V --> X[XFS]
    E --> B[Buffer / page cache]
    X --> B
    B --> D[Device driver]
    D --> S[(Disk / SSD)]
```

## Interview Questions

> [!question]- What is a file system?
> The OS component that organises data on storage into files and directories, maps them to disk blocks, manages free space and metadata, and enforces access control.

> [!question]- What is the superblock?
> An on-disk structure holding file-system-wide metadata: total size, block size, number of free blocks and inodes, and pointers to other key structures. Its loss makes the file system unreadable, so copies are usually kept.

> [!question]- What is the Virtual File System (VFS)?
> A kernel abstraction layer that gives applications one set of file operations and dispatches them to the specific file system (ext4, NFS, FAT and so on) underneath.

---
[[os-112-frame-allocation-strategies|← Prev]] · [[00-os-index|Operating Systems]] · [[os-114-files-directories-and-paths|Next →]]
