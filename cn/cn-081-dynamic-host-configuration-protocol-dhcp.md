---
course: Computer Networks
module: 9
module_name: "NAT and Internet Edge Networking"
order: 81
title: "Dynamic Host Configuration Protocol (DHCP)"
difficulty: Basic
tags: [cn, cn-module-9]
status: todo
---
# Dynamic Host Configuration Protocol (DHCP)

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 9: NAT and Internet Edge Networking</span>

> [!abstract] Concept
> **DHCP (Dynamic Host Configuration Protocol)** automatically gives devices an **IP address** and other network settings (subnet mask, default gateway, DNS servers) when they join a network. Addresses are **leased** for a limited time and must be renewed. The exchange is the four-step **DORA**: Discover, Offer, Request, Acknowledge.

## Key Points

- Runs over **UDP**: server port **67**, client port **68**.
- **Discover** is broadcast (the client has no IP yet: source 0.0.0.0, destination 255.255.255.255).
- Lease renewal at **50% (T1)** of the lease with the same server, rebinding at **87.5% (T2)** with any server.
- **DHCP relay agent** (ip helper) forwards broadcasts to a server on another subnet.
- **Reservations** give a device the same IP every time (based on its MAC address).
- Security: rogue DHCP servers can hijack traffic → **DHCP snooping** on switches.

## Example

```mermaid
sequenceDiagram
    participant C as New laptop (0.0.0.0)
    participant S as DHCP server
    C->>S: DHCPDISCOVER (broadcast)
    S-->>C: DHCPOFFER 192.168.1.50, mask, gateway, DNS, lease 24h
    C->>S: DHCPREQUEST for 192.168.1.50 (broadcast)
    S-->>C: DHCPACK (lease confirmed)
    Note over C: Uses 192.168.1.50, renews at 12h (T1)
```

## Interview Questions

> [!question]- Explain the DHCP DORA process.
> Discover: the client broadcasts to find servers. Offer: a server offers an IP and settings. Request: the client broadcasts which offer it accepts. Acknowledge: the server confirms the lease.

> [!question]- Why is DHCPREQUEST broadcast even though the client knows the server?
> So that all DHCP servers that made offers learn which one was accepted, and the others can release their offered addresses.

> [!question]- How does DHCP work across subnets?
> Broadcasts don't cross routers, so a DHCP relay agent on the router forwards the client's broadcast as unicast to the DHCP server and relays the replies back.

---
[[cn-080-dnssec|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-082-what-is-switching-and-why|Next →]]
