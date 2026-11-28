---
course: Operating Systems
module: 1
module_name: "Operating System Basics and OS Introduction"
order: 5
title: "OS and Protection"
difficulty: Basic
tags: [os, os-module-1]
status: todo
---
# OS and Protection

<span class="badge basic">Basic</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 1: Operating System Basics and OS Introduction</span>

> [!abstract] Concept
> **Protection** keeps processes from interfering with each other and with the OS. The CPU supports at least two modes: **user mode** (restricted) and **kernel mode** (full access). Applications run in user mode and must ask the kernel, via **system calls**, to do privileged things like I/O.

## Key Points

- **Dual-mode operation:** a mode bit in the CPU says whether privileged instructions are allowed.
- Privileged instructions (I/O, changing page tables, disabling interrupts) trap if run in user mode.
- **Memory protection:** each process has its own address space; the MMU blocks access outside it.
- **CPU protection:** a hardware **timer** interrupt ensures a process can't hog the CPU forever.
- **System calls** are the controlled gate from user mode into kernel mode.
- Higher-level protection: users, file permissions, access control lists.

## Example

```mermaid
sequenceDiagram
    participant App as App (user mode)
    participant K as Kernel (kernel mode)
    App->>K: read() system call: trap, mode bit = 0
    K->>K: check permissions, do the I/O
    K-->>App: return: mode bit = 1
```

## Interview Questions

> [!question]- What is dual-mode operation?
> The CPU runs in either user mode or kernel mode. Privileged instructions run only in kernel mode; user programs switch into kernel mode only through system calls, interrupts or exceptions.

> [!question]- Why is a timer needed for protection?
> Without a timer interrupt, a program in an infinite loop could keep the CPU forever. The timer guarantees the OS regains control periodically.

> [!question]- How does the OS stop one process reading another's memory?
> Each process gets its own virtual address space. The MMU translates addresses using per-process page tables, and any access outside the allowed pages causes a fault.

---
[[os-004-how-many-apps-run-at-the-same-time|← Prev]] · [[00-os-index|Operating Systems]] · [[os-006-process-basics|Next →]]
