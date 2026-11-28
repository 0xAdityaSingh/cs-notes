---
course: Computer Networks
module: 8
module_name: "Application Layer"
order: 64
title: "HTTP Versions"
difficulty: Basic
tags: [cn, cn-module-8]
status: todo
---
# HTTP Versions

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 8: Application Layer</span>

> [!abstract] Concept
> HTTP has evolved to cut **latency**. **HTTP/1.0** opened a new TCP connection per request. **HTTP/1.1** added persistent connections but still processes requests in order per connection. **HTTP/2** multiplexes many streams over one TCP connection in binary frames. **HTTP/3** runs over **QUIC** (UDP) to remove TCP's head-of-line blocking.

## Key Points

- **HTTP/1.0 (1996):** one request per TCP connection by default.
- **HTTP/1.1 (1997):** keep-alive, `Host` header (virtual hosting), chunked transfer, caching controls. Suffers **head-of-line (HOL) blocking**; browsers open ~6 connections per host as a workaround.
- **HTTP/2 (2015):** binary framing, **multiplexed streams** on one connection, **HPACK** header compression, stream priorities. Server push existed but is now deprecated in browsers.
- HTTP/2 still has **TCP-level HOL blocking**: one lost packet stalls every stream.
- **HTTP/3 (2022):** over **QUIC**; independent streams, built-in TLS 1.3, faster handshakes, **QPACK** compression.
- The meaning of requests (methods, status codes, headers) is the same across versions; only the transport and encoding change.

## Example

| | HTTP/1.1 | HTTP/2 | HTTP/3 |
|---|---|---|---|
| Transport | TCP | TCP | QUIC (UDP) |
| Format | Text | Binary frames | Binary frames |
| Multiplexing | No (one request at a time per connection) | Yes | Yes |
| Header compression | No | HPACK | QPACK |
| HOL blocking | HTTP and TCP level | TCP level | None across streams |
| Encryption | Optional (HTTPS) | Effectively required by browsers | Always (TLS 1.3 built in) |

## Interview Questions

> [!question]- What problem did HTTP/2 solve?
> HTTP-level head-of-line blocking and connection overhead: it multiplexes many requests and responses as independent streams over a single TCP connection, and compresses headers.

> [!question]- Why was HTTP/3 created if HTTP/2 already multiplexes?
> HTTP/2 runs over TCP, so a single lost packet blocks all streams until it's retransmitted (TCP head-of-line blocking). HTTP/3 uses QUIC, where loss on one stream doesn't stall the others.

> [!question]- What does the Host header enable in HTTP/1.1?
> Virtual hosting: many websites can share one IP address, because the server uses the Host header to decide which site the request is for.

---
[[cn-063-http-methods-and-status-codes|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-065-http-3-and-quic|Next →]]
