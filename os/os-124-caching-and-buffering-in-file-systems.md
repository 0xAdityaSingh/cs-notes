---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 124
title: "Caching and Buffering in File Systems"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# Caching and Buffering in File Systems

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> Disk I/O is slow, so the OS keeps recently used file data in RAM. The **page cache** (also called the buffer cache) holds file pages so repeated reads hit memory. **Buffering** holds data temporarily during transfers to smooth speed differences, and **write-back** caching delays writes so many small writes become fewer large ones.

## Key Points

- **Page cache:** unused RAM caches file pages; reads served from memory after the first access (`free -h` shows it as buff/cache).
- **Read-ahead:** on sequential access, the OS prefetches the next blocks before they're requested.
- **Write-through:** write to the cache and the disk immediately; safe but slow.
- **Write-back (delayed write):** write to the cache, flush later; fast, but recent writes are lost if power fails before flushing.
- `fsync(fd)` forces a file's dirty data to stable storage; databases call it on commit.
- **Unified buffer cache:** `mmap` and `read()` share the same cached pages, avoiding double caching.
- Replacement in the cache uses LRU-like policies (Linux: active / inactive lists).

## Example

```mermaid
sequenceDiagram
    participant App
    participant Cache as Page cache (RAM)
    participant Disk
    App->>Cache: write(fd, data)
    Cache-->>App: returns immediately (page marked dirty)
    Note over Cache: later: flusher thread or fsync()
    Cache->>Disk: write dirty pages back
    App->>Cache: read(fd)
    Cache-->>App: served from RAM (cache hit)
```

## Interview Questions

> [!question]- What is the page cache?
> A region of RAM where the kernel keeps recently accessed file pages, so subsequent reads and writes can be served from memory instead of disk.

> [!question]- Write-through vs write-back caching?
> Write-through writes every update to disk immediately (safe, slow). Write-back updates only the cache and writes dirty data to disk later (fast, but data can be lost on a crash).

> [!question]- Why do databases call fsync()?
> Because write() only puts data in the page cache. fsync() forces it to stable storage, so a committed transaction survives a crash or power loss.

---
[[os-123-free-space-management|← Prev]] · [[00-os-index|Operating Systems]] · [[os-125-journaling-and-crash-consistency|Next →]]
