---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 142
title: "L4 vs L7 Load Balancers"
difficulty: Core
tags: [cn, cn-module-14]
status: todo
---
# L4 vs L7 Load Balancers

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> An **L4 load balancer** works at the **transport layer**: it sees IP addresses and TCP/UDP ports and forwards connections without reading the payload. An **L7 load balancer** works at the **application layer**: it terminates the connection, reads the HTTP request (URL, headers, cookies) and can route on content.

## Key Points

- **L4:** fast, low overhead, protocol-agnostic (any TCP/UDP), can't see URLs; often passes TLS through untouched.
- **L7:** content-based routing (`/api` → API servers, `/images` → image servers), header and cookie rules, retries, TLS termination, compression, caching, WAF.
- L7 needs more CPU, since it parses every request and usually decrypts TLS.
- L7 balances **per request** (HTTP/2 streams can go to different backends); L4 balances **per connection**.
- Examples: L4 = AWS NLB, LVS, HAProxy in TCP mode; L7 = AWS ALB, nginx, Envoy, HAProxy in HTTP mode.
- Common pattern: L4 in front for scale, L7 behind it for smart routing.

## Example

| | L4 load balancer | L7 load balancer |
|---|---|---|
| OSI layer | Transport (TCP/UDP) | Application (HTTP, gRPC) |
| Routing decision | IP + port | URL, headers, cookies, method |
| Sees payload? | No | Yes |
| TLS | Usually passthrough | Usually terminates |
| Granularity | Per connection | Per request |
| Speed / cost | Faster, cheaper | More CPU, more features |
| Examples | AWS NLB, LVS | AWS ALB, nginx, Envoy |

## Interview Questions

> [!question]- Difference between L4 and L7 load balancing?
> L4 load balancers route by IP and port at the transport layer without inspecting content; L7 load balancers parse application-layer data (HTTP URL, headers, cookies) and can route by content.

> [!question]- When would you choose an L4 load balancer?
> For very high throughput or low latency, non-HTTP protocols, or when TLS must pass through end-to-end to the backends.

> [!question]- Why can an L7 load balancer balance HTTP/2 better than an L4 one?
> HTTP/2 multiplexes many requests on one long-lived connection. An L4 balancer pins the whole connection to one backend, while an L7 balancer can spread the individual requests across backends.

---
[[cn-141-load-balancing-fundamentals|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-143-load-balancing-algorithms|Next →]]
