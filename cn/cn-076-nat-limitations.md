---
course: Computer Networks
module: 9
module_name: "NAT and Internet Edge Networking"
order: 76
title: "NAT Limitations"
difficulty: Core
tags: [cn, cn-module-9]
status: todo
---
# NAT Limitations

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 9: NAT and Internet Edge Networking</span>

> [!abstract] Concept
> NAT solved IPv4 scarcity but **breaks the end-to-end principle**: hosts behind NAT can't be reached directly. This complicates **peer-to-peer** apps, protocols that carry IP addresses inside their payload, and some security mechanisms, and it adds state and overhead to routers.

## Key Points

- **No inbound connections** without port forwarding → hard to host servers, games, VoIP.
- Protocols that embed IPs in payloads (FTP active mode, SIP) need **ALGs** (application-level gateways) to rewrite them.
- **IPsec AH** breaks because NAT changes the IP header it authenticates; ESP needs NAT-T (UDP encapsulation).
- Peer-to-peer needs traversal tricks: **STUN**, **TURN**, **ICE**, UDP hole punching.
- Router keeps per-connection state → memory/CPU cost, table exhaustion, timeouts breaking idle connections.
- **CGNAT** makes many users share one IP: logging, abuse tracking and IP-based rate limiting get harder.
- The long-term fix is **IPv6**, which gives every device a global address.

## Interview Questions

> [!question]- Why does NAT break peer-to-peer applications?
> Hosts behind NAT have no public address or port that outsiders can connect to, so two peers behind different NATs can't directly start a connection without traversal techniques like STUN/ICE hole punching or a TURN relay.

> [!question]- Why does NAT break some protocols like active FTP or SIP?
> They put IP addresses and ports inside the payload. NAT only rewrites headers, so the embedded addresses are wrong unless an application-level gateway rewrites them.

> [!question]- What is the long-term solution to NAT's problems?
> IPv6, whose huge address space gives every device a globally routable address, restoring end-to-end connectivity (with firewalls for security).

---
[[cn-075-snat-dnat-and-port-forwarding|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-077-dns|Next →]]
