---
course: Computer Networks
module: 9
module_name: "NAT and Internet Edge Networking"
order: 72
title: "NAT and Why do we need it?"
difficulty: Basic
tags: [cn, cn-module-9]
status: todo
---
# NAT and Why do we need it?

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 9: NAT and Internet Edge Networking</span>

> [!abstract] Concept
> **NAT (Network Address Translation)** lets many devices with **private IP addresses** share **one (or a few) public IP addresses**. The router rewrites addresses (and usually ports) in packets as they cross between the private network and the internet, and keeps a **translation table** to send replies back to the right device.

## Key Points

- Main reason: **IPv4 address exhaustion** (only about 4.3 billion addresses).
- Private ranges (RFC 1918): `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, not routable on the internet.
- Home routers do NAT so a whole household shares one public IP.
- Side effect: hides internal addresses and blocks unsolicited inbound connections (not a real firewall, though).
- Lets you change ISPs or renumber without changing internal addresses.
- IPv6 has enough addresses that NAT isn't needed, though firewalls are still used.

## Example

```mermaid
flowchart LR
    L1["Laptop 192.168.1.10"] --> R
    L2["Phone 192.168.1.11"] --> R
    L3["TV 192.168.1.12"] --> R
    R["NAT router<br/>public IP 203.0.113.5"] --> I((Internet))
```
All three devices appear on the internet as **203.0.113.5**.

## Interview Questions

> [!question]- Why do we need NAT?
> Mainly because there aren't enough public IPv4 addresses. NAT lets many hosts with private addresses share one public address, and as a side effect hides internal addressing.

> [!question]- What are the private IPv4 address ranges?
> 10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16 (RFC 1918).

> [!question]- Is NAT a security feature?
> Not by design. It blocks unsolicited inbound connections as a side effect, but proper security still needs a firewall.

---
[[cn-071-email-protocols|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-073-nat-packet-flow|Next →]]
