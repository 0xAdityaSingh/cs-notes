---
course: Computer Networks
module: 2
module_name: "Network Models"
order: 7
title: "OSI Model"
difficulty: Basic
tags: [cn, cn-module-2]
status: todo
---
# OSI Model

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 2: Network Models</span>

> [!abstract] Concept
> The **OSI (Open Systems Interconnection) model** is a 7-layer reference model from ISO that describes how data moves between two systems. From bottom to top: **Physical, Data Link, Network, Transport, Session, Presentation, Application**. It's mostly used as a **teaching and troubleshooting** vocabulary ("that's a Layer 2 problem"); the Internet actually runs on TCP/IP.

## Key Points

- **L7 Application:** network services for apps: HTTP, DNS, SMTP, FTP.
- **L6 Presentation:** data format, encryption, compression: TLS (often placed here), JPEG, ASCII/UTF-8.
- **L5 Session:** establishing, managing and ending sessions; checkpoints.
- **L4 Transport:** end-to-end delivery between processes, ports, reliability, flow control: TCP, UDP. Unit: **segment** / datagram.
- **L3 Network:** logical addressing and routing between networks: IP, ICMP. Unit: **packet**. Device: router.
- **L2 Data Link:** framing, MAC addressing, error detection on one link: Ethernet, Wi-Fi. Unit: **frame**. Device: switch.
- **L1 Physical:** bits as signals on a medium: cables, voltages, radio. Unit: **bit**. Devices: hub, repeater.

## Example

Mnemonic (top → bottom): **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing.

![[layers-54b42145.svg]]

## Interview Questions

> [!question]- Name the seven OSI layers in order.
> Physical, Data Link, Network, Transport, Session, Presentation, Application (bottom to top).

> [!question]- At which layers do a hub, a switch and a router operate?
> Hub: Layer 1 (Physical). Switch: Layer 2 (Data Link). Router: Layer 3 (Network).

> [!question]- What are the data units at each layer?
> Bits at Physical, frames at Data Link, packets at Network, segments (TCP) or datagrams (UDP) at Transport, and data/messages at the upper layers.

---
[[cn-006-why-do-we-need-layered-architecture|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-008-how-data-travels-up-the-osi-model|Next →]]
