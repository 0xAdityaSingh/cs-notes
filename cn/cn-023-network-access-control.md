---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 23
title: "Network Access Control"
difficulty: Core
tags: [cn, cn-module-3]
status: todo
---
# Network Access Control

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> **Network Access Control (NAC)** decides **which devices and users may connect** to a network, and **what they can reach** once connected. Instead of trusting anything plugged into a port, NAC **authenticates** the device or user, can check its **security posture** (patched, antivirus on), and then places it in the right VLAN or blocks it.

## Key Points

- **IEEE 802.1X:** port-based access control. Roles: **supplicant** (client), **authenticator** (switch / AP), **authentication server** (usually RADIUS).
- **EAP** carries the credentials (EAP-TLS with certificates, PEAP with passwords).
- Until authenticated, the port only passes EAP traffic.
- **MAB (MAC Authentication Bypass):** fallback for printers and IoT that can't do 802.1X (weak: MACs can be spoofed).
- Results: allow, deny, quarantine / remediation VLAN, guest VLAN, dynamic ACLs.
- Products: Cisco ISE, Aruba ClearPass, FortiNAC; WPA2/WPA3-Enterprise Wi-Fi uses 802.1X too.

## Example

```mermaid
sequenceDiagram
    participant S as Supplicant (laptop)
    participant A as Authenticator (switch)
    participant R as RADIUS server
    S->>A: EAPOL-Start
    A->>S: EAP identity request
    S->>A: identity + credentials (EAP)
    A->>R: RADIUS Access-Request (EAP inside)
    R-->>A: Access-Accept + VLAN 20
    A-->>S: EAP-Success, port opened in VLAN 20
```

## Interview Questions

> [!question]- What is network access control?
> A set of mechanisms that authenticate devices and users before they get network access, check their compliance, and enforce what parts of the network they can reach.

> [!question]- What are the three roles in 802.1X?
> Supplicant (the client device), authenticator (the switch or access point controlling the port) and authentication server (typically RADIUS).

> [!question]- What is MAC Authentication Bypass and why is it weak?
> Authorising devices that can't run 802.1X based on their MAC address. It's weak because MAC addresses are easy to spoof.

---
[[cn-022-address-resolution-protocol|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-024-why-do-we-need-stp|Next →]]
