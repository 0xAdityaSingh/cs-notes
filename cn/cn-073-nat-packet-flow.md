---
course: Computer Networks
module: 9
module_name: "NAT and Internet Edge Networking"
order: 73
title: "NAT Packet Flow"
difficulty: Core
tags: [cn, cn-module-9]
status: todo
---
# NAT Packet Flow

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 9: NAT and Internet Edge Networking</span>

> [!abstract] Concept
> When a private host sends a packet to the internet, the NAT router **rewrites the source IP (and port)** to its public address and a chosen port, and **records the mapping**. When the reply comes back to that public IP and port, the router looks up the table and **rewrites the destination** back to the private host.

## Key Points

- Outbound: replace source `private IP:port` with `public IP:new port`; store the mapping.
- Inbound reply: match destination `public IP:port` in the table; restore `private IP:port`.
- Recalculate the IP and TCP/UDP **checksums** after rewriting.
- Mappings expire after inactivity (UDP quickly, TCP after close or a longer timeout).
- Unsolicited inbound packets with no matching entry are dropped (unless port forwarding is set up).
- This port-based variant is **PAT / NAPT** (NAT overload), the most common form.

## Example

```mermaid
sequenceDiagram
    participant H as Host 192.168.1.10
    participant R as NAT router 203.0.113.5
    participant W as Web server 93.184.216.34
    H->>R: src 192.168.1.10:51000 dst 93.184.216.34:443
    R->>R: add mapping 203.0.113.5:62001 = 192.168.1.10:51000
    R->>W: src 203.0.113.5:62001 dst 93.184.216.34:443
    W-->>R: src 93.184.216.34:443 dst 203.0.113.5:62001
    R->>R: look up 62001 → 192.168.1.10:51000
    R-->>H: src 93.184.216.34:443 dst 192.168.1.10:51000
```

| Inside (private) | Outside (public) | Remote |
|---|---|---|
| 192.168.1.10:51000 | 203.0.113.5:62001 | 93.184.216.34:443 |
| 192.168.1.11:51000 | 203.0.113.5:62002 | 93.184.216.34:443 |

## Interview Questions

> [!question]- What does a NAT router change in an outgoing packet?
> The source IP address (to its public IP) and, with PAT, the source port, and then it updates the checksums and stores the mapping.

> [!question]- How does the router know which device a reply belongs to?
> It looks up the destination public port of the reply in its translation table, which maps it to the original private IP and port.

> [!question]- Why do two devices using the same source port not conflict?
> The router assigns them different public ports, so each mapping in the table is unique.

---
[[cn-072-nat-and-why-do-we-need-it|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-074-types-of-nat|Next →]]
