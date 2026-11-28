---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 75
title: "Pipes and Named Pipes"
difficulty: Core
tags: [os, os-module-8]
status: todo
---
# Pipes and Named Pipes

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> A **pipe** is a one-way byte stream between processes: one end writes, the other reads. An **anonymous pipe** (`pipe()`) exists only between **related** processes (parent/child). A **named pipe (FIFO)** (`mkfifo`) has a name in the file system, so **unrelated** processes can use it.

## Key Points

- `pipe(fd)` gives `fd[0]` (read end) and `fd[1]` (write end).
- **Unidirectional;** two pipes are needed for two-way communication.
- Kernel buffer (64 KB on Linux): writers block when full, readers block when empty.
- Reading from a pipe whose write end is closed returns **EOF**; writing to one with no readers raises **SIGPIPE**.
- Shell pipelines (`ls | grep txt`) are anonymous pipes set up between fork and exec.
- A FIFO persists as a file until it's deleted; opening it blocks until the other side opens too.

## Example

```c
int fd[2];
pipe(fd);
if (fork() == 0) {          // child: reader
    close(fd[1]);
    char buf[32];
    int n = read(fd[0], buf, sizeof buf);
    write(1, buf, n);
} else {                    // parent: writer
    close(fd[0]);
    write(fd[1], "hello\n", 6);
    close(fd[1]);
    wait(NULL);
}
```

```mermaid
flowchart LR
    P[Parent] -->|"write(fd[1])"| B[(Kernel pipe buffer)]
    B -->|"read(fd[0])"| C[Child]
```

## Interview Questions

> [!question]- Difference between an anonymous pipe and a named pipe?
> An anonymous pipe has no name and is shared only between related processes via inherited file descriptors. A named pipe (FIFO) has a file-system path, so any process with permission can open it.

> [!question]- Are pipes bidirectional?
> Classic POSIX pipes are unidirectional; for two-way communication you create two pipes (or use socketpair).

> [!question]- What happens when you write to a pipe with no reader?
> The writer receives SIGPIPE (which terminates it by default), and if that's ignored, write fails with EPIPE.

---
[[os-074-inter-process-communication-ipc|← Prev]] · [[00-os-index|Operating Systems]] · [[os-076-message-queues|Next →]]
