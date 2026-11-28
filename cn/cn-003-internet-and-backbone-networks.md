---
course: Computer Networks
module: 1
module_name: "CN Foundations"
order: 3
title: "Internet and Backbone Networks"
difficulty: Basic
tags: [cn, cn-module-1]
status: todo
---
# Internet and Backbone Networks

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 1: CN Foundations</span>

> [!abstract] Concept
> The **Internet** is a **network of networks**: tens of thousands of independently run networks (ISPs, companies, universities, clouds) that agree to exchange traffic using the **TCP/IP** protocols. The high-capacity core that carries traffic between regions and continents is the **backbone**, made of large ISPs' fibre links, including undersea cables.

## Key Points

- ISPs form a hierarchy: **Tier 1** (global backbone, reach everything through peering), **Tier 2** (regional, buy transit from Tier 1), **Tier 3** (access ISPs serving homes and businesses).
- **Peering:** two networks exchange traffic for free; **transit:** one pays the other to carry its traffic.
- **IXPs (Internet Exchange Points):** physical locations where many networks interconnect and peer.
- Each independently run network is an **Autonomous System (AS)** with a number (ASN); they exchange routes using **BGP**.
- Over 95% of intercontinental traffic travels through **submarine fibre cables**.
- Content providers (Google, Netflix, Cloudflare) run their own backbones and CDNs close to users.

## Example

```mermaid
flowchart TD
    H[Home user] --> T3[Tier 3: access ISP]
    T3 --> T2[Tier 2: regional ISP]
    T2 --> T1A[Tier 1 ISP]
    T1A <-->|peering| T1B[Tier 1 ISP]
    T1B --> T2B[Tier 2: regional ISP]
    T2B --> DC[Data centre / web server]
    T2 <-->|IXP peering| T2B
```

## Interview Questions

> [!question]- What is meant by 'the Internet is a network of networks'?
> It's made of many independently owned and operated networks (ISPs, enterprises, clouds) that interconnect and exchange traffic using common protocols (TCP/IP) and inter-domain routing (BGP).

> [!question]- What is an Internet backbone?
> The high-capacity core links and routers, mostly owned by large Tier 1 ISPs and including undersea cables, that carry traffic between regions and continents.

> [!question]- What is the difference between peering and transit?
> Peering is a settlement-free agreement where two networks exchange traffic destined for each other's customers. Transit is a paid service where one network carries another's traffic to the rest of the Internet.

---
[[cn-002-network-types|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-004-clients-servers-and-peers|Next →]]
