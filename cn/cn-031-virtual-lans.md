---
course: Computer Networks
module: 4
module_name: "Network Topologies and VLANs"
order: 31
title: "Virtual LANs"
difficulty: Core
tags: [cn, cn-module-4]
status: todo
---
# Virtual LANs

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 4: Network Topologies and VLANs</span>

> [!abstract] Concept
> A **Virtual LAN (VLAN)** splits one physical switched network into multiple **separate broadcast domains**. Devices in different VLANs can't talk directly at Layer 2, even on the same switch; traffic between VLANs must go through a **router or Layer 3 switch** (inter-VLAN routing).

## Key Points

- Each VLAN has an ID (1–4094); VLAN 1 is the default.
- **Access port:** belongs to one VLAN; carries untagged frames to end devices.
- **Trunk port:** carries many VLANs between switches; frames get an **802.1Q tag** (4 bytes, includes the 12-bit VLAN ID).
- **Native VLAN:** frames on a trunk that are sent untagged.
- Benefits: smaller broadcast domains, **security** isolation, grouping by function rather than location, easier changes.
- Inter-VLAN routing: **router-on-a-stick** (one trunk to a router with sub-interfaces) or an **SVI** on a Layer 3 switch.

## Example

```mermaid
flowchart LR
    subgraph SW1[Switch 1]
        A1["PC (VLAN 10: Sales)"]
        B1["PC (VLAN 20: HR)"]
    end
    subgraph SW2[Switch 2]
        A2["PC (VLAN 10: Sales)"]
        B2["PC (VLAN 20: HR)"]
    end
    SW1 <-->|"802.1Q trunk (VLAN 10, 20)"| SW2
    SW2 <-->|trunk| R["Router / L3 switch: inter-VLAN routing"]
```
Sales PCs on both switches share one broadcast domain; HR PCs share another; Sales ↔ HR traffic goes through the router.

## Interview Questions

> [!question]- What is a VLAN and why use one?
> A logical Layer 2 network created on switches that separates broadcast domains independent of physical location. It improves security, reduces broadcast traffic and simplifies management.

> [!question]- Access port vs trunk port?
> An access port carries traffic for one VLAN, untagged, to an end device. A trunk port carries multiple VLANs between network devices, marking frames with 802.1Q tags.

> [!question]- How do devices in different VLANs communicate?
> Through Layer 3: a router (router-on-a-stick with sub-interfaces) or a Layer 3 switch with switched virtual interfaces routes between the VLAN subnets.

---
[[cn-030-ethernet-switching|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-032-switching-vs-routing|Next →]]
