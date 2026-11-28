---
course: Computer Networks
module: 11
module_name: "Network Security"
order: 98
title: "Firewalls and Types"
difficulty: Core
tags: [cn, cn-module-11]
status: todo
---
# Firewalls and Types

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 11: Network Security</span>

> [!abstract] Concept
> A **firewall** enforces a security policy between networks of different trust levels by **allowing or blocking traffic** according to rules. Firewalls range from simple **packet filters** that look at headers, to **stateful** firewalls that track connections, to **application-layer** firewalls and **next-generation firewalls (NGFW)** that inspect content and identify applications and users.

## Key Points

- **Packet-filtering (stateless):** checks each packet's source/destination IP, ports and protocol against ACL rules; fast but can't see connection context.
- **Stateful inspection:** tracks connection state (e.g. TCP handshake) and allows return traffic automatically.
- **Application-level gateway (proxy):** terminates and re-creates connections, understands protocols like HTTP/FTP; strong control, more overhead.
- **Circuit-level gateway:** validates TCP/UDP sessions (e.g. SOCKS) without inspecting content.
- **NGFW:** stateful + deep packet inspection + application awareness + IPS + user identity.
- **Web Application Firewall (WAF):** protects web apps from SQL injection, XSS, etc.
- Deployment: network (perimeter, between segments) or host-based (iptables/nftables, Windows Defender Firewall). Rules are evaluated top-down with a **default deny**.

## Example

```bash
# Linux iptables: default deny inbound, allow established traffic, SSH and HTTPS
iptables -P INPUT DROP
iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
iptables -A INPUT -p tcp --dport 22 -s 10.0.0.0/8 -j ACCEPT
iptables -A INPUT -p tcp --dport 443 -j ACCEPT
```

## Interview Questions

> [!question]- Stateless vs stateful firewall?
> A stateless packet filter evaluates every packet independently against rules. A stateful firewall tracks connection state, so it can automatically allow replies to established connections and reject packets that don't belong to any valid session.

> [!question]- What is a next-generation firewall?
> A firewall that combines stateful inspection with deep packet inspection, application identification, intrusion prevention and user-aware policies.

> [!question]- Why should firewall rules end with a default deny?
> Anything not explicitly allowed is blocked, so mistakes or forgotten services fail closed instead of being exposed.

---
[[cn-097-common-network-security-threats|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-099-firewall-type-comparison-l3-l4-and-l7|Next →]]
