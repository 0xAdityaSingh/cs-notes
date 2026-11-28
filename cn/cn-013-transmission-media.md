---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 13
title: "Transmission Media"
difficulty: Basic
tags: [cn, cn-module-3]
status: todo
---
# Transmission Media

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> **Transmission media** are the paths that carry signals between devices. **Guided (wired)** media keep signals inside a physical conductor: twisted pair, coaxial cable, optical fibre. **Unguided (wireless)** media send signals through the air: radio, microwave, infrared.

## Key Points

- **Twisted pair:** cheap, flexible; Ethernet up to 10 Gbps over 100 m (Cat6a).
- **Coaxial:** better shielding; cable TV and cable internet.
- **Optical fibre:** light pulses; huge bandwidth, long distance, immune to electromagnetic interference.
- **Radio waves:** omnidirectional, pass through walls: Wi-Fi, cellular, Bluetooth.
- **Microwave:** line-of-sight, directional: point-to-point links, satellites.
- **Infrared:** short range, line-of-sight, blocked by walls: TV remotes.
- Choice depends on bandwidth, distance, cost, interference and mobility.

## Example

```mermaid
flowchart TD
    M[Transmission media] --> G[Guided: wired]
    M --> U[Unguided: wireless]
    G --> TP[Twisted pair]
    G --> CO[Coaxial]
    G --> FO[Optical fibre]
    U --> RW[Radio waves]
    U --> MW[Microwaves]
    U --> IR[Infrared]
```

## Interview Questions

> [!question]- Guided vs unguided media?
> Guided media carry signals through a physical path (copper or fibre), giving more security and less interference. Unguided media broadcast through the air (radio, microwave, infrared), allowing mobility but suffering more interference.

> [!question]- Which medium offers the highest bandwidth over the longest distance?
> Optical fibre: very high bandwidth, low attenuation and immunity to electromagnetic interference.

> [!question]- Why is infrared used only over short distances?
> It needs line of sight, can't pass through walls, and is easily disrupted by other light sources.

---
[[cn-012-physical-layer|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-014-twisted-pair-cable|Next →]]
