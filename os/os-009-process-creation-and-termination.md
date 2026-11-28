---
course: Operating Systems
module: 2
module_name: "Process Management in Operating System"
order: 9
title: "Process Creation and Termination"
difficulty: Core
tags: [os, os-module-2]
status: todo
---
# Process Creation and Termination

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 2: Process Management in Operating System</span>

> [!abstract] Concept
> Processes form a **tree**: a **parent** creates **child** processes, which can create their own. On UNIX, `fork()` creates a near-copy of the parent and `exec()` replaces the child's program. A process terminates by calling `exit()`, and the parent collects its exit status with `wait()`.

## Key Points

- `fork()` returns **0 in the child** and the **child's PID in the parent** (or -1 on error).
- After `fork`, parent and child run concurrently with **separate** copies of memory (copy-on-write).
- `exec()` loads a new program into the current process; the PID stays the same.
- Termination: normal `exit()`, error, fatal signal, or killed by the parent.
- A child that exited but hasn't been `wait()`-ed on is a **zombie**; a child whose parent died is an **orphan** (adopted by `init`/`systemd`).
- Resource sharing options: the child shares all, some or none of the parent's resources.

## Example

```c
pid_t pid = fork();
if (pid == 0) {              // child
    execlp("ls", "ls", NULL);
} else if (pid > 0) {        // parent
    wait(NULL);              // reap the child
    printf("child done\n");
}
```
`n` calls to `fork()` in sequence create `2^n` processes in total (`2^n - 1` children).

## Interview Questions

> [!question]- What does fork() return?
> 0 in the child, the child's PID in the parent, and -1 if creation failed.

> [!question]- How many processes are created by `fork(); fork(); fork();`?
> 8 processes in total (2³), meaning 7 new child processes plus the original.

> [!question]- What is the difference between fork() and exec()?
> fork() creates a new process that is a copy of the caller. exec() replaces the current process's program with a new one, keeping the same PID. They're typically used together: fork, then exec in the child.

---
[[os-008-process-states-and-process-control-block|← Prev]] · [[00-os-index|Operating Systems]] · [[os-010-scheduling-queues-and-schedulers|Next →]]
