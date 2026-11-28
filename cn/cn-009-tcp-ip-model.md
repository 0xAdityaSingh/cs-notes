---
course: Computer Networks
module: 2
module_name: "Network Models"
order: 9
title: "TCP/IP Model"
difficulty: Basic
tags: [cn, cn-module-2]
status: todo
---
# TCP/IP Model

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 2: Network Models</span>

> [!abstract] Concept
> The **TCP/IP model** (Internet protocol suite) is the model the **Internet actually uses**. It has 4 layers (often taught as 5): **Link** (Network Access), **Internet**, **Transport** and **Application**. It was built from working protocols first, unlike OSI, which was designed as a model first.

## Key Points

- **Application:** combines OSI's application, presentation and session layers: HTTP, DNS, SMTP, TLS-based apps.
- **Transport:** TCP (reliable, connection-oriented) and UDP (best-effort, connectionless).
- **Internet:** IP addressing and routing, ICMP, best-effort packet delivery.
- **Link / Network Access:** framing and transmission on the local network: Ethernet, Wi-Fi, ARP.
- The **5-layer** teaching version splits Link into Data Link + Physical.
- Defined in RFCs by the IETF; the model follows the protocols, not the other way round.

## Example

![[layers-c3ec36e5.svg]]

## Interview Questions

> [!question]- What are the layers of the TCP/IP model?
> Application, Transport, Internet and Link (Network Access). In the 5-layer version, Link is split into Data Link and Physical.

> [!question]- Which OSI layers map to the TCP/IP application layer?
> OSI's Application, Presentation and Session layers.

> [!question]- Which layer does IP belong to in TCP/IP?
> The Internet layer, which handles logical addressing and routing of packets between networks.

---
[[cn-008-how-data-travels-up-the-osi-model|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-010-osi-vs-tcp-ip|Next →]]
