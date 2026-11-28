---
course: Computer Networks
module: 13
module_name: "Wireless Networking"
order: 122
title: "IEEE 802.11 and Wi-Fi Generations"
difficulty: Basic
tags: [cn, cn-module-13]
status: todo
---
# IEEE 802.11 and Wi-Fi Generations

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 13: Wireless Networking</span>

> [!abstract] Concept
> **IEEE 802.11** is the family of standards behind Wi-Fi. Each amendment added speed and efficiency, and the Wi-Fi Alliance later gave them simple generation names: **Wi-Fi 4 (802.11n)**, **Wi-Fi 5 (802.11ac)**, **Wi-Fi 6 / 6E (802.11ax)** and **Wi-Fi 7 (802.11be)**. Gains come from wider channels, denser modulation, more spatial streams, and smarter ways of sharing airtime.

## Key Points

- **Wi-Fi 4 (802.11n):** MIMO and 40 MHz channels on 2.4 and 5 GHz.
- **Wi-Fi 5 (802.11ac):** 5 GHz only, 80/160 MHz channels, 256-QAM, downlink **MU-MIMO**.
- **Wi-Fi 6 (802.11ax):** **OFDMA** (split a channel among many users at once), uplink and downlink MU-MIMO, 1024-QAM, **Target Wake Time** (battery savings), **BSS colouring** (reuse in dense areas).
- **Wi-Fi 6E:** Wi-Fi 6 extended into the **6 GHz** band (lots of clean spectrum, WPA3 required).
- **Wi-Fi 7 (802.11be):** **320 MHz** channels, **4096-QAM**, **Multi-Link Operation (MLO)** across bands at once.
- Headline speeds are theoretical PHY maxima across all streams; one phone typically gets a small fraction.

## Example

| Generation | Standard | Year | Bands | Max channel | Peak PHY rate | Key features |
|---|---|---|---|---|---|---|
| (legacy) | 802.11b / a / g | 1999–2003 | 2.4 / 5 / 2.4 GHz | 20 MHz | 11 / 54 / 54 Mbps | DSSS, OFDM |
| Wi-Fi 4 | 802.11n | 2009 | 2.4, 5 GHz | 40 MHz | 600 Mbps | MIMO |
| Wi-Fi 5 | 802.11ac | 2013 | 5 GHz | 160 MHz | ~6.9 Gbps | 256-QAM, DL MU-MIMO |
| Wi-Fi 6 | 802.11ax | 2019 | 2.4, 5 GHz | 160 MHz | ~9.6 Gbps | OFDMA, 1024-QAM, TWT |
| Wi-Fi 6E | 802.11ax | 2020 | + 6 GHz | 160 MHz | ~9.6 Gbps | 6 GHz spectrum |
| Wi-Fi 7 | 802.11be | 2024 | 2.4, 5, 6 GHz | 320 MHz | ~46 Gbps | MLO, 4096-QAM |

## Interview Questions

> [!question]- What does OFDMA in Wi-Fi 6 improve?
> It divides a channel into small resource units so the AP can serve many clients in one transmission, which cuts latency and overhead in busy networks with lots of small packets.

> [!question]- Difference between Wi-Fi 6 and Wi-Fi 6E?
> Same 802.11ax technology; 6E adds the 6 GHz band, giving many more wide, interference-free channels (and requiring WPA3).

> [!question]- What is Multi-Link Operation in Wi-Fi 7?
> A client and AP can use several bands or channels (e.g. 5 GHz and 6 GHz) simultaneously, for higher throughput, lower latency and better reliability.

---
[[cn-121-wpa-and-wpa-wpa-2-wpa-3-security-handshake|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-123-why-wi-fi-speed-drops-in-real-life|Next →]]
