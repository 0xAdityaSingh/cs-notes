---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 70
title: "fork, exec, wait, and exit"
difficulty: Core
tags: [os, os-module-8]
status: todo
---
# fork, exec, wait, and exit

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> UNIX process management revolves around four system calls: **`fork()`** creates a copy of the calling process, **`exec()`** replaces the current program with a new one, **`wait()`** makes a parent sleep until a child exits, and **`exit()`** terminates the calling process and reports a status to its parent.

## Key Points

- `fork()` returns twice: **0 in the child**, the **child's PID in the parent**; uses **copy-on-write**.
- `exec` family (`execl`, `execvp`, `execve`…) loads a new program; the PID and open file descriptors survive; it **doesn't return** on success.
- `wait(&status)` / `waitpid(pid, &status, opts)` reap a child and collect its exit status.
- `exit(code)` flushes stdio buffers, runs `atexit` handlers, closes files; `_exit` skips the flushing.
- Shells run commands with **fork + exec + wait**; redirection is done between fork and exec.

## Example

```c
pid_t pid = fork();
if (pid == 0) {
    execlp("ls", "ls", "-l", NULL);   // child becomes `ls -l`
    perror("exec failed");            // only reached on error
    _exit(1);
}
int status;
waitpid(pid, &status, 0);             // parent waits
if (WIFEXITED(status)) printf("exit code %d\n", WEXITSTATUS(status));
```

```mermaid
sequenceDiagram
    participant P as Parent (shell)
    participant C as Child
    P->>C: fork()
    C->>C: exec("ls")
    P->>P: wait()
    C-->>P: exit(0)
    P->>P: wait() returns, reads status
```

## Interview Questions

> [!question]- What happens to the PID when exec() is called?
> It stays the same: exec replaces the program image of the existing process rather than creating a new process.

> [!question]- Why does a shell use fork() and exec() separately?
> Forking first gives a child process in which the shell can set up redirection, pipes and environment before exec replaces it with the command, while the parent shell keeps running.

> [!question]- Difference between exit() and _exit()?
> exit() runs atexit handlers and flushes stdio buffers before terminating; _exit() terminates immediately without that cleanup (used in children after fork to avoid double-flushing).

---
[[os-069-traps-interrupts-and-exceptions|← Prev]] · [[00-os-index|Operating Systems]] · [[os-071-program-loading-linking-and-dynamic-libraries|Next →]]
