---
course: Operating Systems
module: 2
module_name: "Process Management in Operating System"
order: 8
title: "Process States and Process Control Block"
difficulty: Core
tags: [os, os-module-2]
status: todo
---
# Process States and Process Control Block

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 2: Process Management in Operating System</span>

> [!abstract] Concept
> A process moves through **states** during its life, and the OS tracks everything about it in a **Process Control Block (PCB)**. The PCB is what lets the OS stop a process and later resume it exactly where it left off.

## Key Points

- **New:** being created.
- **Ready:** loaded in memory, waiting for the CPU.
- **Running:** executing on a CPU.
- **Waiting / Blocked:** waiting for I/O or an event.
- **Terminated:** finished; resources being reclaimed.
- Some systems add **suspended ready / suspended blocked** when a process is swapped out to disk.
- PCB contents: PID, state, program counter, CPU registers, scheduling info (priority), memory info (page tables), open files, accounting info.

## Example

```mermaid
stateDiagram-v2
    direction LR
    [*] --> New
    New --> Ready: admitted
    Ready --> Running: dispatch
    Running --> Ready: interrupt / time slice over
    Running --> Waiting: I/O or event wait
    Waiting --> Ready: I/O or event done
    Running --> Terminated: exit
    Terminated --> [*]
```

## Interview Questions

> [!question]- What are the states of a process?
> New, Ready, Running, Waiting (Blocked) and Terminated, plus Suspended Ready and Suspended Blocked in systems with swapping.

> [!question]- What is a PCB and what does it contain?
> The kernel data structure representing a process: PID, state, program counter, registers, scheduling information, memory-management information, list of open files, and accounting information.

> [!question]- Which transitions are triggered by the scheduler?
> Ready → Running (dispatch) and Running → Ready (preemption, e.g. time slice expired). Running → Waiting happens when the process requests I/O; Waiting → Ready when that I/O completes.

---
[[os-007-program-vs-process-vs-thread|← Prev]] · [[00-os-index|Operating Systems]] · [[os-009-process-creation-and-termination|Next →]]
