---
course: Computer Networks
module: 8
module_name: "Application Layer"
order: 69
title: "WebSockets"
difficulty: Core
tags: [cn, cn-module-8]
status: todo
---
# WebSockets

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 8: Application Layer</span>

> [!abstract] Concept
> A **WebSocket** is a **persistent, full-duplex** connection between a browser and a server over a single TCP connection. After an HTTP **upgrade handshake**, either side can send messages at any time, which suits real-time apps like chat, live dashboards, multiplayer games and collaborative editing.

## Key Points

- Starts as HTTP/1.1 `GET` with `Upgrade: websocket` → server replies **101 Switching Protocols**.
- Then both sides exchange lightweight **frames** (text, binary, ping/pong, close).
- `ws://` (port 80) and `wss://` (WebSocket over TLS, port 443).
- Avoids polling overhead: no repeated HTTP headers and no waiting for the client to ask.
- Stateful long-lived connections → load balancers need sticky sessions or a pub/sub backbone (e.g. Redis) to fan out messages.
- Alternatives: **long polling**, **Server-Sent Events** (one-way server → client), WebTransport.

## Example

```http
GET /chat HTTP/1.1
Host: example.com
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==
Sec-WebSocket-Version: 13
```

```mermaid
sequenceDiagram
    participant C as Browser
    participant S as Server
    C->>S: HTTP GET with Upgrade: websocket
    S-->>C: 101 Switching Protocols
    C->>S: message "hello"
    S-->>C: message "new chat from Ravi"
    S-->>C: message "typing..."
    C->>S: close frame
```

## Interview Questions

> [!question]- How is a WebSocket connection established?
> The client sends an HTTP/1.1 GET with Upgrade: websocket and a Sec-WebSocket-Key; the server answers 101 Switching Protocols with a matching Sec-WebSocket-Accept, and the same TCP connection then carries WebSocket frames.

> [!question]- WebSockets vs HTTP polling?
> Polling repeatedly sends full HTTP requests to check for updates, wasting bandwidth and adding delay. WebSockets keep one connection open so the server can push data instantly with tiny frame overhead.

> [!question]- WebSockets vs Server-Sent Events?
> WebSockets are bidirectional and support binary data. SSE is one-way (server to client) over plain HTTP, with automatic reconnection, and is simpler when the client doesn't need to send messages.

---
[[cn-068-rest-apis|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-070-file-transfer-protocol|Next →]]
