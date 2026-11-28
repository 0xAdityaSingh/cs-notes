---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 14
title: "Twisted Pair Cable"
difficulty: Basic
tags: [cn, cn-module-3]
status: todo
---
# Twisted Pair Cable

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> A **twisted pair cable** has pairs of insulated copper wires **twisted around each other**. Twisting makes noise affect both wires of a pair almost equally, so it cancels out at the receiver (**common-mode rejection**) and reduces **crosstalk** between pairs. It's the standard cable for Ethernet LANs.

## Key Points

- **UTP (unshielded):** cheap, flexible, most common.
- **STP / FTP (shielded / foil):** extra shielding for noisy environments; costlier, stiffer.
- Categories: **Cat5e** (1 Gbps), **Cat6** (1 Gbps, 10 Gbps up to ~55 m), **Cat6a** (10 Gbps at 100 m), **Cat8** (25–40 Gbps up to 30 m).
- Typical max Ethernet segment length: **100 m**.
- Connector: **RJ-45**; wiring standards T568A / T568B.
- Straight-through cables (PC ↔ switch) vs crossover (like ↔ like); modern ports auto-detect (Auto-MDIX).

## Example

| Category | Max speed | Max length at that speed |
|---|---|---|
| Cat5e | 1 Gbps | 100 m |
| Cat6 | 10 Gbps | ~55 m |
| Cat6a | 10 Gbps | 100 m |
| Cat8 | 40 Gbps | 30 m |

## Interview Questions

> [!question]- Why are the wires twisted?
> Twisting makes external interference induce nearly equal noise in both wires, which cancels when the receiver takes the difference, and it reduces crosstalk between adjacent pairs.

> [!question]- UTP vs STP?
> UTP has no shielding and is cheaper and more flexible; STP has a metallic shield around pairs or the whole cable for better noise immunity, at higher cost.

> [!question]- What is the maximum length of an Ethernet twisted-pair segment?
> 100 metres for standard Ethernet over twisted pair.

---
[[cn-013-transmission-media|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-015-fiber-optic-cable|Next →]]
