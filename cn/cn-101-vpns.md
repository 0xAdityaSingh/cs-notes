---
course: Computer Networks
module: 11
module_name: "Network Security"
order: 101
title: "VPNs"
difficulty: Core
tags: [cn, cn-module-11]
status: todo
---
# VPNs

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 11: Network Security</span>

> [!abstract] Concept
> A **VPN (Virtual Private Network)** creates an **encrypted tunnel** over an untrusted network (usually the Internet), so traffic between two endpoints is **private and authenticated** as if they were on the same private network. VPNs connect remote users to a company network (**remote access**) or link whole offices together (**site-to-site**).

## Key Points

- **Tunnelling:** the original packet is encrypted and encapsulated inside a new packet addressed to the VPN gateway.
- **Site-to-site:** gateway to gateway, often **IPsec**; users don't run any client.
- **Remote access:** client to gateway, using **IPsec**, **SSL/TLS VPN** (OpenVPN, AnyConnect) or **WireGuard**.
- **IPsec** modes: **tunnel** (encrypts the whole packet, gateway-to-gateway) vs **transport** (encrypts the payload only, host-to-host); protocols **AH** (integrity) and **ESP** (encryption + integrity); keys via **IKE**.
- **Split tunnelling:** only company traffic goes through the VPN; the rest goes directly to the Internet.
- VPNs grant broad network access once connected, which is why **zero trust** models are replacing them.

## Example

```mermaid
flowchart LR
    L[Laptop at a cafe] -->|"encrypted tunnel over the Internet"| G[VPN gateway]
    G --> S1[Internal file server]
    G --> S2[Internal database]
```
Packet inside the tunnel: `[ new IP header → gateway | ESP | encrypted original packet (IP header + data) | ESP auth ]`

## Interview Questions

> [!question]- What is a VPN?
> A secure, encrypted tunnel over a public network that lets devices or sites communicate privately as if they were on the same internal network.

> [!question]- IPsec tunnel mode vs transport mode?
> Tunnel mode encrypts and encapsulates the entire original IP packet inside a new one (used between gateways); transport mode encrypts only the payload and keeps the original IP header (used host to host).

> [!question]- What is split tunnelling?
> Routing only traffic destined for the private network through the VPN while other Internet traffic goes directly out. It saves bandwidth but bypasses the corporate security controls for that traffic.

---
[[cn-100-idps|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-102-zero-trust-architecture|Next →]]
