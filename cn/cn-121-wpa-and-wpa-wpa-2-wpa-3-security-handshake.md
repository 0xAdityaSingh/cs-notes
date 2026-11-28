---
course: Computer Networks
module: 13
module_name: "Wireless Networking"
order: 121
title: "WPA and WPA/WPA-2/WPA-3 Security Handshake"
difficulty: Pro
tags: [cn, cn-module-13]
status: todo
---
# WPA and WPA/WPA-2/WPA-3 Security Handshake

<span class="badge pro">Pro</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 13: Wireless Networking</span>

> [!abstract] Concept
> Wi-Fi security evolved from the broken **WEP** to **WPA** (a stop-gap), **WPA2** (AES-CCMP) and **WPA3**. In WPA2 and WPA3, after association, the AP and client run the **4-way handshake**: using a shared **PMK**, they exchange random nonces, each derive the same session key (**PTK**), prove it with a MIC, and the AP delivers the group key (**GTK**). **WPA3-Personal** derives the PMK with **SAE**, which blocks offline password guessing.

## Key Points

- **WEP:** RC4 with a short IV; crackable in minutes. Never use it.
- **WPA:** TKIP (still RC4-based), an interim fix; deprecated.
- **WPA2:** AES-**CCMP**. Personal mode: PMK = PBKDF2(passphrase, SSID, 4096 iterations).
- **WPA2 weakness:** anyone who captures the handshake can try passwords **offline**; the 2017 **KRACK** attack abused key reinstallation (patched).
- **WPA3-Personal:** **SAE** (Dragonfly) key exchange → no offline dictionary attacks, and **forward secrecy**. **Protected Management Frames (PMF)** are mandatory.
- **PTK = PRF(PMK, ANonce, SNonce, AP MAC, client MAC)**; it's split into keys for confirming (KCK), encrypting the handshake (KEK) and encrypting data (TK).
- **GTK:** shared group key for broadcast and multicast traffic, sent encrypted in message 3.

## Example

```mermaid
sequenceDiagram
    participant C as Client
    participant AP as Access point
    Note over C,AP: Both already have the PMK (from PSK, SAE or 802.1X)
    AP->>C: Message 1: ANonce
    Note over C: Picks SNonce, derives PTK
    C->>AP: Message 2: SNonce + MIC
    Note over AP: Derives the same PTK, checks MIC
    AP->>C: Message 3: GTK (encrypted) + MIC, install keys
    C->>AP: Message 4: ACK
    Note over C,AP: Data now encrypted with the PTK, broadcast with the GTK
```

| Standard | Year | Encryption | Status |
|---|---|---|---|
| WEP | 1997 | RC4 | Broken |
| WPA | 2003 | TKIP (RC4) | Deprecated |
| WPA2 | 2004 | AES-CCMP | Acceptable with a strong passphrase |
| WPA3 | 2018 | AES-CCMP / GCMP-256, SAE, PMF | Recommended |

## Interview Questions

> [!question]- What happens in the WPA2 4-way handshake?
> The AP sends ANonce; the client generates SNonce, derives the PTK from the PMK, both nonces and both MACs, and returns SNonce with a MIC. The AP derives the same PTK, verifies the MIC, and sends the encrypted GTK with a MIC. The client acknowledges, and both install the keys.

> [!question]- Why is WPA3-Personal more secure than WPA2-Personal?
> WPA3 uses SAE, a password-authenticated key exchange: a captured handshake can't be used for offline dictionary attacks, and each session gets fresh keys (forward secrecy). It also makes protected management frames mandatory.

> [!question]- Why is WEP insecure?
> It uses RC4 with a 24-bit IV that repeats quickly and a weak integrity check, so attackers can recover the key from captured traffic within minutes.

---
[[cn-120-wi-fi-joining-flow|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-122-ieee-802-11-and-wi-fi-generations|Next →]]
