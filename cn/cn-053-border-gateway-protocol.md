---
course: Computer Networks
module: 6
module_name: "Network Layer: Routing"
order: 53
title: "Border Gateway Protocol"
difficulty: Pro
tags: [cn, cn-module-6]
status: todo
---
# Border Gateway Protocol

<span class="badge pro">Pro</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 6: Network Layer: Routing</span>

> [!abstract] Concept
> **BGP (Border Gateway Protocol)** is the routing protocol **between autonomous systems (ASes)**, the networks run by ISPs, clouds and large companies. It's what glues the Internet together. BGP is a **path vector** protocol: each route carries the **list of ASes** it has passed through, and routers choose routes based on **policies and path attributes**, not just shortest distance.

## Key Points

- Each organisation's network is an **AS** with an **AS number** (e.g. AS15169 = Google).
- **eBGP** runs between different ASes; **iBGP** distributes externally learned routes inside one AS.
- Runs over **TCP port 179**; sends incremental updates; peers are configured explicitly.
- **AS_PATH** prevents loops: a router rejects a route whose path already contains its own AS.
- Best-path selection uses attributes in order, e.g. highest **LOCAL_PREF**, shortest **AS_PATH**, lowest **MED**, eBGP over iBGP, lowest IGP cost to the next hop...
- Policy-driven: business relationships (customer, peer, provider) decide what is advertised and preferred.
- Weaknesses: slow convergence, and trust-based, so mistakes or attacks cause **route leaks** and **prefix hijacks** (mitigated by RPKI).

## Example

```mermaid
flowchart LR
    subgraph AS100["AS 100 (your ISP)"]
        R1[Border router]
    end
    subgraph AS200["AS 200 (transit)"]
        R2[Border router]
    end
    subgraph AS300["AS 300 (owns 203.0.113.0/24)"]
        R3[Border router]
    end
    R3 -->|"203.0.113.0/24, AS_PATH: 300"| R2
    R2 -->|"203.0.113.0/24, AS_PATH: 200 300"| R1
```
AS 100 learns that it can reach `203.0.113.0/24` through AS 200 then AS 300. If AS 300 ever received that route back, it would see its own number in the path and reject it.

## Interview Questions

> [!question]- What is BGP and why is it needed?
> BGP is the path vector protocol used to exchange routing information between autonomous systems on the Internet. Interior protocols like OSPF can't scale to the whole Internet or express the business policies that govern which networks carry whose traffic.

> [!question]- How does BGP prevent routing loops?
> Each route carries an AS_PATH listing every AS it has traversed. A router discards any route whose AS_PATH already contains its own AS number.

> [!question]- eBGP vs iBGP?
> eBGP sessions run between routers in different ASes, exchanging routes across organisational boundaries. iBGP sessions run between routers in the same AS, so all border routers share the externally learned routes.

---
[[cn-052-hybrid-routing-and-eigrp|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-054-transport-layer-introduction|Next →]]
