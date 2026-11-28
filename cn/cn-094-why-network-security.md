---
course: Computer Networks
module: 11
module_name: "Network Security"
order: 94
title: "Why Network Security?"
difficulty: Basic
tags: [cn, cn-module-11]
status: todo
---
# Why Network Security?

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 11: Network Security</span>

> [!abstract] Concept
> **Network security** protects data and services as they move across networks that the organisation doesn't fully control. Networks were designed for openness and connectivity, not trust, so attackers can **eavesdrop**, **tamper**, **impersonate** and **disrupt**. Security controls aim to keep systems **confidential, intact and available** while still letting legitimate users work.

## Key Points

- Threats come from outsiders (attackers on the Internet) and insiders (misconfigured or malicious users).
- Original protocols (IP, DNS, SMTP, ARP) had no built-in authentication or encryption.
- Consequences of breaches: data theft, financial loss, downtime, legal penalties (GDPR, HIPAA), loss of reputation.
- Goals are summarised by the **CIA triad**; access is controlled with the **AAA framework**.
- **Defence in depth:** layer controls (firewalls, IDS/IPS, encryption, authentication, monitoring) so one failure isn't fatal.
- Security is a trade-off with usability and cost; it's a continuous process, not a one-time product.

## Example

```mermaid
flowchart LR
    U[User] --> FW[Firewall] --> IPS[IDS / IPS] --> LB[TLS-terminating load balancer] --> APP[App with authentication] --> DB[(Encrypted database)]
```
Defence in depth: an attacker has to get past every layer, not just one.

## Interview Questions

> [!question]- Why is network security needed?
> Networks are shared and largely untrusted; without controls, attackers can intercept, modify or forge traffic and disrupt services, leading to data breaches, financial loss and downtime.

> [!question]- What is defence in depth?
> Using multiple independent layers of security controls (network, host, application, data) so that if one layer fails or is bypassed, others still protect the system.

> [!question]- Why were early Internet protocols insecure?
> They were designed for a small, trusted research community, prioritising connectivity and simplicity; authentication and encryption weren't built in and had to be added later (TLS, DNSSEC, IPsec).

---
[[cn-093-faqs-switching|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-095-cia-triad|Next →]]
