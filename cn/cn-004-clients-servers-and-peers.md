---
course: Computer Networks
module: 1
module_name: "CN Foundations"
order: 4
title: "Clients, Servers and Peers"
difficulty: Basic
tags: [cn, cn-module-1]
status: todo
---
# Clients, Servers and Peers

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 1: CN Foundations</span>

> [!abstract] Concept
> Network applications follow one of two architectures. In **client-server**, a always-on **server** provides a service and **clients** send it requests (web, email, banking). In **peer-to-peer (P2P)**, every node (**peer**) is both client and server, sharing directly with other peers (BitTorrent, some video-call systems).

## Key Points

- **Server:** always on, known address (IP/hostname), often in a data centre; scales by adding servers.
- **Client:** initiates communication, may be intermittently connected, may change IP.
- Client-server is simple to manage and secure, but the server can be a **bottleneck** and **single point of failure**.
- **P2P:** self-scaling (each new peer adds capacity), no central server needed, but harder to secure, manage and keep reliable.
- **Hybrid:** a central server for discovery or login, then direct peer traffic (e.g. early Skype, WebRTC with a signalling server).

## Example

```mermaid
flowchart LR
    subgraph CS[Client-server]
        C1[Client] --> SV[(Server)]
        C2[Client] --> SV
        C3[Client] --> SV
    end
    subgraph P2P[Peer-to-peer]
        A[Peer] <--> B[Peer]
        B <--> C[Peer]
        C <--> A
    end
```

## Interview Questions

> [!question]- Client-server vs peer-to-peer?
> In client-server, dedicated servers provide services and clients request them; it's centralised and easier to manage but the server can bottleneck. In P2P, every peer both requests and provides resources; it scales naturally and has no single point of failure but is harder to secure and manage.

> [!question]- Give examples of P2P applications.
> BitTorrent file sharing, some blockchain networks, and WebRTC media streams between call participants.

> [!question]- Why is P2P called self-scalable?
> Each new peer adds demand but also adds upload capacity, so total capacity grows with the number of participants.

---
[[cn-003-internet-and-backbone-networks|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-005-how-data-moves-in-packets|Next →]]
