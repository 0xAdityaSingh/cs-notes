---
course: Operating Systems
module: 5
module_name: "Threads and Multithreading in Operating System"
order: 30
title: "What Memory Is Shared Between Threads?"
difficulty: Core
tags: [os, os-module-5]
status: todo
---
# What Memory Is Shared Between Threads?

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 5: Threads and Multithreading in Operating System</span>

> [!abstract] Concept
> All threads in a process share the **same address space**, so most memory is shared. What's private to each thread is its **stack** (locals, function call frames), its **registers** (including the program counter and stack pointer), and any **thread-local storage**.

## Key Points

- **Shared:** code (text), global and static variables, heap, open file descriptors, current working directory, signal handlers.
- **Private:** stack, registers / program counter, thread ID, signal mask, `errno`, thread-local storage.
- A pointer to one thread's stack variable *can* be passed to another (same address space), which is dangerous if the frame returns.
- Shared heap and globals → need locks or atomics to avoid **race conditions**.
- `thread_local` (C++) / `__thread` (GCC) gives each thread its own copy of a variable.

## Example

![[layers-47f0b862.svg]]

## Interview Questions

> [!question]- What do threads of the same process share?
> Code, global and static data, the heap, open files, and other process-wide resources like the working directory and signal handlers.

> [!question]- What is private to each thread?
> Its stack, registers (including the program counter and stack pointer), thread ID, signal mask and thread-local storage.

> [!question]- Why do shared globals need synchronization?
> Several threads can read and modify them at the same time; without locks or atomics, interleaved updates cause race conditions and corrupted data.

---
[[os-029-threads-vs-processes|← Prev]] · [[00-os-index|Operating Systems]] · [[os-031-user-level-threads-vs-kernel-level-threads|Next →]]
