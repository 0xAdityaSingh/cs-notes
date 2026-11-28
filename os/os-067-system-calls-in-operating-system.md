---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 67
title: "System Calls in Operating System"
difficulty: Core
tags: [os, os-module-8]
status: todo
---
# System Calls in Operating System

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> A **system call** is the programmatic way a user program asks the **kernel** for a service it can't do itself, like reading a file, creating a process or sending network data. It's the **controlled entry point** from user mode into kernel mode.

## Key Points

- Usually called via a library wrapper (`read()` in libc → the `syscall` instruction).
- Mechanism: put the syscall number and arguments in registers → execute a **trap** instruction (`syscall` / `int 0x80` / `svc`) → CPU switches to kernel mode → kernel looks up the **system call table** → runs the handler → returns to user mode.
- Argument passing: registers, a memory block pointed to by a register, or the stack.
- Costly compared to a function call (mode switch, cache/TLB effects), so libraries buffer I/O (`printf` vs `write`).
- `strace` (Linux) shows every system call a program makes.

## Example

```mermaid
sequenceDiagram
    participant App as Program (user mode)
    participant Lib as libc wrapper
    participant K as Kernel
    App->>Lib: read(fd, buf, n)
    Lib->>K: syscall instruction (number 0 on x86-64 Linux)
    K->>K: syscall table → sys_read()
    K-->>Lib: bytes read / error
    Lib-->>App: return value (errno set on error)
```

## Interview Questions

> [!question]- What is a system call?
> A request from a user program to the kernel for a privileged service, made through a controlled trap that switches the CPU from user mode to kernel mode.

> [!question]- Walk through how a system call is executed.
> The program calls a library wrapper, which places the syscall number and arguments in registers and executes a trap instruction. The CPU switches to kernel mode and jumps to the syscall handler, which indexes the system call table, runs the service, places the result in a register and returns to user mode.

> [!question]- Why are system calls slower than normal function calls?
> They require a mode switch, saving and restoring state, argument validation and possibly cache and TLB pollution, which costs far more than a plain call instruction.

---
[[os-066-debugging-concurrency-bugs|← Prev]] · [[00-os-index|Operating Systems]] · [[os-068-types-of-system-calls|Next →]]
