---
course: Computer Networks
module: 8
module_name: "Application Layer"
order: 65
title: "HTTP/3 and QUIC"
difficulty: Pro
tags: [cn, cn-module-8]
status: todo
---
# HTTP/3 and QUIC

<span class="badge pro">Pro</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 8: Application Layer</span>

> [!abstract] Concept
> **QUIC** is a transport protocol built on **UDP** that provides reliable, ordered, **multiplexed streams** with **TLS 1.3 encryption built in**. **HTTP/3** is HTTP mapped onto QUIC. Together they reduce connection setup time and avoid TCP's head-of-line blocking.

## Key Points

- Runs in **user space** over UDP, so it can evolve without OS kernel or middlebox changes.
- Combined transport + crypto handshake: **1-RTT** for a new connection, **0-RTT** when resuming (0-RTT data can be replayed, so only safe requests should use it).
- **Independent streams:** a lost packet only stalls the stream it belongs to.
- **Connection IDs** instead of the IP/port 4-tuple → **connection migration** (Wi-Fi to cellular without reconnecting).
- Almost all of the header is encrypted, which protects privacy and prevents middlebox ossification.
- Its own loss recovery and congestion control (e.g. Cubic, BBR).
- Discovered via the `Alt-Svc` header or DNS HTTPS records; browsers fall back to HTTP/2 if UDP is blocked.

## Example

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    Note over C,S: TCP + TLS 1.3: 2 round trips before the request
    C->>S: TCP SYN
    S-->>C: SYN-ACK
    C->>S: ACK + TLS ClientHello
    S-->>C: TLS ServerHello ... Finished
    C->>S: HTTP request
    Note over C,S: QUIC: 1 round trip (0 when resuming)
    C->>S: QUIC Initial (includes TLS ClientHello)
    S-->>C: Handshake (ServerHello ... Finished)
    C->>S: HTTP/3 request
```

## Interview Questions

> [!question]- Why is QUIC built on UDP instead of being a new IP protocol?
> UDP passes through existing NATs and firewalls, and implementing QUIC in user space over UDP lets it be deployed and updated quickly without changing operating system kernels or network devices.

> [!question]- How does QUIC avoid head-of-line blocking?
> Each stream is delivered independently; a lost packet only delays data for the streams it carried, while other streams continue.

> [!question]- What is connection migration?
> QUIC identifies connections by connection IDs rather than IP addresses and ports, so a connection survives a change of network (e.g. moving from Wi-Fi to mobile data).

---
[[cn-064-http-versions|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-066-https-and-tls|Next →]]
