---
course: Computer Networks
module: 5
module_name: "Network Layer: IP Addressing"
order: 34
title: "IPv4 Introduction"
difficulty: Basic
tags: [cn, cn-module-5]
status: todo
---
# IPv4 Introduction

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 5: Network Layer: IP Addressing</span>

> [!abstract] Concept
> **IPv4** is the fourth version of the Internet Protocol and still carries most internet traffic. An IPv4 address is a **32-bit** number written as four decimal **octets** (dotted decimal, e.g. `192.168.1.10`). Each address has a **network part** and a **host part**, separated by the **subnet mask** or prefix length.

## Key Points

- Address space: 2³² ≈ **4.3 billion** addresses, effectively exhausted (IANA ran out in 2011).
- Notation: `192.168.1.10/24` → the first 24 bits are the network, the last 8 the host.
- Special addresses: `0.0.0.0` (this host / default route), `127.0.0.0/8` (loopback), `255.255.255.255` (limited broadcast), `169.254.0.0/16` (link-local / APIPA).
- Each subnet's first address is the **network address** and the last is the **broadcast address**; neither is assigned to a host.
- Exhaustion workarounds: **CIDR**, **NAT**, private addressing, and moving to **IPv6**.

## Example

`192.168.1.10` in binary:

| Octet | 192 | 168 | 1 | 10 |
|---|---|---|---|---|
| Binary | 11000000 | 10101000 | 00000001 | 00001010 |

With `/24` (mask `255.255.255.0`): network `192.168.1.0`, broadcast `192.168.1.255`, usable hosts `192.168.1.1`–`192.168.1.254` (254 hosts).

## Interview Questions

> [!question]- How many bits is an IPv4 address and how many addresses exist?
> 32 bits, so 2³² = 4,294,967,296 addresses in total.

> [!question]- What is 127.0.0.1?
> The loopback address. Packets sent to anything in 127.0.0.0/8 never leave the host; it's used to test the local network stack.

> [!question]- Why can't the first and last address of a subnet be assigned to hosts?
> The first (all host bits 0) identifies the network itself, and the last (all host bits 1) is the subnet's broadcast address.

---
[[cn-033-introduction-to-network-layer|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-035-ipv4-datagram|Next →]]
