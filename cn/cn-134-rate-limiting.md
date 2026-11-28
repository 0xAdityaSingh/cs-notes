---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 134
title: "Rate Limiting"
difficulty: Basic
tags: [cn, cn-module-14]
status: todo
---
# Rate Limiting

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> **Rate limiting** caps how many requests a client (user, API key, IP) can make in a period, e.g. 100 requests per minute. It protects services from abuse and overload, keeps usage fair between clients, and controls cost. Over the limit, the server rejects requests, usually with **HTTP 429 Too Many Requests** and a `Retry-After` header.

## Key Points

- Why: stop brute-force and scraping, absorb traffic spikes, fair sharing, protect downstream services and budgets.
- Keyed by: user ID, API key, IP address, endpoint, or combinations.
- Algorithms: [[cn-135-fixed-window-counter-rate-limiting-algo|fixed window]], [[cn-136-sliding-window-log-rate-limiting-algo|sliding log]], [[cn-137-sliding-window-counter-rate-limiting-algo|sliding window counter]], [[cn-138-token-bucket-rate-limiting-algo|token bucket]], [[cn-139-leaky-bucket-rate-limiting-algo|leaky bucket]], [[cn-140-concurrency-limiter-rate-limiting-algo|concurrency limiter]].
- Where: API gateway, load balancer, reverse proxy (nginx `limit_req`), or inside the app.
- Distributed rate limiting keeps counters in a shared store (e.g. Redis with atomic `INCR` / Lua scripts).
- Response headers: `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `Retry-After`.

## Example

```mermaid
sequenceDiagram
    participant C as Client
    participant G as API gateway
    participant S as Service
    C->>G: GET /orders
    G->>G: check counter for this API key
    alt under the limit
        G->>S: forward request
        S-->>C: 200 OK
    else over the limit
        G-->>C: 429 Too Many Requests, Retry-After: 30
    end
```

## Interview Questions

> [!question]- Why do APIs use rate limiting?
> To prevent abuse and denial of service, protect backend capacity during spikes, enforce fair use between clients, and control costs.

> [!question]- What HTTP status code signals rate limiting?
> 429 Too Many Requests, usually with a Retry-After header telling the client when to try again.

> [!question]- How do you rate limit across many servers?
> Keep the counters in a shared, fast store like Redis and update them atomically (INCR with expiry, or a Lua script), or use a gateway that enforces limits centrally. Each server checking only its own local counter lets clients exceed the global limit.

---
[[cn-133-qos-traffic-shaping-and-policing|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-135-fixed-window-counter-rate-limiting-algo|Next →]]
