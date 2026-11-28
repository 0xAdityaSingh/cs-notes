---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 125
title: "Journaling and Crash Consistency"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# Journaling and Crash Consistency

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> A single file operation (e.g. appending to a file) updates **several on-disk structures**: the data block, the inode and the free-space bitmap. A crash midway leaves them **inconsistent**. **Journaling** fixes this by first writing the intended changes to a **log (journal)**, then applying them; after a crash the OS **replays** or discards journal entries instead of scanning the whole disk.

## Key Points

- Without journaling: run `fsck` after a crash, scanning all metadata, which takes very long on large disks.
- Journal write sequence: **journal write** (describe changes) → **commit record** → **checkpoint** (write to final locations) → free the journal space.
- Crash before commit → transaction ignored. Crash after commit → replay it on mount.
- **Data journaling:** log data and metadata (safest, slowest). **Ordered mode** (ext4 default): write data first, journal only metadata. **Writeback mode:** metadata only, no ordering.
- Alternatives: **copy-on-write file systems** (ZFS, Btrfs, APFS) never overwrite live data, and **log-structured** file systems write everything as a log.
- Journaling guarantees **file system consistency**, not that the latest application data survived (use `fsync` for that).

## Example

```mermaid
sequenceDiagram
    participant FS as File system
    participant J as Journal
    participant D as Final disk locations
    FS->>J: 1. write transaction (inode, bitmap, data block)
    FS->>J: 2. write commit record
    FS->>D: 3. checkpoint: write changes in place
    FS->>J: 4. mark transaction free
    Note over J,D: Crash after step 2: replay the journal on mount. Crash before step 2: discard it.
```

## Interview Questions

> [!question]- What is journaling in file systems?
> Recording intended metadata (and optionally data) changes in a log before applying them to their final locations, so after a crash the file system can be made consistent quickly by replaying or discarding log entries.

> [!question]- Why is journaling faster to recover than fsck?
> fsck must scan every inode and bitmap on the disk. Journal recovery only replays the small set of transactions recorded since the last checkpoint.

> [!question]- What is ordered mode in ext4?
> Only metadata is journaled, but data blocks are written to disk before the metadata that refers to them is committed, so files never point to garbage after a crash.

---
[[os-124-caching-and-buffering-in-file-systems|← Prev]] · [[00-os-index|Operating Systems]] · [[os-126-backup-recovery-and-network-file-systems|Next →]]
