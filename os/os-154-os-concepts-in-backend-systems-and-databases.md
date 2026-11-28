---
course: Operating Systems
module: 14
module_name: "OS Security, Virtualization, Containers, and Interview Revision"
order: 154
title: "OS Concepts in Backend Systems and Databases"
difficulty: 
tags: [os, os-module-14]
status: todo
---
# OS Concepts in Backend Systems and Databases

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 14: OS Security, Virtualization, Containers, and Interview Revision</span>

> [!abstract] Concept
> Backend systems lean on OS concepts everywhere. Web servers scale with **I/O multiplexing** (`epoll`) and **thread pools**; databases depend on the **page cache**, **fsync**, **mmap** and **locks**; and tuning often comes down to **file descriptors**, **memory** and **scheduling** limits.

## Key Points

- **Event loops:** nginx, Node.js and Redis handle thousands of connections per thread with non-blocking sockets + `epoll`.
- **Thread pools and connection pools** bound concurrency, reusing the producer-consumer pattern.
- **Durability:** a write isn't safe until `fsync()`; databases append to a **write-ahead log** and fsync it on commit (journaling, applied to data).
- **Buffer pools:** PostgreSQL also relies on the OS page cache; many databases use `O_DIRECT` to bypass it and manage their own cache.
- **Locks and isolation:** database row locks, deadlock detection with wait-for graphs, latches ≈ mutexes.
- **Limits:** `ulimit -n` (open file descriptors), memory overcommit and the OOM killer, huge pages for large buffer pools.
- Containers/Kubernetes: cgroup CPU throttling can cause latency spikes even when average CPU looks low.

## Example

| OS concept | Where backends use it |
|---|---|
| epoll / non-blocking I/O | nginx, Node.js, Redis event loops |
| Thread pool | Java servlet containers, database worker pools |
| fsync + journaling | Database write-ahead logs (PostgreSQL, MySQL InnoDB) |
| Page cache / mmap | Kafka log reads, SQLite, LMDB |
| Wait-for graph | Database deadlock detection |
| Copy-on-write fork | Redis background snapshots (BGSAVE) |
| cgroups | Container CPU and memory limits |

## Interview Questions

> [!question]- Why does a database call fsync on commit?
> write() only puts data in the OS page cache; it could be lost on power failure. fsync forces it to stable storage, so the commit (usually the write-ahead log record) survives a crash.

> [!question]- How does Redis take a snapshot without stopping?
> It forks: thanks to copy-on-write, the child sees a frozen view of memory and writes it to disk while the parent keeps serving requests, and only pages the parent modifies get copied.

> [!question]- Why can a single-threaded server like Redis handle many clients?
> It uses non-blocking sockets with epoll, so one thread waits on all connections at once and only handles those that are ready, never blocking on one slow client.

---
[[os-153-modern-os-trends-ebpf-serverless-and-sandboxed-runtimes|← Prev]] · [[00-os-index|Operating Systems]] · [[os-155-cpu-scheduling-exam-add-ons-convoy-effect-ljf-and-lrtf|Next →]]
