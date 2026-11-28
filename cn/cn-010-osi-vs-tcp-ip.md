---
course: Computer Networks
module: 2
module_name: "Network Models"
order: 10
title: "OSI vs TCP/IP"
difficulty: Core
tags: [cn, cn-module-2]
status: todo
---
# OSI vs TCP/IP

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 2: Network Models</span>

> [!abstract] Concept
> **OSI** is a 7-layer, protocol-independent **reference model** designed before its protocols. **TCP/IP** is a 4-layer model built around **protocols that already worked** and became the Internet. OSI is used for concepts and troubleshooting; TCP/IP is what runs on real networks.

## Key Points

- Layers: OSI has 7; TCP/IP has 4 (or 5 in teaching).
- OSI separates Session and Presentation; TCP/IP folds them into Application.
- OSI: model first, then protocols (which mostly failed in the market). TCP/IP: protocols first, model describes them.
- OSI cleanly separates **services, interfaces and protocols**; TCP/IP is less strict.
- OSI's network layer supports connectionless and connection-oriented service; TCP/IP's Internet layer is connectionless only, with both options at transport.

## Example

| OSI | TCP/IP |
|---|---|
| 7 Application, 6 Presentation, 5 Session | Application |
| 4 Transport | Transport |
| 3 Network | Internet |
| 2 Data Link, 1 Physical | Link (Network Access) |

| | OSI | TCP/IP |
|---|---|---|
| Layers | 7 | 4 |
| Origin | ISO reference model | DARPA / IETF working protocols |
| Use today | Teaching, troubleshooting | The Internet |
| Network layer | Connectionless + connection-oriented | Connectionless (IP) |

## Interview Questions

> [!question]- Main differences between OSI and TCP/IP?
> OSI has 7 layers and was designed as a generic model before protocols existed; TCP/IP has 4 layers and was built from working protocols. TCP/IP merges session and presentation into application, and it is the model actually used on the Internet.

> [!question]- Why did TCP/IP win over OSI?
> TCP/IP had working, free implementations (e.g. in BSD UNIX) and was already deployed on ARPANET, while OSI protocols were complex, late and expensive.

> [!question]- Why is OSI still taught?
> Its finer layering gives a clear vocabulary for discussing and troubleshooting networks (e.g. 'Layer 2 issue', 'L7 load balancer').

---
[[cn-009-tcp-ip-model|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-011-encapsulation-and-decapsulation|Next →]]
