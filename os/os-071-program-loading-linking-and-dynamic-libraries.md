---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 71
title: "Program Loading, Linking, and Dynamic Libraries"
difficulty: Core
tags: [os, os-module-8]
status: todo
---
# Program Loading, Linking, and Dynamic Libraries

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> Source code goes through **compiling**, **linking** and **loading** before it runs. The **linker** combines object files and libraries and resolves symbol references. The **loader** puts the executable into memory. Libraries can be linked **statically** (copied into the executable) or **dynamically** (shared `.so` / `.dll` files loaded at run time).

## Key Points

- Pipeline: `.c` → compiler → `.o` (object file) → linker → executable → loader → process.
- **Static linking:** library code is copied in. Bigger binaries, no runtime dependencies, faster startup.
- **Dynamic linking:** the executable references shared libraries; the **dynamic linker** (`ld.so`) maps them at startup or lazily (via the PLT/GOT).
- Shared libraries save memory (one copy shared by all processes) and can be updated without relinking.
- **Dynamic loading:** load libraries on demand while running (`dlopen` / `LoadLibrary`), e.g. plugins.
- **Relocation:** adjusting addresses for where code ends up in memory; **position-independent code (PIC)** avoids most of it.

## Example

```mermaid
flowchart LR
    A[main.c] -->|compile| B[main.o]
    L[libm.so] -.->|referenced| C
    B -->|link| C[a.out]
    C -->|loader + ld.so| D[Process in memory]
    L -->|mapped at run time| D
```

## Interview Questions

> [!question]- Static vs dynamic linking?
> Static linking copies library code into the executable at build time (self-contained, larger). Dynamic linking resolves library references at load or run time against shared libraries (smaller binaries, shared memory, easier updates, but runtime dependencies).

> [!question]- What does the loader do?
> It reads the executable's headers, creates the address space, maps code and data segments, loads required shared libraries (via the dynamic linker), sets up the stack and jumps to the entry point.

> [!question]- What is dynamic loading?
> Loading a library only when the program explicitly asks for it at run time (dlopen/LoadLibrary), which is useful for plugins or optional features.

---
[[os-070-fork-exec-wait-and-exit|← Prev]] · [[00-os-index|Operating Systems]] · [[os-072-zombie-and-orphan-processes|Next →]]
