---
course: Computer Networks
module: 4
module_name: "Network Topologies and VLANs"
order: 28
title: "Hybrid Topology"
difficulty: Basic
tags: [cn, cn-module-4]
status: todo
---
# Hybrid Topology

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 4: Network Topologies and VLANs</span>

> [!abstract] Concept
> A **hybrid topology** combines two or more basic topologies. Real networks are almost always hybrid: for example, star-wired access switches connected in a tree, with a partial mesh between core routers for redundancy.

## Key Points

- Common forms: **star-bus**, **star-ring**, **tree (hierarchical star)**, **star + partial mesh core**.
- Lets each part of the network use the topology that suits it.
- Scales well: add a new star at the edge without redesigning the core.
- More complex to design, document and troubleshoot.
- Redundant links in a hybrid switched network need **STP** to avoid loops.

## Example

```mermaid
flowchart TB
    C1[Core router A] --- C2[Core router B]
    C1 --- D1[Distribution switch 1]
    C2 --- D1
    C1 --- D2[Distribution switch 2]
    C2 --- D2
    D1 --- A1[Access switch]
    D1 --- A2[Access switch]
    D2 --- A3[Access switch]
    A1 --- P1[PCs]
    A2 --- P2[PCs]
    A3 --- P3[PCs]
```
Star at the edge, tree in the middle, partial mesh at the core.

## Interview Questions

> [!question]- What is a hybrid topology?
> A network built by combining two or more basic topologies, such as stars connected through a bus or a tree with a meshed core.

> [!question]- Advantages of hybrid topologies?
> Flexibility to use the best topology per area, scalability, and redundancy where it matters (e.g. a meshed core) without the cost of meshing everything.

> [!question]- Disadvantages of hybrid topologies?
> Higher design complexity and cost, and harder troubleshooting and documentation.

---
[[cn-027-physical-topologies|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-029-logical-topologies|Next →]]
