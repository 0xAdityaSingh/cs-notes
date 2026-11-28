---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 24
title: "Why do we need STP?"
difficulty: 
tags: [cn, cn-module-3]
status: todo
---
# Why do we need STP?

<span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> Networks add **redundant links** between switches so one failed cable doesn't cut people off. But Ethernet frames have **no TTL**, so a loop at Layer 2 lets broadcasts circulate forever. That causes **broadcast storms**, **duplicate frames** and **MAC table instability**, and can bring the whole LAN down in seconds. **STP** keeps the redundancy while breaking the loops.

## Key Points

- **Broadcast storm:** each switch floods a broadcast out every port, including back into the loop; traffic multiplies until links saturate.
- **MAC flapping:** the same source MAC arrives on different ports, so the switch keeps rewriting its MAC table.
- **Duplicate frames:** hosts receive multiple copies of the same unicast frame.
- No Layer 2 field (like IP's TTL) ever kills a looping frame.
- Goal: one loop-free active path (a **tree**), with backup links **blocked** but ready to take over.

## Example

```mermaid
flowchart TD
    S1[Switch 1] <--> S2[Switch 2]
    S2 <--> S3[Switch 3]
    S3 <--> S1
    H[Host sends a broadcast] --> S1
```
Without STP, a single broadcast entering Switch 1 is flooded to Switches 2 and 3, which flood it to each other and back to Switch 1, forever.

## Interview Questions

> [!question]- Why do Layer 2 loops cause broadcast storms?
> Switches flood broadcasts out of all ports except the incoming one, so in a loop the frame keeps circulating and multiplying. Ethernet frames have no TTL, so nothing removes them.

> [!question]- Why not just avoid redundant links?
> Redundancy is needed for availability: if the single link fails, part of the network is cut off. STP lets you keep redundant links by blocking them until they're needed.

> [!question]- Besides broadcast storms, what problems do Layer 2 loops cause?
> MAC address table instability (flapping) and delivery of duplicate unicast frames to hosts.

---
[[cn-023-network-access-control|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-025-spanning-tree-protocol-stp|Next →]]
