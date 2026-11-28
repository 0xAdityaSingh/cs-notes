---
course: Computer Networks
module: 9
module_name: "NAT and Internet Edge Networking"
order: 79
title: "DNS Security"
difficulty: Core
tags: [cn, cn-module-9]
status: todo
---
# DNS Security

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 9: NAT and Internet Edge Networking</span>

> [!abstract] Concept
> Classic DNS was designed without security: answers are **unauthenticated** and **unencrypted**. Attackers can **forge** answers to redirect users, **observe** what sites people visit, or abuse open resolvers for **DDoS**. Defences include DNSSEC (authenticity), DoH/DoT (privacy) and hardened resolvers.

## Key Points

- **Cache poisoning / spoofing:** inject a fake answer into a resolver's cache (e.g. Kaminsky attack). Mitigated by random query IDs and source ports, and by DNSSEC.
- **DNS hijacking:** changing a domain's records at the registrar or redirecting users' resolver settings.
- **DNS amplification:** small spoofed queries produce large answers aimed at a victim (DDoS).
- **DNS tunnelling:** hiding data or command-and-control traffic inside DNS queries.
- **Privacy:** plain DNS reveals every lookup → **DoH** (DNS over HTTPS) and **DoT** (DNS over TLS, port 853).
- Other controls: registrar lock and MFA, rate limiting, response policy zones (block malicious domains).

## Example

```mermaid
sequenceDiagram
    participant C as Client
    participant R as Resolver
    participant X as Attacker
    participant A as Real authoritative server
    C->>R: bank.com?
    R->>A: bank.com?
    X-->>R: forged reply: bank.com = 6.6.6.6 (arrives first)
    A-->>R: real reply (ignored, too late)
    R-->>C: 6.6.6.6 (poisoned and cached)
```

## Interview Questions

> [!question]- What is DNS cache poisoning?
> An attacker gets a resolver to accept and cache a forged DNS answer, so everyone using that resolver is sent to the attacker's IP until the record expires.

> [!question]- How do DoH and DoT differ from DNSSEC?
> DoH and DoT encrypt the channel between client and resolver for privacy and to stop on-path tampering. DNSSEC signs the records themselves so any resolver can verify they are authentic, but doesn't encrypt anything.

> [!question]- What is a DNS amplification attack?
> An attacker sends small DNS queries with the victim's IP spoofed as the source to open resolvers, which send much larger responses to the victim, flooding it.

---
[[cn-078-dns-record-types|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-080-dnssec|Next →]]
