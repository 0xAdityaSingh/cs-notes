---
course: Operating Systems
module: 10
module_name: "Paging and Virtual Memory in Operating System"
order: 103
title: "Copy-on-Write and Lazy Allocation"
difficulty: Pro
tags: [os, os-module-10]
status: todo
---
# Copy-on-Write and Lazy Allocation

<span class="badge pro">Pro</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 10: Paging and Virtual Memory in Operating System</span>

> [!abstract] Concept
> **Copy-on-Write (COW)** lets processes **share the same physical pages** after `fork()` until one of them **writes**; only then is the page copied. **Lazy allocation** similarly gives a process address space immediately but assigns physical frames **only when pages are first touched**. Both avoid doing work that may never be needed.

## Key Points

- After `fork`, parent and child page tables point to the same frames, all marked **read-only**.
- A write triggers a **protection fault**; the kernel copies that page, maps the copy writable, and resumes.
- Makes `fork` + `exec` cheap: most pages are never copied before `exec` replaces them.
- Lazy allocation: `malloc`'d memory is backed by the shared **zero page** until written.
- Enables **overcommit**: the OS may promise more memory than exists; if it runs out, the **OOM killer** steps in (Linux).
- `vfork()` is an older alternative that shares memory without copying at all (the child must call exec or exit right away).

## Example

```mermaid
flowchart LR
    subgraph Before[After fork: shared, read-only]
        P1[Parent page 7] --> F[(Frame 20)]
        C1[Child page 7] --> F
    end
    subgraph After[Child writes to page 7]
        P2[Parent page 7] --> F2[(Frame 20)]
        C2[Child page 7] --> G[(Frame 31: private copy)]
    end
    Before --> After
```

## Interview Questions

> [!question]- What is copy-on-write?
> An optimisation where processes share the same physical pages, marked read-only, until one writes; the write triggers a fault and the kernel copies just that page for the writer.

> [!question]- Why is copy-on-write important for fork()?
> Without it, fork would copy the parent's entire memory, which is wasted when the child immediately calls exec. With COW, only pages actually written get copied.

> [!question]- What is lazy allocation and its risk?
> Physical frames are assigned only on first touch, which allows memory overcommit. The risk is that if many processes touch their memory at once, the system runs out and must kill processes (OOM killer).

---
[[os-102-page-fault-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-104-page-replacement-algorithms|Next →]]
