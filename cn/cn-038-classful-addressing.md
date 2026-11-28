---
course: Computer Networks
module: 5
module_name: "Network Layer: IP Addressing"
order: 38
title: "Classful Addressing"
difficulty: Basic
tags: [cn, cn-module-5]
status: todo
---
# Classful Addressing

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 5: Network Layer: IP Addressing</span>

> [!abstract] Concept
> **Classful addressing** was the original IPv4 scheme. The **first bits** of an address fix its **class**, and the class fixes where the network part ends: **A** (/8), **B** (/16) or **C** (/24). Classes D and E are for multicast and experimental use. It wasted huge amounts of address space and was replaced by **CIDR** in 1993.

## Key Points

- Class is identified by the leading bits: A `0`, B `10`, C `110`, D `1110`, E `1111`.
- Class A: 126 usable networks (0 and 127 reserved) × **16,777,214** hosts.
- Class B: **16,384** networks × **65,534** hosts.
- Class C: **2,097,152** networks × **254** hosts.
- Problem: an organisation needing 300 hosts had to take a whole class B (65,534 hosts), wasting over 99%.
- Still useful for exams and for knowing default masks.

## Example

| Class | Leading bits | First octet | Default mask | Networks | Hosts per network |
|---|---|---|---|---|---|
| A | 0 | 1 – 126 | 255.0.0.0 (/8) | 126 usable (2⁷ = 128) | 16,777,214 |
| B | 10 | 128 – 191 | 255.255.0.0 (/16) | 16,384 | 65,534 |
| C | 110 | 192 – 223 | 255.255.255.0 (/24) | 2,097,152 | 254 |
| D | 1110 | 224 – 239 | n/a (multicast) | n/a | n/a |
| E | 1111 | 240 – 255 | n/a (reserved) | n/a | n/a |

127.x.x.x falls in class A's range but is reserved for loopback.

## Interview Questions

> [!question]- Which class is 172.20.5.4 and what is its default mask?
> Class B (first octet 128–191), default mask 255.255.0.0 (/16).

> [!question]- How many hosts does a class C network support?
> 2⁸ − 2 = 254 usable hosts.

> [!question]- Why was classful addressing abandoned?
> Its fixed /8, /16, /24 boundaries wasted address space (organisations got far more addresses than they needed) and bloated routing tables. CIDR allows any prefix length and route aggregation.

---
[[cn-037-private-vs-public-ip|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-039-subnetting|Next →]]
