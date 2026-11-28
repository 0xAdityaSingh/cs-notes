---
course: Computer Networks
module: 5
module_name: "Network Layer: IP Addressing"
order: 37
title: "Private vs Public IP"
difficulty: Basic
tags: [cn, cn-module-5]
status: todo
---
# Private vs Public IP

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 5: Network Layer: IP Addressing</span>

> [!abstract] Concept
> **Public IP addresses** are globally unique and routable on the internet; they're assigned by ISPs and regional registries. **Private IP addresses** come from reserved ranges (RFC 1918) that anyone can use inside their own network but that are **never routed on the public internet**. **NAT** translates between the two.

## Key Points

- Private ranges: **10.0.0.0/8**, **172.16.0.0/12** (172.16.0.0–172.31.255.255), **192.168.0.0/16**.
- The same private addresses are reused in millions of homes and offices.
- Private hosts reach the internet through **NAT** on the router, sharing one (or a few) public IPs.
- Private addressing conserves IPv4 space and hides internal structure.
- Other non-public ranges: `100.64.0.0/10` (carrier-grade NAT), `169.254.0.0/16` (link-local), `127.0.0.0/8` (loopback).

## Example

| Range | CIDR | Addresses |
|---|---|---|
| 10.0.0.0 – 10.255.255.255 | 10.0.0.0/8 | 16,777,216 |
| 172.16.0.0 – 172.31.255.255 | 172.16.0.0/12 | 1,048,576 |
| 192.168.0.0 – 192.168.255.255 | 192.168.0.0/16 | 65,536 |

```mermaid
flowchart LR
    L1["Laptop 192.168.1.10"] --> R["Home router (NAT) public 203.0.113.7"]
    L2["Phone 192.168.1.11"] --> R
    R --> I((Internet))
```

## Interview Questions

> [!question]- List the private IPv4 address ranges.
> 10.0.0.0/8, 172.16.0.0/12 (172.16.0.0 to 172.31.255.255) and 192.168.0.0/16.

> [!question]- Can a private IP address be reached from the internet?
> Not directly: internet routers don't route private ranges. Inbound access needs NAT port forwarding, a VPN, or a reverse proxy with a public address.

> [!question]- Why were private addresses introduced?
> To slow IPv4 exhaustion: organisations can number internal hosts freely and share a small number of public addresses through NAT.

---
[[cn-036-ip-addressing-modes|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-038-classful-addressing|Next →]]
