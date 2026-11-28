---
course: Computer Networks
module: 7
module_name: "Transport Layer"
order: 55
title: "Port and Sockets"
difficulty: Basic
tags: [cn, cn-module-7]
status: todo
---
# Port and Sockets

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 7: Transport Layer</span>

> [!abstract] Concept
> A **port** is a 16-bit number (0–65535) that identifies an **application endpoint** on a host. A **socket** is the endpoint an application actually uses: an **IP address + port** (+ protocol). A TCP connection is uniquely identified by its **4-tuple**: source IP, source port, destination IP, destination port.

## Key Points

- **Well-known ports (0–1023):** HTTP 80, HTTPS 443, SSH 22, DNS 53, SMTP 25, FTP 21. Binding to them usually needs admin rights.
- **Registered ports (1024–49151):** e.g. MySQL 3306, PostgreSQL 5432, Redis 6379.
- **Ephemeral ports (49152–65535 per IANA; Linux defaults to 32768–60999):** picked automatically for client-side connections.
- A server **listening socket** on port 443 can serve thousands of connections, each a different 4-tuple.
- TCP and UDP have **separate** port spaces: TCP 53 and UDP 53 are different.
- Socket API: `socket()`, `bind()`, `listen()`, `accept()`, `connect()`, `send()` / `recv()`, `close()`.
- See open ports with `ss -tulpn` / `netstat -an` / `lsof -i`.

## Example

Two browser tabs connecting to the same web server:

| Connection | Source IP | Source port | Destination IP | Destination port |
|---|---|---|---|---|
| Tab 1 | 192.168.1.10 | 51234 | 93.184.216.34 | 443 |
| Tab 2 | 192.168.1.10 | 51235 | 93.184.216.34 | 443 |

Only the source port differs, but that's enough for the 4-tuples to be distinct, so both are separate TCP connections to the same server socket.

## Interview Questions

> [!question]- Difference between a port and a socket?
> A port is a number identifying an application endpoint on a host. A socket is the actual endpoint used for communication: an IP address and port (with a protocol), represented in the program as a file descriptor.

> [!question]- How can a web server handle many clients on the same port 443?
> Each TCP connection is identified by the 4-tuple (client IP, client port, server IP, server port). Clients differ in IP or port, so every connection has a unique 4-tuple even though the server port is the same.

> [!question]- What are ephemeral ports?
> Temporary port numbers the OS automatically assigns to the client side of a connection, from a high range (49152–65535 per IANA; 32768–60999 by default on Linux).

---
[[cn-054-transport-layer-introduction|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-056-udp|Next →]]
