---
course: Computer Networks
module: 9
module_name: "NAT and Internet Edge Networking"
order: 77
title: "DNS"
difficulty: Basic
tags: [cn, cn-module-9]
status: todo
---
# DNS

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 9: NAT and Internet Edge Networking</span>

> [!abstract] Concept
> The **Domain Name System (DNS)** translates human-friendly names like `www.example.com` into IP addresses. It's a **hierarchical, distributed database**: **root servers** point to **TLD servers** (`.com`, `.org`), which point to each domain's **authoritative servers**. A **recursive resolver** does the lookups on behalf of clients and **caches** answers.

## Key Points

- Hierarchy: root (`.`) → TLD (`com`) → second-level (`example`) → subdomain (`www`).
- **Recursive resolver** (ISP, 8.8.8.8, 1.1.1.1) does the full walk; the client's stub resolver asks it one question.
- **Iterative** queries: each server says "ask this server next"; the resolver follows referrals.
- Answers are **cached** for their **TTL**; caches exist in the browser, OS, resolver.
- Usually **UDP port 53**; TCP for large responses and zone transfers; encrypted options: **DoH** (HTTPS) and **DoT** (TLS).
- 13 root server names (A–M), served by hundreds of anycast instances worldwide.

## Example

```mermaid
sequenceDiagram
    participant C as Client
    participant R as Recursive resolver
    participant Root as Root server
    participant TLD as .com TLD server
    participant A as example.com authoritative
    C->>R: A record for www.example.com?
    R->>Root: www.example.com?
    Root-->>R: ask the .com servers
    R->>TLD: www.example.com?
    TLD-->>R: ask ns1.example.com
    R->>A: www.example.com?
    A-->>R: 93.184.216.34 (TTL 3600)
    R-->>C: 93.184.216.34 (and caches it)
```

## Interview Questions

> [!question]- What happens when you type a URL into the browser, as far as DNS goes?
> The browser checks its cache, then the OS cache, then asks the recursive resolver. If the resolver doesn't have it cached, it queries a root server, then the TLD server, then the domain's authoritative server, returns the IP to the client and caches it for the TTL.

> [!question]- Recursive vs iterative DNS query?
> In a recursive query the server must return the final answer (resolvers do this for clients). In an iterative query the server returns the best referral it has, and the asker follows it to the next server.

> [!question]- Why does DNS mostly use UDP?
> Queries and answers are small and fit in one packet, so UDP avoids a TCP handshake and is faster. TCP is used for large responses and zone transfers.

---
[[cn-076-nat-limitations|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-078-dns-record-types|Next →]]
