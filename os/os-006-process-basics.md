---
course: Operating Systems
module: 2
module_name: "Process Management in Operating System"
order: 6
title: "Process Basics"
difficulty: Basic
tags: [os, os-module-2]
status: todo
---
# Process Basics

<span class="badge basic">Basic</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 2: Process Management in Operating System</span>

> [!abstract] Concept
> A **process** is a **program in execution**. It's the OS's unit of work: the program's code plus everything needed to run it, including its current position (program counter), registers, memory (stack, heap, data) and open files.

## Key Points

- A program is passive (a file on disk); a process is active (running, with state).
- Memory layout: **text** (code), **data** (globals), **heap** (dynamic), **stack** (function calls).
- Each process has a unique **PID** and is described by a **PCB**.
- Processes are isolated: separate address spaces, communicating only via IPC.
- One program can have many processes (e.g. several browser windows or tabs).

## Example

![[layers-1401393a.svg]]

## Interview Questions

> [!question]- What is a process?
> A program in execution: its code plus its current activity, i.e. program counter, registers, stack, heap, data section and OS resources like open files.

> [!question]- What are the sections of a process in memory?
> Text (code), data (initialised and uninitialised globals), heap (dynamically allocated memory) and stack (function frames, local variables, return addresses).

> [!question]- Can one program create multiple processes?
> Yes. Running the same executable twice creates two independent processes with separate memory and PIDs.

---
[[os-005-os-and-protection|← Prev]] · [[00-os-index|Operating Systems]] · [[os-007-program-vs-process-vs-thread|Next →]]
