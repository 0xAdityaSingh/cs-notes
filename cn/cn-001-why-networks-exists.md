---
course: Computer Networks
module: 1
module_name: "CN Foundations"
order: 1
title: "Why Networks exists"
difficulty: Basic
tags: [cn, cn-module-1]
status: todo
---
# Why Networks exists

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 1: CN Foundations</span>

> [!abstract] Concept
> A **computer network** is a set of devices connected so they can **share data and resources**. Before networks, data moved between computers on tapes and disks carried by hand. Networks let people share files, printers and databases, talk instantly, and use services running on machines anywhere in the world.

## Key Points

- **Resource sharing:** printers, storage, compute and internet connections used by many machines.
- **Communication:** email, chat, video calls, collaboration.
- **Information access:** the web, cloud apps, remote databases.
- **Reliability:** data and services can be replicated across machines, so one failure doesn't stop everything.
- **Scalability and cost:** many cheap machines working together instead of one huge one.
- A network needs **nodes** (hosts, routers, switches), **links** (cables, radio) and **protocols** (agreed rules for talking).

## Example

```mermaid
flowchart LR
    L[Laptop] --- S[Switch]
    P[Phone] -. Wi-Fi .- AP[Access point]
    AP --- S
    S --- PR[Printer]
    S --- R[Router]
    R --- I((Internet))
```

## Interview Questions

> [!question]- What is a computer network?
> A collection of interconnected devices (nodes) that exchange data over links using agreed protocols, so they can share resources and communicate.

> [!question]- Why do we need computer networks?
> To share resources (files, printers, internet access), communicate, access remote information and services, improve reliability through replication, and scale by combining many machines.

> [!question]- What are the basic components of a network?
> Nodes (end hosts and intermediate devices like switches and routers), links (wired or wireless media connecting them), and protocols that define how data is formatted and exchanged.

---
[[00-cn-index|Computer Networks]] · [[cn-002-network-types|Next →]]
