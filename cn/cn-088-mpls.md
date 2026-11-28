---
course: Computer Networks
module: 10
module_name: "Switching Techniques"
order: 88
title: "MPLS"
difficulty: Pro
tags: [cn, cn-module-10]
status: todo
---
# MPLS

<span class="badge pro">Pro</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 10: Switching Techniques</span>

> [!abstract] Concept
> **MPLS (Multiprotocol Label Switching)** forwards packets using short, fixed-length **labels** instead of long IP lookups. At the edge of an MPLS network, the **ingress router** assigns a label based on the packet's **Forwarding Equivalence Class (FEC)**; core routers **swap labels** along a pre-established **Label Switched Path (LSP)**; the **egress router** removes the label. It brings virtual-circuit ideas to IP networks.

## Key Points

- Label sits between the layer-2 and layer-3 headers (a "layer 2.5" shim): 20-bit label, 3-bit traffic class, bottom-of-stack bit, TTL.
- **LER** (Label Edge Router) pushes/pops labels; **LSR** (Label Switching Router) swaps them.
- Labels are distributed by **LDP** or **RSVP-TE**.
- Uses: **traffic engineering** (steer flows onto chosen paths), **VPNs** (MPLS L3VPN), **QoS**, fast reroute.
- Label stacking allows nested tunnels (e.g. VPN label inside a transport label).
- Widely used inside ISP and enterprise WAN cores, increasingly replaced by SD-WAN and Segment Routing.

## Example

```mermaid
flowchart LR
    A[IP packet] --> I["Ingress LER: push label 17"]
    I --> C1["Core LSR: swap 17 → 42"]
    C1 --> C2["Core LSR: swap 42 → 9"]
    C2 --> E["Egress LER: pop label"]
    E --> B[Plain IP packet delivered]
```

## Interview Questions

> [!question]- What is MPLS?
> A forwarding technique where routers switch packets based on short labels assigned at the network edge, following pre-established Label Switched Paths instead of doing a full IP lookup at every hop.

> [!question]- What are push, swap and pop in MPLS?
> The ingress router pushes a label onto the packet, core routers swap the incoming label for an outgoing one, and the egress (or penultimate) router pops the label off.

> [!question]- Why do ISPs use MPLS?
> Traffic engineering (choosing paths independently of shortest-path routing), MPLS VPNs for customers, QoS classes and fast reroute around failures.

---
[[cn-087-virtual-circuit-packet-switching|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-089-circuit-switching-vs-virtual-packet-switching|Next →]]
