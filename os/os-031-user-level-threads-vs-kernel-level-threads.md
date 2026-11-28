---
course: Operating Systems
module: 5
module_name: "Threads and Multithreading in Operating System"
order: 31
title: "User-Level Threads vs Kernel-Level Threads"
difficulty: Core
tags: [os, os-module-5]
status: todo
---
# User-Level Threads vs Kernel-Level Threads

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 5: Threads and Multithreading in Operating System</span>

> [!abstract] Concept
> **User-level threads (ULTs)** are managed by a library in user space; the kernel only sees one process. **Kernel-level threads (KLTs)** are managed and scheduled by the OS kernel itself. ULTs are faster to create and switch, but KLTs can run in parallel on multiple cores and don't all block when one does a blocking system call.

## Key Points

- **ULT pros:** no kernel involvement → very fast creation and switching; custom scheduling; portable.
- **ULT cons:** one blocking system call blocks **all** threads of the process; no true parallelism on multicore.
- **KLT pros:** true parallelism; one thread blocking doesn't block others.
- **KLT cons:** slower; creation and switching need system calls.
- Linux pthreads are kernel-level (1:1). Green threads and early Java threads were user-level. Go goroutines use an M:N hybrid.

## Example

| | User-level | Kernel-level |
|---|---|---|
| Managed by | User library | OS kernel |
| Kernel aware? | No | Yes |
| Switch cost | Very low | Higher |
| Blocking syscall | Blocks all threads | Blocks only that thread |
| Multicore parallelism | No | Yes |

## Interview Questions

> [!question]- Difference between user-level and kernel-level threads?
> User-level threads are managed entirely by a user-space library and are invisible to the kernel; kernel-level threads are created, scheduled and managed by the OS.

> [!question]- Why does a blocking system call block all user-level threads?
> The kernel sees only one schedulable entity (the process). When it blocks, the kernel blocks the whole process, including all its user-level threads.

> [!question]- Which is faster to context-switch, and why?
> User-level threads, because switching happens in user space without a mode switch or kernel involvement.

---
[[os-030-what-memory-is-shared-between-threads|← Prev]] · [[00-os-index|Operating Systems]] · [[os-032-multithreading-models-in-os|Next →]]
