---
course: Computer Networks
module: 13
module_name: "Wireless Networking"
order: 118
title: "Wireless Networking Introduction"
difficulty: Basic
tags: [cn, cn-module-13]
status: todo
---
# Wireless Networking Introduction

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 13: Wireless Networking</span>

> [!abstract] Concept
> **Wireless networking** connects devices using **radio waves** instead of cables. It gives mobility and cheap deployment (no wiring), but the medium is **shared, half-duplex, noisy and open to anyone in range**, so wireless protocols must handle collisions, interference, roaming and security differently from wired Ethernet.

## Key Points

- **WPAN:** a few metres around a person: Bluetooth, Zigbee, NFC.
- **WLAN:** a building or campus: Wi-Fi (IEEE 802.11).
- **WMAN / WWAN:** a city or country: cellular 4G LTE and 5G, older WiMAX; plus satellite (e.g. LEO constellations).
- Shared medium: only one transmitter per channel at a time, so Wi-Fi uses **CSMA/CA** instead of Ethernet's collision detection.
- Signals weaken with distance and walls, and suffer **interference** and **multipath** fading, so link rates adapt constantly.
- Anyone in range can capture frames, so **encryption (WPA2/WPA3)** is essential, not optional.
- Problems with no wired equivalent: **hidden nodes**, mobility and **roaming** between access points.

## Example

| Type | Range | Example technologies |
|---|---|---|
| WPAN | ~10 m | Bluetooth, Zigbee, NFC |
| WLAN | ~50 m indoors | Wi-Fi (802.11) |
| WMAN | A city | WiMAX, fixed wireless access |
| WWAN | Country / global | 4G LTE, 5G, satellite |

## Interview Questions

> [!question]- What are the main challenges of wireless networks compared with wired ones?
> A shared half-duplex medium, interference and signal attenuation, the hidden-node problem, mobility and roaming, lower and variable throughput, and easier eavesdropping, which makes strong encryption mandatory.

> [!question]- Name the categories of wireless networks by range.
> WPAN (personal, e.g. Bluetooth), WLAN (local, Wi-Fi), WMAN (metropolitan, e.g. WiMAX) and WWAN (wide area, cellular and satellite).

> [!question]- Why can't Wi-Fi use CSMA/CD like classic Ethernet?
> A radio can't reliably listen while transmitting (its own signal drowns out others), and hidden nodes can't hear each other, so collisions can't be detected. Wi-Fi avoids them instead with CSMA/CA and ACKs.

---
[[cn-117-tls-handshake-and-forward-secrecy|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-119-basics-of-wireless-networking|Next →]]
