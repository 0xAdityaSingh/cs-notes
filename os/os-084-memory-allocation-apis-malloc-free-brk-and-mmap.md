---
course: Operating Systems
module: 9
module_name: "Memory Management in Operating System"
order: 84
title: "Memory Allocation APIs: malloc, free, brk, and mmap"
difficulty: Pro
tags: [os, os-module-9]
status: todo
---
# Memory Allocation APIs: malloc, free, brk, and mmap

<span class="badge pro">Pro</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 9: Memory Management in Operating System</span>

> [!abstract] Concept
> `malloc` and `free` are **C library** functions, not system calls. The allocator manages a pool of heap memory in user space and only asks the kernel for more when it runs out, using **`brk`/`sbrk`** (grow the heap's end) for small allocations and **`mmap`** (map fresh anonymous pages) for large ones.

## Key Points

- `malloc(n)`: find a free block of ≥ n bytes in the allocator's free lists; split it if bigger.
- `free(p)`: return the block to the free lists; **coalesce** with neighbouring free blocks.
- `brk` / `sbrk`: move the **program break** (end of the heap). Cheap, but only the top of the heap can be returned to the OS.
- `mmap(MAP_ANONYMOUS)`: used by glibc for allocations ≥ 128 KB (`M_MMAP_THRESHOLD`); freed with `munmap`, returned to the OS immediately.
- Allocators: glibc ptmalloc, jemalloc, tcmalloc (per-thread caches, size classes).
- Bugs: memory leaks, double free, use-after-free, buffer overflows corrupting allocator metadata.

## Example

```mermaid
flowchart TD
    A["malloc(n)"] --> B{Free block in allocator lists?}
    B -->|Yes| C[Return it, split if larger]
    B -->|No| D{n ≥ ~128 KB?}
    D -->|Yes| E["mmap() new anonymous pages"]
    D -->|No| F["brk()/sbrk(): extend the heap"]
    E --> C
    F --> C
```

## Interview Questions

> [!question]- Is malloc a system call?
> No. It's a C library function that manages heap memory in user space and only occasionally calls brk/sbrk or mmap to get more memory from the kernel.

> [!question]- When does malloc use mmap instead of brk?
> For large allocations (glibc's default threshold is 128 KB), so they can be returned to the OS independently with munmap when freed.

> [!question]- What happens on free()?
> The block is marked free and placed on the allocator's free lists, possibly merged with adjacent free blocks. It's usually not returned to the OS unless it was mmapped or sits at the top of the heap.

---
[[os-083-stack-heap-code-and-data-segments|← Prev]] · [[00-os-index|Operating Systems]] · [[os-085-logical-address-vs-physical-address-and-mmu|Next →]]
