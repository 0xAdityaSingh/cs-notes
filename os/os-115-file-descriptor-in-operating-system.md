---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 115
title: "File Descriptor in Operating System"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# File Descriptor in Operating System

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> A **file descriptor** is a small non-negative **integer** that a process uses to refer to an open file (or pipe, socket, device). `open()` returns it, and `read`, `write` and `close` take it. It's an **index into the process's file descriptor table**, which points to entries in the system-wide **open file table**, which in turn point to the file's **inode**.

## Key Points

- By convention: **0 = stdin**, **1 = stdout**, **2 = stderr**.
- `open()` returns the **lowest unused** descriptor number.
- Three levels: per-process FD table → system-wide open file table (offset, access mode, reference count) → in-memory inode.
- After `fork()`, parent and child share the same open-file-table entries, so they **share the file offset**.
- `dup()` / `dup2()` copy a descriptor; the shell uses `dup2` for redirection (`> out.txt`).
- Each process has a limit on open descriptors (`ulimit -n`); leaking descriptors eventually makes `open` fail with `EMFILE`.

## Example

```mermaid
flowchart LR
    subgraph P[Process FD table]
        F0[0: stdin]
        F1[1: stdout]
        F3[3]
    end
    subgraph O[System-wide open file table]
        E1["offset 120, read-only, refcount 1"]
    end
    subgraph I[In-memory inode table]
        N1["inode 4521: notes.txt"]
    end
    F3 --> E1 --> N1
```

```c
int fd = open("notes.txt", O_RDONLY);   // e.g. returns 3
char buf[100];
read(fd, buf, sizeof buf);
dup2(fd, 0);                            // stdin now reads from notes.txt
close(fd);
```

## Interview Questions

> [!question]- What is a file descriptor?
> A small integer handle returned by open() that indexes the process's file descriptor table, which leads to the open-file entry and inode of the file.

> [!question]- What are file descriptors 0, 1 and 2?
> Standard input, standard output and standard error.

> [!question]- How does shell output redirection work using file descriptors?
> After fork, the child opens the target file and calls dup2(fd, 1) so descriptor 1 (stdout) refers to the file, then calls exec. The program writes to stdout as usual, but the output goes to the file.

---
[[os-114-files-directories-and-paths|← Prev]] · [[00-os-index|Operating Systems]] · [[os-116-file-access-methods|Next →]]
