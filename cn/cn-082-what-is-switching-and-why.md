---
course: Computer Networks
module: 10
module_name: "Switching Techniques"
order: 82
title: "What is Switching and Why?"
difficulty: Basic
tags: [cn, cn-module-10]
status: todo
---
# What is Switching and Why?

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 10: Switching Techniques</span>

> [!abstract] Concept
> **Switching** is how a network forwards data from a sender to a receiver across **intermediate nodes** (switches and routers) instead of wiring every pair of devices directly. A full mesh of n hosts needs n(n − 1)/2 links, which is impossible at any real scale, so links and devices are **shared**, and switches decide where each piece of traffic goes next.

## Key Points

- Without switching: a direct link per pair → n(n − 1)/2 links; 1,000 hosts would need 499,500 cables.
- A **switched network** connects hosts to switching nodes that share links between many conversations.
- The switching technique decides **when resources are reserved** and **how data is divided** (whole message, packets, or a dedicated path).
- Three fundamental techniques: **circuit**, **message** and **packet** switching.
- Trade-offs: guaranteed bandwidth and fixed delay vs efficient sharing and flexibility.
- The telephone network grew up on circuit switching; the Internet is built on packet switching.

## Example

```mermaid
flowchart LR
    A[Host A] --- S1((Switch 1))
    B[Host B] --- S1
    S1 --- S2((Switch 2))
    S2 --- C[Host C]
    S2 --- D[Host D]
```
Four hosts share one link between the switches instead of needing six direct cables.

## Interview Questions

> [!question]- Why do networks need switching?
> Connecting every pair of hosts directly needs n(n − 1)/2 links, which doesn't scale. Switching lets many hosts share links through intermediate nodes that forward data toward its destination.

> [!question]- What are the three basic switching techniques?
> Circuit switching (dedicated path set up first), message switching (whole message stored and forwarded hop by hop) and packet switching (data split into packets forwarded independently or along a virtual circuit).

> [!question]- How many links does a full mesh of 10 hosts need?
> 10 × 9 / 2 = 45 links.

---
[[cn-081-dynamic-host-configuration-protocol-dhcp|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-083-fundamental-switching-techniques|Next →]]
