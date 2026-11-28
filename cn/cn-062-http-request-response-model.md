---
course: Computer Networks
module: 8
module_name: "Application Layer"
order: 62
title: "HTTP-Request Response Model"
difficulty: Basic
tags: [cn, cn-module-8]
status: todo
---
# HTTP-Request Response Model

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 8: Application Layer</span>

> [!abstract] Concept
> **HTTP** follows a simple **request-response** model: the **client** (browser, app) sends a **request** for a resource, and the **server** returns a **response** with a status and usually a body. HTTP is **stateless**: each request is independent, and the server doesn't remember previous requests unless state is added with cookies or tokens.

## Key Points

- Request = **method + path + version**, headers, optional body.
- Response = **version + status code + reason**, headers, optional body.
- Resources are identified by **URLs**: scheme, host, port, path, query string.
- Runs over TCP (HTTP/1.1, HTTP/2) or QUIC (HTTP/3); HTTPS adds TLS.
- **Persistent connections** (keep-alive) reuse one TCP connection for many requests.
- Headers carry metadata: `Host`, `Content-Type`, `Content-Length`, `Cache-Control`, `Authorization`, `Cookie`.

## Example

```http
GET /api/users/42 HTTP/1.1
Host: example.com
Accept: application/json
```

```http
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 27

{"id": 42, "name": "Asha"}
```

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: TCP connect (port 80 or 443 with TLS)
    C->>S: GET /api/users/42
    S-->>C: 200 OK + JSON body
    C->>S: GET /logo.png (same connection, keep-alive)
    S-->>C: 200 OK + image
```

## Interview Questions

> [!question]- What does it mean that HTTP is stateless?
> The server doesn't keep information about past requests from a client; each request must carry everything needed to process it. State is layered on with cookies, sessions or tokens.

> [!question]- What are the parts of an HTTP request?
> A request line (method, path, HTTP version), headers (such as Host and Accept), a blank line, and an optional body.

> [!question]- What are persistent connections?
> Keeping the TCP connection open after a response so later requests reuse it, avoiding a new TCP (and TLS) handshake each time. They're the default in HTTP/1.1.

---
[[cn-061-application-layer-introduction|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-063-http-methods-and-status-codes|Next →]]
