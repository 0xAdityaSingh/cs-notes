---
course: Computer Networks
module: 9
module_name: "NAT and Internet Edge Networking"
order: 74
title: "Types of NAT"
difficulty: Basic
tags: [cn, cn-module-9]
status: todo
---
# Types of NAT

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 9: NAT and Internet Edge Networking</span>

> [!abstract] Concept
> NAT comes in three main forms. **Static NAT** maps one private IP to one fixed public IP. **Dynamic NAT** maps private IPs to public IPs taken from a **pool** as needed. **PAT (Port Address Translation, NAT overload)** maps many private IPs to **one** public IP using different **ports**, which is what home routers do.

## Key Points

- **Static NAT:** one-to-one, permanent; used for servers that must be reachable from outside.
- **Dynamic NAT:** one-to-one but temporary, from a pool; if the pool runs out, new hosts can't get out.
- **PAT / NAPT:** many-to-one using ports; about 64K ports per public IP per protocol.
- Behaviour types also matter for peer-to-peer apps: **full cone**, **restricted cone**, **port-restricted cone** and **symmetric** NAT.
- Symmetric NAT uses a different mapping per destination, which breaks simple NAT traversal and needs relays (TURN).
- **CGNAT** (carrier-grade NAT): the ISP adds another NAT layer shared by many customers.

## Example

| Type | Mapping | Public IPs needed | Typical use |
|---|---|---|---|
| Static NAT | 1 private ↔ 1 public, fixed | One per host | Hosting a server |
| Dynamic NAT | 1 private ↔ 1 public from a pool | Pool | Older enterprise setups |
| PAT (overload) | Many private → 1 public, by port | One | Home and office routers |

## Interview Questions

> [!question]- Static vs dynamic NAT?
> Static NAT is a permanent one-to-one mapping between a private and public IP; dynamic NAT assigns a public IP from a pool to a private host temporarily, as needed.

> [!question]- What is PAT?
> Port Address Translation (NAT overload): many private hosts share one public IP, distinguished by unique source ports in the translation table.

> [!question]- Why does symmetric NAT make peer-to-peer connections hard?
> It creates a different public port for each destination, so a peer can't predict the port to reach you from your mapping with a STUN server. Connections then fall back to a relay (TURN).

---
[[cn-073-nat-packet-flow|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-075-snat-dnat-and-port-forwarding|Next →]]
