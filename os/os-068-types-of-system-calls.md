---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 68
title: "Types of System Calls"
difficulty: Core
tags: [os, os-module-8]
status: todo
---
# Types of System Calls

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> System calls are grouped by the kind of service they provide: **process control**, **file management**, **device management**, **information maintenance**, **communication** and **protection**.

## Key Points

- **Process control:** `fork`, `exec`, `exit`, `wait`, `kill`.
- **File management:** `open`, `read`, `write`, `close`, `lseek`, `stat`, `unlink`.
- **Device management:** `ioctl`, `read`/`write` on device files, request/release device.
- **Information maintenance:** `getpid`, `time`, `uname`, `sysinfo`.
- **Communication:** `pipe`, `shmget`, `mmap`, `socket`, `send`, `recv`.
- **Protection:** `chmod`, `chown`, `umask`, `setuid`.

## Example

| Category | Linux | Windows |
|---|---|---|
| Process control | `fork()`, `exit()`, `wait()` | `CreateProcess()`, `ExitProcess()`, `WaitForSingleObject()` |
| File management | `open()`, `read()`, `write()` | `CreateFile()`, `ReadFile()`, `WriteFile()` |
| Device management | `ioctl()` | `DeviceIoControl()` |
| Information | `getpid()`, `alarm()` | `GetCurrentProcessId()`, `SetTimer()` |
| Communication | `pipe()`, `mmap()` | `CreatePipe()`, `MapViewOfFile()` |
| Protection | `chmod()`, `umask()` | `SetFileSecurity()` |

## Interview Questions

> [!question]- Name the main categories of system calls.
> Process control, file management, device management, information maintenance, communication and protection.

> [!question]- Give examples of process-control system calls.
> fork, exec, exit, wait, kill (Linux); CreateProcess, ExitProcess, WaitForSingleObject (Windows).

> [!question]- Which system calls are used for IPC?
> pipe, shmget/shmat, mmap, msgsnd/msgrcv, socket/send/recv, and kill for signals.

---
[[os-067-system-calls-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-069-traps-interrupts-and-exceptions|Next →]]
