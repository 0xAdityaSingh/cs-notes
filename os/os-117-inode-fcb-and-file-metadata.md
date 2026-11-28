---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 117
title: "Inode, FCB, and File Metadata"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# Inode, FCB, and File Metadata

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> Every file has a **File Control Block (FCB)** holding its **metadata**: permissions, owner, size, timestamps and the location of its data blocks. In UNIX file systems the FCB is called an **inode**. Notably, the inode does **not** store the file's name: names live in directory entries that point to the inode number.

## Key Points

- Inode contents: file type, permissions, owner UID/GID, size, link count, timestamps (`atime`, `mtime`, `ctime`), and **block pointers**.
- Classic ext2/ext3 inode: **12 direct** pointers, **1 single indirect**, **1 double indirect**, **1 triple indirect**.
- Small files are fast (direct pointers); large files are still supported through indirection.
- Inodes are numbered; `ls -i` shows the inode number, `stat` shows the metadata.
- A file system can run out of **inodes** even when it has free space (many tiny files).
- ext4 replaces indirect pointers with **extents** (start block + length) for large contiguous runs.

## Example

**Maximum file size**, 4 KB blocks and 4-byte block pointers, so one block holds 4096 / 4 = **1024** pointers:

| Pointer type | Blocks reachable | Data size |
|---|---|---|
| 12 direct | 12 | 48 KB |
| 1 single indirect | 1024 | 4 MB |
| 1 double indirect | 1024² = 1,048,576 | 4 GB |
| 1 triple indirect | 1024³ = 1,073,741,824 | 4 TB |

**Total ≈ 4 TB + 4 GB + 4 MB + 48 KB** (in practice capped by other limits, such as a 32-bit size field).

```mermaid
flowchart LR
    I[Inode] --> D["12 direct pointers"] --> DB[(data blocks)]
    I --> S[Single indirect] --> SB["block of 1024 pointers"] --> DB
    I --> DD[Double indirect] --> L1[pointer block] --> L2[pointer block] --> DB
    I --> T[Triple indirect] --> T1[pointer block] --> T2[pointer block] --> T3[pointer block] --> DB
```

## Interview Questions

> [!question]- What is an inode?
> The UNIX file control block: an on-disk structure storing a file's metadata (type, permissions, owner, size, timestamps, link count) and pointers to its data blocks. It doesn't store the filename.

> [!question]- Where is a file's name stored if not in the inode?
> In directory entries, which map names to inode numbers. That's why one inode can have several names (hard links).

> [!question]- With 4 KB blocks and 4-byte pointers, how much data can a single indirect block address?
> One block holds 1024 pointers, each to a 4 KB block, so 1024 × 4 KB = 4 MB.

---
[[os-116-file-access-methods|← Prev]] · [[00-os-index|Operating Systems]] · [[os-118-hard-link-vs-soft-link|Next →]]
