---
course: Operating Systems
module: 14
module_name: "OS Security, Virtualization, Containers, and Interview Revision"
order: 152
title: "OS Observability and Performance Debugging"
difficulty: 
tags: [os, os-module-14]
status: todo
---
# OS Observability and Performance Debugging

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 14: OS Security, Virtualization, Containers, and Interview Revision</span>

> [!abstract] Concept
> **Observability** means being able to explain what a system is doing from the outside. For performance problems, a reliable approach is the **USE method**: for every resource (CPU, memory, disk, network), check its **U**tilisation, **S**aturation (queued work) and **E**rrors, then drill down with tracing and profiling tools.

## Key Points

- Quick overview: `uptime` (load average), `top` / `htop`, `vmstat 1`, `free -h`.
- CPU: `mpstat -P ALL`, `pidstat`; profiling with `perf top`, `perf record` → **flame graphs**.
- Memory: `free`, `/proc/meminfo`, page faults in `vmstat` (si/so for swapping), OOM messages in `dmesg`.
- Disk: `iostat -xz 1` (utilisation, await, queue size), `iotop`.
- Network: `ss -s`, `sar -n DEV`, `tcpdump`.
- System calls and kernel events: `strace` (slow, per-process), `ltrace`, **eBPF** tools (`bpftrace`, `opensnoop`, `execsnoop`, `biolatency`).
- **Load average** counts runnable tasks plus tasks in uninterruptible sleep (usually disk I/O), so a high load doesn't always mean busy CPUs.

## Example

```mermaid
flowchart TD
    A[Service is slow] --> B{CPU saturated?}
    B -->|"Yes: top, mpstat"| C["Profile: perf, flame graph"]
    B -->|No| D{Memory pressure?}
    D -->|"Yes: vmstat si/so, dmesg OOM"| E["Find growth: smem, heap profiler"]
    D -->|No| F{Disk or network wait?}
    F -->|"iostat await high"| G["biolatency, iotop"]
    F -->|"ss, retransmits"| H["tcpdump, sar -n"]
    F -->|Neither| I["Off-CPU / lock waits: strace -c, eBPF offcputime"]
```

## Interview Questions

> [!question]- What is the USE method?
> A checklist by Brendan Gregg: for each resource, check Utilisation (how busy), Saturation (how much work is queued) and Errors. It quickly narrows a performance problem to a specific resource.

> [!question]- What does load average measure on Linux?
> The average number of tasks that are runnable or in uninterruptible sleep (typically waiting on disk I/O) over 1, 5 and 15 minutes, so high load can come from I/O, not only CPU.

> [!question]- Why prefer eBPF tools over strace in production?
> strace stops the traced process on every system call through ptrace, which can slow it down massively. eBPF programs run in the kernel and aggregate events there, with much lower overhead.

---
[[os-151-namespaces-and-cgroups|← Prev]] · [[00-os-index|Operating Systems]] · [[os-153-modern-os-trends-ebpf-serverless-and-sandboxed-runtimes|Next →]]
