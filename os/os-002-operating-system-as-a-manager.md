---
course: Operating Systems
module: 1
module_name: "Operating System Basics and OS Introduction"
order: 2
title: "Operating System as a Manager"
difficulty: Basic
tags: [os, os-module-1]
status: todo
---
# Operating System as a Manager

<span class="badge basic">Basic</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 1: Operating System Basics and OS Introduction</span>

> [!abstract] Concept
> The OS acts as a **resource manager**. The machine has a limited CPU, memory, storage and devices, and many programs want them at once. The OS decides **who gets what, when, and for how long**, and takes it back when they're done.

## Key Points

- **CPU manager:** the scheduler picks which process runs next and for how long.
- **Memory manager:** allocates RAM to processes, tracks free memory, and uses virtual memory to give each process its own view.
- **File/storage manager:** organises data into files and directories and controls access to them.
- **Device manager:** drivers and I/O scheduling share devices like disks, keyboards and network cards.
- **Security manager:** authenticates users and enforces permissions.
- Two views of an OS: a **resource allocator** (manager) and a **control program** (prevents misuse and errors).

## Example

```mermaid
flowchart TD
    A[Applications] --> OS
    subgraph OS[Operating System: resource manager]
        CPU[CPU scheduling]
        MEM[Memory]
        FS[Files]
        IO[I/O devices]
    end
    OS --> H[Hardware]
```

## Interview Questions

> [!question]- Which resources does an OS manage?
> CPU time, main memory, secondary storage (files), I/O devices, and also network and security resources such as users and permissions.

> [!question]- What does 'OS as a resource allocator' mean?
> When multiple programs compete for limited resources, the OS decides how to allocate them fairly and efficiently, and reclaims them when programs finish.

> [!question]- What does 'OS as a control program' mean?
> The OS supervises program execution to prevent errors and improper use of the computer, e.g. stopping a program from accessing another's memory.

---
[[os-001-why-do-we-need-an-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-003-what-happens-when-we-open-an-app|Next →]]
