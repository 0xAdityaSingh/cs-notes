---
course: Operating Systems
module: 1
module_name: "Operating System Basics and OS Introduction"
order: 3
title: "What Happens When We Open an App?"
difficulty: Basic
tags: [os, os-module-1]
status: todo
---
# What Happens When We Open an App?

<span class="badge basic">Basic</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 1: Operating System Basics and OS Introduction</span>

> [!abstract] Concept
> Opening an app (double-click or tap) kicks off a chain of OS work: the shell asks the OS to **create a process**, the OS **loads the program** from disk into memory, sets up its address space, and the **scheduler** gives it the CPU.

## Key Points

- The shell / launcher makes a system call (e.g. `fork` + `exec` on Linux, `CreateProcess` on Windows).
- The OS creates a **PCB** (process control block) and a fresh **virtual address space**.
- The **loader** reads the executable file (ELF/PE), maps code and data into memory, and loads shared libraries.
- The OS sets up the **stack**, the **heap**, and the program's arguments and environment.
- The process is put in the **ready queue**; when scheduled, the CPU jumps to the program's entry point.
- Pages are often loaded lazily (**demand paging**), so startup doesn't read the entire file.

## Example

```mermaid
flowchart TD
    A[Click the app icon] --> B["Shell calls fork() + exec()"]
    B --> C[OS creates a PCB and an address space]
    C --> D[Loader maps code/data and links libraries]
    D --> E[Stack and heap set up]
    E --> F[Process joins the ready queue]
    F --> G["Scheduler dispatches it: main() runs"]
```

## Interview Questions

> [!question]- Walk through what happens when you open an application.
> The launcher makes a process-creation system call; the OS allocates a PCB and address space; the loader maps the executable and its libraries into memory; the OS sets up the stack and heap; the process joins the ready queue and is dispatched by the scheduler to run from its entry point.

> [!question]- What is a loader?
> The part of the OS that reads an executable from disk, maps its segments into memory, resolves dynamic libraries, and prepares the process to start.

> [!question]- Why doesn't the OS load the whole program into RAM at once?
> With demand paging, pages are loaded only when first accessed. That makes startup faster and saves memory for code that is never used.

---
[[os-002-operating-system-as-a-manager|← Prev]] · [[00-os-index|Operating Systems]] · [[os-004-how-many-apps-run-at-the-same-time|Next →]]
