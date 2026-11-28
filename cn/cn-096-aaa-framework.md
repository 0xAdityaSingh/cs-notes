---
course: Computer Networks
module: 11
module_name: "Network Security"
order: 96
title: "AAA Framework"
difficulty: Basic
tags: [cn, cn-module-11]
status: todo
---
# AAA Framework

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 11: Network Security</span>

> [!abstract] Concept
> The **AAA framework** controls access to network resources in three steps: **Authentication** (who are you?), **Authorization** (what are you allowed to do?) and **Accounting** (what did you do?). It's implemented centrally with protocols like **RADIUS**, **TACACS+** and **Diameter**, so routers, VPNs and Wi-Fi don't each keep their own user lists.

## Key Points

- **Authentication:** verify identity with something you know (password), have (token, phone) or are (biometrics); **MFA** combines factors.
- **Authorization:** grant permissions after authentication (roles, ACLs, policies, least privilege).
- **Accounting:** log sessions, commands, data usage and time for auditing, billing and forensics.
- **RADIUS:** UDP, combines authentication and authorization, encrypts only the password; common for Wi-Fi (802.1X) and VPNs.
- **TACACS+:** TCP, separates the three As, encrypts the whole payload; common for device administration (Cisco).
- Order matters: you can't authorize someone you haven't authenticated.

## Example

```mermaid
sequenceDiagram
    participant U as User
    participant N as Network device (VPN / Wi-Fi AP)
    participant S as AAA server (RADIUS)
    U->>N: credentials
    N->>S: Access-Request
    S-->>N: Access-Accept + permissions (authentication + authorization)
    N-->>U: access granted
    N->>S: Accounting-Start / Stop (session logs)
```

## Interview Questions

> [!question]- What does AAA stand for?
> Authentication (verifying identity), Authorization (deciding what the authenticated user may do) and Accounting (recording what they did).

> [!question]- Difference between authentication and authorization?
> Authentication proves who you are; authorization determines what you're allowed to access or do once your identity is known.

> [!question]- RADIUS vs TACACS+?
> RADIUS uses UDP, combines authentication and authorization and encrypts only the password; it's typical for network access (Wi-Fi, VPN). TACACS+ uses TCP, separates the three functions and encrypts the entire packet; it's typical for administering network devices.

---
[[cn-095-cia-triad|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-097-common-network-security-threats|Next →]]
