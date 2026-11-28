---
course: Computer Networks
module: 4
module_name: "Network Topologies and VLANs"
order: 29
title: "Logical Topologies"
difficulty: Basic
tags: [cn, cn-module-4]
status: todo
---
# Logical Topologies

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 4: Network Topologies and VLANs</span>

> [!abstract] Concept
> The **logical topology** describes how data **actually flows** between devices, regardless of the cabling. The two classic logical topologies are **logical bus** (every frame reaches everyone, as with a hub) and **logical ring** (a token is passed around, and only the holder transmits). Modern switched Ethernet behaves as **point-to-point** forwarding.

## Key Points

- **Logical bus:** shared medium; every node sees every frame; needs collision handling (CSMA/CD). Hub-based Ethernet is a physical star but a logical bus.
- **Logical ring:** token passing; no collisions; deterministic access (Token Ring, FDDI).
- **Switched (point-to-point):** a switch forwards each frame only to the destination port.
- Logical topology is set by the **MAC protocol** and devices (hub vs switch), not the cable layout.
- VLANs and overlays (VXLAN) create logical topologies on top of shared physical ones.

## Example

| Physical | Device | Logical topology |
|---|---|---|
| Star | Hub | Bus (every port gets every frame) |
| Star | Switch | Point-to-point switched |
| Star | Token Ring MAU | Ring (token passes port to port) |
| Ring | Fibre ring (FDDI) | Ring |

## Interview Questions

> [!question]- Can a network be physically a star but logically a bus?
> Yes: a hub-based Ethernet. Devices are cabled in a star, but the hub repeats every frame to all ports, so it behaves like a shared bus.

> [!question]- How does a logical ring avoid collisions?
> Only the station holding the token may transmit; the token is passed around the ring, so two stations never transmit at once.

> [!question]- What logical topology does a switched Ethernet LAN have?
> Point-to-point forwarding: the switch learns MAC addresses and sends each frame only out of the port where the destination lives (except broadcasts and unknown destinations).

---
[[cn-028-hybrid-topology|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-030-ethernet-switching|Next →]]
