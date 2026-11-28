---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 73
title: "Daemon Processes"
difficulty: Core
tags: [os, os-module-8]
status: todo
---
# Daemon Processes

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> A **daemon** is a long-running **background process** with **no controlling terminal**, usually started at boot to provide a service: `sshd`, `cron`, `nginx`, `systemd-journald`. On UNIX, names often end in **d**.

## Key Points

- Classic daemonizing steps: `fork` and let the parent exit → `setsid()` (new session, no terminal) → `fork` again (can't reacquire a terminal) → `chdir("/")` → `umask(0)` → close or redirect stdin/stdout/stderr.
- The parent becomes **PID 1** (or the service manager).
- Modern Linux: **systemd** manages services, so programs can stay in the foreground and systemd handles backgrounding, restarts and logging.
- Logs go to **syslog / journald** instead of a terminal.
- Windows equivalent: **services**.

## Example

```c
if (fork() > 0) exit(0);   // parent exits; child continues in background
setsid();                  // new session, detach from terminal
if (fork() > 0) exit(0);   // ensure we can never reacquire a terminal
chdir("/");
umask(0);
close(0); close(1); close(2);
/* service loop */
```

## Interview Questions

> [!question]- What is a daemon process?
> A background process that runs without a controlling terminal, typically started at boot, providing services like ssh, cron or web serving.

> [!question]- Why does a daemon call setsid()?
> To start a new session and process group, detaching from the controlling terminal so it isn't affected by terminal hangups or signals.

> [!question]- Why fork twice when creating a daemon?
> After setsid() the process is a session leader, which could acquire a terminal by opening one. Forking again makes the daemon a non-leader that can never get a controlling terminal.

---
[[os-072-zombie-and-orphan-processes|← Prev]] · [[00-os-index|Operating Systems]] · [[os-074-inter-process-communication-ipc|Next →]]
