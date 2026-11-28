---
course: Computer Networks
module: 5
module_name: "Network Layer: IP Addressing"
order: 40
title: "Common Interview Questions"
difficulty: Core
tags: [cn, cn-module-5]
status: todo
---
# Common Interview Questions

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 5: Network Layer: IP Addressing</span>

> [!abstract] Concept
> A set of **frequently asked IP addressing questions** that combine classful addressing, subnetting, CIDR and private/public ranges. Work them in binary or with the **block size** trick, and always say which addresses are network and broadcast. Related pages: [[cn-039-subnetting|Subnetting]], [[cn-041-cidr-classless-addressing|CIDR]], [[cn-038-classful-addressing|Classful Addressing]].

## Key Points

- Usable hosts = 2^(32 − prefix) − 2 (except /31 and /32).
- Block size = 256 − the mask's last non-255 octet.
- Network address = IP AND mask; broadcast = last address of the block.
- Two hosts are on the same subnet only if their network addresses (IP AND mask) match.
- Wildcard (host) mask = inverse of the subnet mask (used in ACLs and OSPF).
- /30 → 2 hosts, /29 → 6, /28 → 14, /27 → 30, /26 → 62, /25 → 126, /24 → 254, /22 → 1,022.

## Interview Questions

> [!question]- What subnet mask gives exactly 1,022 usable hosts?
> /22, i.e. 255.255.252.0: 2¹⁰ − 2 = 1,022.

> [!question]- Are 192.168.1.70 and 192.168.1.130 on the same /26 network?
> No. With block size 64, 192.168.1.70 is in 192.168.1.64/26 (.64–.127) while 192.168.1.130 is in 192.168.1.128/26.

> [!question]- What is the wildcard mask of 255.255.255.192?
> 0.0.0.63 (255 − each octet of the mask).

> [!question]- What prefix should a point-to-point link use?
> Traditionally /30 (2 usable hosts). /31 is also allowed for point-to-point links (RFC 3021), saving two addresses.

> [!question]- Can 200.1.4.0/24 through 200.1.7.0/24 be summarised into one route?
> Yes: the four contiguous /24s aggregate into 200.1.4.0/22.

> [!question]- What is the broadcast address of 172.16.45.130/20?
> 172.16.47.255 (network 172.16.32.0/20).

> [!question]- What does 0.0.0.0/0 mean in a routing table?
> The default route: it matches every destination and is used when no more specific route exists.

> [!question]- How many addresses does 172.16.0.0/12 contain, and is it private?
> 2²⁰ = 1,048,576 addresses, and yes, it's one of the three RFC 1918 private ranges (172.16.0.0 to 172.31.255.255).

---
[[cn-039-subnetting|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-041-cidr-classless-addressing|Next →]]
