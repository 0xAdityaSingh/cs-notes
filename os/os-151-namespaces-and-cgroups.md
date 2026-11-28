---
course: Operating Systems
module: 14
module_name: "OS Security, Virtualization, Containers, and Interview Revision"
order: 151
title: "Namespaces and cgroups"
difficulty: 
tags: [os, os-module-14]
status: todo
---
# Namespaces and cgroups

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 14: OS Security, Virtualization, Containers, and Interview Revision</span>

> [!abstract] Concept
> **Namespaces** control what a process **can see**: each namespace gives a process its own private view of one global resource. **Control groups (cgroups)** control what a process **can use**: they group processes and limit, account for and prioritise their CPU, memory, I/O and process counts. Together they are the kernel foundation of containers.

## Key Points

- Namespace types: **PID** (own process tree, PID 1 inside), **mount** (own file system view), **network** (own interfaces, IPs, ports), **UTS** (hostname), **IPC**, **user** (UID mapping: root inside, unprivileged outside), **cgroup**, **time**.
- Created with `clone()` / `unshare()` flags, joined with `setns()`.
- cgroups v2: a single hierarchy under `/sys/fs/cgroup`, with controllers `cpu`, `memory`, `io`, `pids`.
- `memory.max` exceeded → the kernel's OOM killer kills a process in that cgroup.
- `cpu.max` sets a quota per period (e.g. 50 ms every 100 ms = half a CPU).
- systemd puts every service in its own cgroup; Kubernetes requests and limits map onto cgroups.

## Example

```bash
# New PID + mount namespaces: `ps` inside sees only its own processes
sudo unshare --pid --fork --mount-proc bash

# cgroup v2: limit a group to 256 MB RAM and half a CPU
sudo mkdir /sys/fs/cgroup/demo
echo 256M          | sudo tee /sys/fs/cgroup/demo/memory.max
echo "50000 100000" | sudo tee /sys/fs/cgroup/demo/cpu.max
echo $$            | sudo tee /sys/fs/cgroup/demo/cgroup.procs
```

## Interview Questions

> [!question]- Namespaces vs cgroups?
> Namespaces isolate what a process can see (process IDs, mounts, network, hostname, users). cgroups limit and account for what it can use (CPU, memory, I/O, number of processes).

> [!question]- What does the PID namespace do?
> It gives a group of processes its own process-ID numbering, so the first process inside appears as PID 1 and can't see or signal processes outside the namespace.

> [!question]- What happens when a container exceeds its cgroup memory limit?
> The kernel tries to reclaim memory within the cgroup; if it can't, the OOM killer kills a process in that cgroup, which is typically the container's main process.

---
[[os-150-containers-vs-virtual-machines|← Prev]] · [[00-os-index|Operating Systems]] · [[os-152-os-observability-and-performance-debugging|Next →]]
