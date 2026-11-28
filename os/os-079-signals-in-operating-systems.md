---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 79
title: "Signals in Operating Systems"
difficulty: Core
tags: [os, os-module-8]
status: todo
---
# Signals in Operating Systems

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> A **signal** is a small **asynchronous notification** sent to a process to tell it an event happened, like Ctrl+C (`SIGINT`), a child exiting (`SIGCHLD`) or an illegal memory access (`SIGSEGV`). The process can take the **default action**, **ignore** the signal, or **catch** it with a handler.

## Key Points

- Common signals: `SIGINT` (Ctrl+C), `SIGTERM` (polite kill), `SIGKILL` (force kill), `SIGSEGV`, `SIGCHLD`, `SIGPIPE`, `SIGALRM`, `SIGSTOP`/`SIGCONT`, `SIGHUP`.
- **`SIGKILL` and `SIGSTOP` can't be caught, blocked or ignored.**
- Default actions: terminate, terminate + core dump, ignore, stop, continue.
- Sent with `kill(pid, sig)`, `raise()`, the `kill` command, or by the kernel.
- Handlers set with `sigaction()`; they must only call **async-signal-safe** functions (no `printf`, `malloc`).
- Signals can be **blocked** (masked) and stay pending until unblocked.

## Example

```c
#include <signal.h>
volatile sig_atomic_t stop = 0;
void on_sigint(int sig) { stop = 1; }       // just set a flag

int main() {
    struct sigaction sa = {0};
    sa.sa_handler = on_sigint;
    sigaction(SIGINT, &sa, NULL);
    while (!stop) { /* work */ }
    puts("clean shutdown");
}
```

## Interview Questions

> [!question]- What is a signal?
> A software interrupt delivered to a process to notify it of an event; the process handles it with the default action, ignores it, or runs a custom handler.

> [!question]- Difference between SIGTERM and SIGKILL?
> SIGTERM asks the process to terminate and can be caught for a graceful shutdown. SIGKILL immediately kills the process and can't be caught, blocked or ignored.

> [!question]- Why should signal handlers be minimal?
> They can interrupt the program anywhere, including inside malloc or printf. Calling non-async-signal-safe functions can corrupt state or deadlock, so handlers usually just set a flag.

---
[[os-078-memory-mapped-files-and-mmap|← Prev]] · [[00-os-index|Operating Systems]] · [[os-080-sockets-in-operating-systems|Next →]]
