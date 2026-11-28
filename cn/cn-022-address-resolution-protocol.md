---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 22
title: "Address Resolution Protocol"
difficulty: Core
tags: [cn, cn-module-3]
status: todo
---
# Address Resolution Protocol

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> To send an IP packet on a LAN, a host needs the **MAC address** of the next hop. **ARP (Address Resolution Protocol)** finds it: the host **broadcasts** "Who has IP 192.168.1.20?", and the owner **unicasts** back "192.168.1.20 is at aa:bb:cc:…". The answer is stored in the **ARP cache** for a while.

## Key Points

- ARP request: broadcast to `FF:FF:FF:FF:FF:FF`. ARP reply: unicast.
- For destinations **outside** the subnet, the host ARPs for its **default gateway**, not the remote host.
- **ARP cache** entries expire (seconds to minutes); view with `arp -a` or `ip neigh`.
- **Gratuitous ARP:** a host announces its own IP-MAC mapping (detects duplicates, updates others after failover).
- **Proxy ARP:** a router answers on behalf of hosts on another network.
- **ARP spoofing / poisoning:** attackers send fake replies to become man-in-the-middle; defended by **Dynamic ARP Inspection**, static entries.
- IPv6 replaces ARP with **Neighbor Discovery (NDP)** over ICMPv6.

## Example

```mermaid
sequenceDiagram
    participant A as Host A (192.168.1.10)
    participant LAN as All hosts on the LAN
    participant B as Host B (192.168.1.20)
    A->>LAN: ARP request (broadcast): who has 192.168.1.20?
    B-->>A: ARP reply (unicast): 192.168.1.20 is at aa:bb:cc:dd:ee:02
    A->>A: cache 192.168.1.20 → aa:bb:cc:dd:ee:02
    A->>B: Ethernet frame to aa:bb:cc:dd:ee:02 carrying the IP packet
```

## Interview Questions

> [!question]- What does ARP do?
> It resolves an IPv4 address to the MAC address of the device on the local network, using a broadcast request and a unicast reply.

> [!question]- What MAC address does a host ARP for when sending to a server on the Internet?
> Its default gateway's MAC address, because the packet must first go to the router; the destination IP in the packet stays the server's IP.

> [!question]- What is ARP spoofing?
> An attack where a host sends forged ARP replies associating its MAC with another IP (e.g. the gateway), so traffic meant for that IP goes to the attacker, enabling man-in-the-middle attacks.

---
[[cn-021-medium-access-and-csma|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-023-network-access-control|Next →]]
