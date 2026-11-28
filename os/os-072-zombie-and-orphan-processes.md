---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 72
title: "Zombie and Orphan Processes"
difficulty: Core
tags: [os, os-module-8]
status: todo
---
# Zombie and Orphan Processes

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> A **zombie** process has **finished executing** but still has an entry in the process table because its **parent hasn't called `wait()`** to read its exit status. An **orphan** process is still **running** but its **parent has exited**; it gets adopted by `init` / `systemd` (PID 1), which reaps it when it ends.

## Key Points

- Zombie: state `Z` / `<defunct>` in `ps`; uses no memory or CPU, only a PID and a process-table slot.
- Many zombies can exhaust PIDs. Fix: the parent calls `wait()`, handles `SIGCHLD`, or sets `SIGCHLD` to `SIG_IGN`.
- You can't `kill` a zombie; it's already dead. Kill or fix its **parent** instead.
- Orphans are harmless: PID 1 adopts them and reaps them.
- Double-fork trick: daemons intentionally become orphans so init reaps them.

## Example

```mermaid
stateDiagram-v2
    direction LR
    Running --> Zombie: child exits, parent hasn't waited
    Zombie --> Reaped: parent calls wait()
    Running --> Orphan: parent exits first
    Orphan --> Reaped: adopted by PID 1, which waits on it
```

## Interview Questions

> [!question]- What is a zombie process?
> A process that has terminated but whose parent hasn't yet called wait() to collect its exit status, so its process-table entry remains.

> [!question]- What is an orphan process?
> A process whose parent has terminated while it's still running. It's re-parented to init/systemd (PID 1), which will reap it.

> [!question]- How do you get rid of zombie processes?
> Make the parent reap them (wait/waitpid, typically in a SIGCHLD handler). If the parent is buggy, killing the parent makes the zombies orphans, and init reaps them.

---
[[os-071-program-loading-linking-and-dynamic-libraries|← Prev]] · [[00-os-index|Operating Systems]] · [[os-073-daemon-processes|Next →]]
