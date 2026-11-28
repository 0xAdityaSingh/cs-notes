---
course: Computer Networks
module: 2
module_name: "Network Models"
order: 6
title: "Why do we need layered Architecture"
difficulty: Basic
tags: [cn, cn-module-2]
status: todo
---
# Why do we need layered Architecture

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 2: Network Models</span>

> [!abstract] Concept
> Networking involves a huge number of jobs: encoding bits as signals, finding paths, recovering lost data, formatting web pages. **Layered architecture** splits these jobs into **layers**, each providing a service to the layer above using the layer below, and each talking to its **peer layer** on the other machine through a **protocol**.

## Key Points

- **Modularity:** each layer can be designed, built and debugged separately.
- **Abstraction:** a layer only needs the interface of the layer below, not how it works.
- **Interoperability:** vendors build to standard layer protocols, so their products work together.
- **Replaceability:** swap Wi-Fi for Ethernet without changing TCP or HTTP.
- Downsides: some duplicated functionality (e.g. error checks at several layers) and header overhead.
- Each layer adds its own **header** (encapsulation) on the way down and removes it on the way up.

## Example

```mermaid
flowchart TB
    subgraph A[Host A]
        A7[Application] --> A4[Transport] --> A3[Network] --> A2[Link] --> A1[Physical]
    end
    subgraph B[Host B]
        B1[Physical] --> B2[Link] --> B3[Network] --> B4[Transport] --> B7[Application]
    end
    A1 -->|bits on the wire| B1
    A7 -.->|HTTP: peer protocol| B7
    A4 -.->|TCP| B4
```

## Interview Questions

> [!question]- Why are network protocols layered?
> To manage complexity: each layer handles a well-defined set of functions behind a clear interface, which allows independent development, standardisation, interoperability and replacing one layer's technology without affecting others.

> [!question]- What is a peer-to-peer protocol between layers?
> Each layer logically communicates with the same layer on the remote machine using that layer's protocol (e.g. TCP with TCP), even though data physically passes down and up the stack.

> [!question]- What are disadvantages of layering?
> Extra header overhead, some duplicated functions across layers, and occasional performance loss because layers can't easily share information (leading to cross-layer optimisations).

---
[[cn-005-how-data-moves-in-packets|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-007-osi-model|Next →]]
