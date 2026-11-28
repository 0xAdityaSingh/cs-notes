---
course: Computer Networks
module: 5
module_name: "Network Layer: IP Addressing"
order: 44
title: "IPv6 over IPv4"
difficulty: Core
tags: [cn, cn-module-5]
status: todo
---
# IPv6 over IPv4

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 5: Network Layer: IP Addressing</span>

> [!abstract] Concept
> The internet can't switch from IPv4 to IPv6 overnight, so **transition mechanisms** let them coexist: **dual stack** (run both), **tunnelling** (carry IPv6 packets inside IPv4 packets across IPv4-only networks) and **translation** (convert between IPv6 and IPv4, e.g. NAT64).

## Key Points

- **Dual stack:** hosts and routers run IPv4 and IPv6 together; the preferred approach. Happy Eyeballs picks whichever connects faster.
- **Tunnelling (IPv6-in-IPv4):** IPv6 packet becomes the payload of an IPv4 packet (protocol number **41**). Types: manual tunnels, 6to4, 6rd, Teredo (through NAT, over UDP).
- **Translation:** **NAT64 + DNS64** let IPv6-only clients reach IPv4-only servers; 464XLAT on mobile networks.
- Tunnels add overhead (20-byte IPv4 header) and can complicate MTU and troubleshooting.
- Many deprecated mechanisms (6to4, Teredo) are disabled by default today.

## Example

```mermaid
flowchart LR
    A["IPv6 host"] --> R1["Tunnel endpoint (dual stack)"]
    R1 -->|"IPv4 packet, protocol 41, carrying the IPv6 packet"| N[IPv4-only network]
    N --> R2["Tunnel endpoint (dual stack)"]
    R2 --> B["IPv6 host"]
```

## Interview Questions

> [!question]- What are the main IPv4-to-IPv6 transition strategies?
> Dual stack (run both protocols), tunnelling (encapsulate IPv6 in IPv4 across IPv4-only paths) and translation (NAT64/DNS64 converting between the two).

> [!question]- How does IPv6-in-IPv4 tunnelling work?
> The tunnel entry point wraps each IPv6 packet as the payload of an IPv4 packet with protocol number 41; the exit point removes the IPv4 header and forwards the original IPv6 packet.

> [!question]- What do NAT64 and DNS64 do?
> DNS64 synthesises IPv6 (AAAA) addresses for IPv4-only servers by embedding the IPv4 address in a NAT64 prefix; NAT64 translates the IPv6 packets sent to that prefix into IPv4 packets and back.

---
[[cn-043-ipv6-datagram|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-045-router-vs-forwarding|Next →]]
