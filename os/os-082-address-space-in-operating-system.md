---
course: Operating Systems
module: 9
module_name: "Memory Management in Operating System"
order: 82
title: "Address Space in Operating System"
difficulty: Core
tags: [os, os-module-9]
status: todo
---
# Address Space in Operating System

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 9: Memory Management in Operating System</span>

> [!abstract] Concept
> An **address space** is the range of **virtual addresses** a process can use. Every process gets its **own** address space that looks like it starts at 0 and owns the whole memory, while the OS and hardware map it onto real physical memory behind the scenes. This gives **isolation**, **simplicity** and the ability to use more memory than physically exists.

## Key Points

- Size is set by the architecture: 32-bit → 4 GB; 64-bit x86 currently uses 48 bits → 256 TB.
- Split into **user space** and **kernel space** (the kernel is mapped into every process but protected).
- Contains code, data, heap, memory-mapped regions (libraries, files) and stack(s).
- Not all of it is backed by physical memory: only pages actually used.
- Translation from virtual to physical is done by the **MMU** using page tables.

## Example

![[layers-ab2df82f.svg]]

## Interview Questions

> [!question]- What is an address space?
> The set of virtual addresses a process can reference. Each process has its own, which the OS maps to physical memory.

> [!question]- Why give each process its own address space?
> Isolation (a process can't touch others' memory), simplicity (every program can assume the same layout), and flexibility (the OS can place, move or swap pages without the program knowing).

> [!question]- Is the kernel part of a process's address space?
> On most systems, yes: the kernel is mapped into the upper part of every address space, protected so that only kernel mode can access it. This makes system calls cheaper.

---
[[os-081-ipc-decision-guide|← Prev]] · [[00-os-index|Operating Systems]] · [[os-083-stack-heap-code-and-data-segments|Next →]]
