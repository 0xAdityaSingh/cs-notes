---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 78
title: "Memory-Mapped Files and mmap"
difficulty: Pro
tags: [os, os-module-8]
status: todo
---
# Memory-Mapped Files and mmap

<span class="badge pro">Pro</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> **Memory-mapped files** let a process map a **file directly into its address space** with `mmap()`. Reading or writing that memory reads or writes the file: the OS loads pages **on demand** through page faults and writes dirty pages back. With `MAP_SHARED`, several processes mapping the same file share the same pages.

## Key Points

- `mmap(addr, len, prot, flags, fd, offset)` returns a pointer to the mapped region.
- `MAP_SHARED`: changes are visible to others and written to the file. `MAP_PRIVATE`: copy-on-write, changes stay private.
- `MAP_ANONYMOUS`: memory not backed by a file (used by `malloc` for large blocks).
- Avoids `read()`/`write()` copies between kernel and user buffers; good for large files and random access.
- `msync()` forces dirty pages to disk; `munmap()` removes the mapping.
- Used for shared libraries, databases (LMDB, older MongoDB) and fast file I/O.

## Example

```c
int fd = open("data.bin", O_RDWR);
struct stat st; fstat(fd, &st);
char* p = mmap(NULL, st.st_size, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
p[0] = 'X';                  // writes to the file through memory
msync(p, st.st_size, MS_SYNC);
munmap(p, st.st_size);
```

## Interview Questions

> [!question]- What is a memory-mapped file?
> A file mapped into a process's virtual address space so that memory accesses to that region translate into file reads and writes, with paging handled by the OS.

> [!question]- MAP_SHARED vs MAP_PRIVATE?
> With MAP_SHARED, writes go to the underlying file and are visible to other processes mapping it. With MAP_PRIVATE, writes trigger copy-on-write and stay private to the process.

> [!question]- When is mmap better than read/write?
> For large files, random access, or sharing data between processes: it avoids extra copies and lets the OS page data in lazily.

---
[[os-077-shared-memory|← Prev]] · [[00-os-index|Operating Systems]] · [[os-079-signals-in-operating-systems|Next →]]
