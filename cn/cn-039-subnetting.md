---
course: Computer Networks
module: 5
module_name: "Network Layer: IP Addressing"
order: 39
title: "Subnetting"
difficulty: Core
tags: [cn, cn-module-5]
status: todo
---
# Subnetting

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 5: Network Layer: IP Addressing</span>

> [!abstract] Concept
> **Subnetting** divides one network into smaller **subnets** by **borrowing bits from the host part** for a subnet ID. It reduces broadcast domains, improves security and uses addresses efficiently. Each borrowed bit **doubles the number of subnets** and **halves the hosts per subnet**.

## Key Points

- Subnets created = 2^(borrowed bits). Usable hosts per subnet = 2^(host bits) − 2.
- **Block size** = 256 − (mask's interesting octet); subnets start at multiples of it.
- Network address = IP AND mask; broadcast = network address with all host bits set to 1.
- `/30` gives 2 usable hosts (point-to-point links); `/31` is allowed for point-to-point (RFC 3021) with no network or broadcast address.
- **VLSM** (variable-length subnet masks): give each subnet a different prefix length to fit its host count; allocate the largest first.

## Example

**Split 192.168.10.0/24 into 4 subnets** (borrow 2 bits → /26, mask 255.255.255.192, block size 64):

| Subnet | Network | First host | Last host | Broadcast | Hosts |
|---|---|---|---|---|---|
| 1 | 192.168.10.0/26 | .1 | .62 | .63 | 62 |
| 2 | 192.168.10.64/26 | .65 | .126 | .127 | 62 |
| 3 | 192.168.10.128/26 | .129 | .190 | .191 | 62 |
| 4 | 192.168.10.192/26 | .193 | .254 | .255 | 62 |

**Which subnet is 172.16.45.130/20 in?** Mask 255.255.240.0, block size 16 in the third octet → 45 falls in 32–47. Network **172.16.32.0/20**, broadcast **172.16.47.255**, **4,094** usable hosts.

**VLSM for 192.168.1.0/24** with needs of 100, 50, 25 and 2 hosts (largest first):

| Need | Subnet | Mask | Usable range | Broadcast | Usable hosts |
|---|---|---|---|---|---|
| 100 | 192.168.1.0/25 | 255.255.255.128 | .1 – .126 | .127 | 126 |
| 50 | 192.168.1.128/26 | 255.255.255.192 | .129 – .190 | .191 | 62 |
| 25 | 192.168.1.192/27 | 255.255.255.224 | .193 – .222 | .223 | 30 |
| 2 | 192.168.1.224/30 | 255.255.255.252 | .225 – .226 | .227 | 2 |

## Interview Questions

> [!question]- How many subnets and hosts do you get by subnetting a /24 into /27s?
> 3 borrowed bits → 2³ = 8 subnets, each with 2⁵ − 2 = 30 usable hosts.

> [!question]- Find the network and broadcast address of 10.1.2.200/27.
> Mask 255.255.255.224, block size 32: 200 falls in 192–223, so network 10.1.2.192 and broadcast 10.1.2.223 (30 usable hosts).

> [!question]- Why allocate the largest subnet first in VLSM?
> Larger blocks must start on boundaries that are multiples of their size; allocating big blocks first keeps them aligned and avoids leaving unusable gaps.

---
[[cn-038-classful-addressing|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-040-common-interview-questions|Next →]]
