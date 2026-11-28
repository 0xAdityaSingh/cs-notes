---
course: Computer Networks
module: 14
module_name: "Network Performance"
order: 141
title: "Load Balancing Fundamentals"
difficulty: Core
tags: [cn, cn-module-14]
status: todo
---
# Load Balancing Fundamentals

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 14: Network Performance</span>

> [!abstract] Concept
> A **load balancer** sits in front of a group of servers and **distributes incoming requests** across them. It improves **scalability** (add servers to handle more load), **availability** (stop sending traffic to unhealthy servers) and lets you deploy or maintain servers without downtime.

## Key Points

- Clients connect to one address (a VIP or DNS name); the LB picks a backend.
- **Health checks** (TCP connect, HTTP `/health`) remove failed servers automatically.
- **Session persistence (sticky sessions)** sends a client to the same server, by cookie or source IP.
- Types: hardware appliances, software (nginx, HAProxy, Envoy), cloud LBs (AWS ALB/NLB), DNS-based and anycast global LB.
- Layer: **L4** (TCP/UDP) or **L7** (HTTP), see [[cn-142-l4-vs-l7-load-balancers|L4 vs L7]].
- The LB itself must be redundant (active-passive pair with a floating IP, or multiple instances).
- Often also terminates TLS, compresses, caches and rate-limits.

## Example

```mermaid
flowchart LR
    C1[Client] --> LB{{Load balancer}}
    C2[Client] --> LB
    C3[Client] --> LB
    LB --> S1[Server 1]
    LB --> S2[Server 2]
    LB -.->|"health check failed: no traffic"| S3[Server 3]
```

## Interview Questions

> [!question]- What does a load balancer do?
> It distributes incoming traffic across multiple backend servers to spread load, and routes around unhealthy servers to improve availability and scalability.

> [!question]- What are health checks?
> Periodic probes (TCP connects or HTTP requests to an endpoint like /health) the load balancer uses to detect failed or degraded servers and stop routing traffic to them.

> [!question]- What are sticky sessions and their downside?
> Sticky sessions route a client's requests to the same backend (via a cookie or source IP) so in-memory session state works. The downside is uneven load and lost sessions when that server fails; storing sessions externally avoids the need.

---
[[cn-140-concurrency-limiter-rate-limiting-algo|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-142-l4-vs-l7-load-balancers|Next →]]
