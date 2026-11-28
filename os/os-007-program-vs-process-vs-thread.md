---
course: Operating Systems
module: 2
module_name: "Process Management in Operating System"
order: 7
title: "Program vs. Process vs. Thread"
difficulty: Basic
tags: [os, os-module-2]
status: todo
---
# Program vs. Process vs. Thread

<span class="badge basic">Basic</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 2: Process Management in Operating System</span>

> [!abstract] Concept
> A **program** is a passive set of instructions stored on disk. A **process** is a running instance of a program, with its own memory and resources. A **thread** is a single flow of execution **inside** a process. Threads of one process share its memory but each has its own stack and registers.

## Key Points

- Program → stored file; Process → program + execution state; Thread → unit of CPU scheduling.
- Processes are **isolated**; threads in the same process **share** code, data, heap and open files.
- Each thread has its own **program counter, registers and stack**.
- Creating or switching threads is **cheaper** than processes (no address-space switch).
- A crash in one thread can bring down the whole process; a crashing process doesn't affect others.

## Example

| | Program | Process | Thread |
|---|---|---|---|
| Nature | Passive file | Active instance | Execution path in a process |
| Memory | None | Own address space | Shares process memory |
| Creation cost | n/a | High | Low |
| Isolation | n/a | Strong | Weak |

## Interview Questions

> [!question]- Difference between a program and a process?
> A program is static code on disk. A process is that code being executed, with a program counter, registers, memory and resources.

> [!question]- Difference between a process and a thread?
> A process has its own address space and resources; a thread is a lightweight execution unit within a process that shares the process's memory but has its own stack, registers and program counter.

> [!question]- Why are threads called lightweight processes?
> Creating, switching and communicating between threads doesn't require a new address space or IPC, so it is much cheaper than for processes.

---
[[os-006-process-basics|← Prev]] · [[00-os-index|Operating Systems]] · [[os-008-process-states-and-process-control-block|Next →]]
