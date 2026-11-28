---
course: Computer Networks
module: 13
module_name: "Wireless Networking"
order: 126
title: "Wi-Fi Security"
difficulty: Core
tags: [cn, cn-module-13]
status: todo
---
# Wi-Fi Security

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 13: Wireless Networking</span>

> [!abstract] Concept
> Because radio signals leave the building, Wi-Fi is exposed to **eavesdropping**, **fake access points** and **denial-of-service**. Good Wi-Fi security combines strong **encryption and authentication** (WPA3 or WPA2-AES, 802.1X in enterprises) with sensible configuration: no WPS, segmented guest networks, updated firmware, and a VPN when you're on networks you don't control.

## Key Points

- **Weak passphrase:** a captured WPA2 handshake can be cracked offline. Use WPA3 (SAE) or a long random passphrase.
- **Evil twin / rogue AP:** an attacker broadcasts the same SSID to intercept traffic. Defend with 802.1X + server certificate validation, wireless intrusion detection, and HTTPS/VPN.
- **Deauth / disassociation floods:** kick users off. Defend with Protected Management Frames (802.11w).
- **WPS PIN:** brute-forceable in hours; **disable WPS**.
- **Hidden SSIDs and MAC filtering are not security:** SSIDs leak in probes, and MAC addresses are trivially spoofed.
- **Enterprise:** WPA2/WPA3-Enterprise with 802.1X and EAP-TLS (certificates) gives per-user keys and revocation.
- **Public Wi-Fi:** use a VPN or HTTPS everywhere; **WPA3 Enhanced Open (OWE)** encrypts open networks. See [[cn-101-vpns|VPNs]].

## Example

```mermaid
flowchart LR
    U[User laptop] -.->|"connects to 'CoffeeShop' (strongest signal)"| E["Evil twin AP"]
    E -->|forwards traffic, reads or alters it| R[Real router]
    R --> I((Internet))
    U -.->|intended| G["Real 'CoffeeShop' AP"]
```
Defences: validate the AP or server certificate (802.1X), and protect traffic end to end with HTTPS or a VPN.

## Interview Questions

> [!question]- Why are hidden SSIDs and MAC filtering considered weak security?
> Hidden SSIDs still appear in probe requests and responses, and MAC addresses are sent in clear text and can be spoofed easily. Neither replaces encryption and authentication.

> [!question]- What is an evil twin attack?
> An attacker sets up a rogue access point with the same SSID as a legitimate one so that clients connect to it, letting the attacker intercept or manipulate their traffic.

> [!question]- How would you secure a corporate Wi-Fi network?
> Use WPA3- or WPA2-Enterprise with 802.1X and EAP-TLS, enable PMF, put guests and IoT on separate VLANs, disable WPS, run wireless intrusion detection for rogue APs, and keep AP firmware updated.

---
[[cn-125-wi-fi-frame-types|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-127-packet-flow-opening-a-website-over-wi-fi|Next →]]
