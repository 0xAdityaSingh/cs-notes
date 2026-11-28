---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 16
title: "Coaxial Cable"
difficulty: Basic
tags: [cn, cn-module-3]
status: todo
---
# Coaxial Cable

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> A **coaxial cable** has a central copper **conductor**, an insulating layer, a metallic **shield** (braid or foil), and an outer jacket, all sharing one axis. The shield keeps interference out and the signal in, so coax carries **high-frequency** signals well. It's used for cable TV, cable internet (DOCSIS) and older Ethernet.

## Key Points

- Layers: inner conductor → dielectric insulator → shield → jacket.
- Better noise immunity and bandwidth than UTP; less than fibre.
- Common types: **RG-6** (cable TV, internet), **RG-59** (CCTV), RG-58 (old 10BASE2 Ethernet).
- Old Ethernet: **10BASE5** (thicknet, 500 m) and **10BASE2** (thinnet, 185 m), both bus topologies.
- Connectors: F-type (TV), BNC.
- Today largely replaced by twisted pair in LANs and fibre in backbones, but still the last mile for cable ISPs.

## Example

![[layers-d010066d.svg]]

## Interview Questions

> [!question]- What is the structure of a coaxial cable?
> A central copper conductor surrounded by a dielectric insulator, then a metallic shield, then an outer jacket, all concentric.

> [!question]- Where is coaxial cable used today?
> Cable TV and cable broadband (DOCSIS), CCTV, and connecting antennas and RF equipment.

> [!question]- Why does coax handle interference better than unshielded twisted pair?
> Its metallic shield surrounds the conductor and is grounded, blocking external electromagnetic fields and preventing the signal from radiating out.

---
[[cn-015-fiber-optic-cable|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-017-full-duplex-vs-half-duplex|Next →]]
