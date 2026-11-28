---
course: Computer Networks
module: 13
module_name: "Wireless Networking"
order: 120
title: "Wi-Fi Joining Flow"
difficulty: Core
tags: [cn, cn-module-13]
status: todo
---
# Wi-Fi Joining Flow

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 13: Wireless Networking</span>

> [!abstract] Concept
> Before a device can send data over Wi-Fi it goes through a fixed sequence: **discover** the network (beacons or probes), **authenticate** (a legacy 802.11 step, now just open), **associate** with the AP, prove it knows the key and derive session keys in the **4-way handshake**, and finally get an IP address with **DHCP**. Only then can normal traffic flow.

## Key Points

- **Scanning:** passive (listen for **beacons**, ~every 102 ms) or active (send **probe requests**, get **probe responses**).
- **802.11 authentication:** open system (a formality); real authentication happens later. WPA3-Personal replaces this step with **SAE**.
- **Association:** the station requests to join; the AP replies with an **association ID** and agreed capabilities (rates, channel width, security).
- **Enterprise networks:** **802.1X / EAP** with a RADIUS server authenticates the user or device and produces the PMK.
- **4-way handshake:** derives the per-session keys (PTK, GTK) from the PMK. See [[cn-121-wpa-and-wpa-wpa-2-wpa-3-security-handshake|WPA handshake]].
- Then **DHCP** gives the IP address, gateway and DNS ([[cn-081-dynamic-host-configuration-protocol-dhcp|DHCP]]), and ARP finds the gateway's MAC.
- **Roaming:** moving to another AP in the same ESS repeats association; 802.11r (fast BSS transition) shortens it.

## Example

```mermaid
sequenceDiagram
    participant S as Station (phone)
    participant AP as Access point
    participant D as DHCP server
    AP-->>S: Beacon (SSID, capabilities)
    S->>AP: Probe request
    AP->>S: Probe response
    S->>AP: Authentication request (open / SAE)
    AP->>S: Authentication response
    S->>AP: Association request
    AP->>S: Association response (AID)
    Note over S,AP: 4-way handshake derives PTK and GTK
    S->>D: DHCP Discover
    D->>S: DHCP Offer
    S->>D: DHCP Request
    D->>S: DHCP Ack (IP, gateway, DNS)
    Note over S: Connected, ready to send traffic
```

## Interview Questions

> [!question]- List the steps a device goes through to join a Wi-Fi network.
> Scan (beacons or probe requests/responses), 802.11 authentication (open or SAE), association, 802.1X/EAP if enterprise, the 4-way handshake to derive encryption keys, then DHCP for an IP address.

> [!question]- Passive vs active scanning?
> Passive scanning listens on each channel for beacons broadcast by APs. Active scanning sends probe requests and waits for probe responses, which is faster but reveals the client's presence.

> [!question]- Why is the 802.11 'open system authentication' step not real security?
> It accepts any station without checking credentials. Actual authentication and key agreement happen in SAE (WPA3), 802.1X/EAP, or the 4-way handshake that proves knowledge of the PSK.

---
[[cn-119-basics-of-wireless-networking|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-121-wpa-and-wpa-wpa-2-wpa-3-security-handshake|Next →]]
