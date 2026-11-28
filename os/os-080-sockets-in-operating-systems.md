---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 80
title: "Sockets in Operating Systems"
difficulty: Core
tags: [os, os-module-8]
status: todo
---
# Sockets in Operating Systems

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> A **socket** is an endpoint for communication, identified (for network sockets) by an **IP address + port**. Sockets are the standard IPC for processes on **different machines**, and **UNIX domain sockets** provide fast local IPC on the same machine. To the program, a socket is just a **file descriptor**.

## Key Points

- Types: `SOCK_STREAM` (TCP: reliable, ordered byte stream) and `SOCK_DGRAM` (UDP: unreliable, message-based).
- Domains: `AF_INET` / `AF_INET6` (network), `AF_UNIX` (local, path-based, faster, can pass file descriptors).
- Server: `socket → bind → listen → accept → read/write → close`.
- Client: `socket → connect → read/write → close`.
- Bidirectional, unlike pipes.
- Scaling to many connections: non-blocking I/O with `select` / `poll` / `epoll` / `kqueue`.

## Example

```mermaid
sequenceDiagram
    participant S as Server
    participant C as Client
    S->>S: socket(), bind(port 8080), listen()
    C->>C: socket()
    C->>S: connect()
    S->>S: accept() returns a new socket
    C->>S: write(request)
    S->>C: write(response)
    C->>S: close()
```

## Interview Questions

> [!question]- What is a socket?
> An endpoint for bidirectional communication between processes, either over a network (identified by IP address and port) or locally (UNIX domain sockets), accessed through a file descriptor.

> [!question]- List the server-side socket calls in order.
> socket(), bind(), listen(), accept(), then read/write (send/recv) on the accepted socket, and close().

> [!question]- Why use UNIX domain sockets instead of TCP on localhost?
> They skip the network stack (no checksums, routing or TCP overhead), so they're faster, and they support passing file descriptors and checking peer credentials.

---
[[os-079-signals-in-operating-systems|← Prev]] · [[00-os-index|Operating Systems]] · [[os-081-ipc-decision-guide|Next →]]
