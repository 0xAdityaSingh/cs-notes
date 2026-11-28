---
course: Computer Networks
module: 4
module_name: "Network Topologies and VLANs"
order: 27
title: "Physical Topologies"
difficulty: Basic
tags: [cn, cn-module-4]
status: todo
---
# Physical Topologies

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 4: Network Topologies and VLANs</span>

> [!abstract] Concept
> **Physical topologies** describe how devices are cabled together. The classic ones are **bus**, **star**, **ring**, **mesh** and **tree**. Each trades off cabling cost, fault tolerance and performance.

## Key Points

- **Bus:** all devices on one shared cable. Cheap, but one cable break takes down the segment; collisions grow with devices.
- **Star:** every device connects to a central switch/hub. Easy to add devices and isolate faults; the central device is a single point of failure.
- **Ring:** each device connects to two neighbours, data goes around. Predictable, but one break can stop the ring (dual rings fix this).
- **Mesh:** devices interconnect directly. **Full mesh** needs n(n−1)/2 links: very reliable, very expensive. **Partial mesh** is a compromise (WAN cores).
- **Tree:** hierarchy of stars (core → distribution → access switches).
- Most LANs today are physical **star / extended star**.

## Example

```mermaid
flowchart TB
    subgraph Star
        S((Switch)) --- A1[PC]
        S --- A2[PC]
        S --- A3[PC]
        S --- A4[PC]
    end
    subgraph Ring
        R1[PC] --- R2[PC] --- R3[PC] --- R4[PC] --- R1
    end
    subgraph Mesh["Full mesh (4 nodes = 6 links)"]
        M1[A] --- M2[B]
        M1 --- M3[C]
        M1 --- M4[D]
        M2 --- M3
        M2 --- M4
        M3 --- M4
    end
```

| Topology | Cost | Fault tolerance | Typical use |
|---|---|---|---|
| Bus | Low | Poor (cable break) | Legacy coax Ethernet |
| Star | Medium | Good (except centre) | Office LANs |
| Ring | Medium | Poor unless dual ring | Legacy Token Ring, FDDI, SONET |
| Mesh | High | Excellent | WAN / data-centre cores |
| Tree | Medium | Depends on upper levels | Campus networks |

## Interview Questions

> [!question]- How many links does a full mesh of n devices need?
> n(n−1)/2 links. For 10 devices that's 45 links, and each device needs n−1 = 9 ports.

> [!question]- What is the single point of failure in a star topology?
> The central switch or hub: if it fails, every device connected to it loses connectivity.

> [!question]- Why did star replace bus for Ethernet?
> A break in a bus cable takes down the whole segment and faults are hard to locate; in a star, one cable failure affects only one device, and switches also eliminate collisions.

---
[[cn-026-network-topologies-and-vlans-introduction|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-028-hybrid-topology|Next →]]
