---
course: Computer Networks
module: 13
module_name: "Wireless Networking"
order: 125
title: "Wi-Fi Frame Types"
difficulty: Core
tags: [cn, cn-module-13]
status: todo
---
# Wi-Fi Frame Types

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 13: Wireless Networking</span>

> [!abstract] Concept
> 802.11 frames fall into three types. **Management frames** set up and maintain the connection (beacons, probes, authentication, association, deauthentication). **Control frames** help deliver other frames (RTS, CTS, ACK, Block Ack). **Data frames** carry the actual payload. Unlike Ethernet, a Wi-Fi frame can carry up to **four MAC addresses**, because the AP sits between the wireless sender and the wired destination.

## Key Points

- **Management:** Beacon, Probe Request/Response, Authentication, Association Request/Response, Reassociation, Disassociation, **Deauthentication**, Action.
- **Control:** RTS, CTS, **ACK**, Block Ack / Block Ack Request, PS-Poll (power save).
- **Data:** Data, **QoS Data** (with priority for voice and video), Null (tells the AP the client is entering power-save).
- **Frame Control** field: type, subtype, To DS / From DS bits, retry, power management, protected flag.
- Addresses (To DS=1, client → AP): Address 1 = BSSID (receiver), Address 2 = client (transmitter), Address 3 = final destination. Address 4 is used only between APs (WDS/mesh).
- Management frames were unencrypted originally, enabling **deauth attacks**; **802.11w Protected Management Frames** fix this (mandatory in WPA3).

## Example

```mermaid
flowchart TB
    F[802.11 frame types]
    F --> M[Management]
    F --> C[Control]
    F --> D[Data]
    M --> M1["Beacon, Probe req/resp"]
    M --> M2["Auth, Association, Deauth"]
    C --> C1["RTS, CTS"]
    C --> C2["ACK, Block Ack"]
    D --> D1["Data, QoS Data"]
    D --> D2["Null (power save)"]
```

## Interview Questions

> [!question]- What are the three types of 802.11 frames?
> Management frames (network discovery and connection: beacons, probes, auth, association), control frames (medium access and delivery: RTS, CTS, ACK) and data frames (payload).

> [!question]- Why does an 802.11 frame have up to four address fields?
> Wireless frames often pass through an AP that bridges to another network, so the frame needs the immediate receiver and transmitter (radio hop) as well as the original source and final destination. Four are used when APs bridge to each other (WDS/mesh).

> [!question]- What is a deauthentication attack and how is it prevented?
> An attacker forges deauthentication management frames to kick clients off the network (to cause disruption or capture a re-handshake). 802.11w Protected Management Frames, mandatory in WPA3, authenticate these frames.

---
[[cn-124-how-wi-fi-avoids-collisions|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-126-wi-fi-security|Next →]]
