---
course: Computer Networks
module: 13
module_name: "Wireless Networking"
order: 119
title: "Basics of Wireless Networking"
difficulty: Basic
tags: [cn, cn-module-13]
status: todo
---
# Basics of Wireless Networking

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 13: Wireless Networking</span>

> [!abstract] Concept
> A Wi-Fi network is built around **access points (APs)** that bridge wireless clients (**stations**) to the wired network. Stations and an AP form a **BSS** identified by the AP's MAC address (**BSSID**); several APs sharing one network name (**SSID**) form an **ESS** that clients can roam across. Data travels on a **channel** within a frequency **band**.

## Key Points

- **SSID:** the network name. **BSSID:** the MAC address of one AP radio. **ESS:** multiple APs, same SSID, one network.
- **Infrastructure mode** (via an AP) vs **ad hoc / IBSS** (device to device) vs **mesh** (APs relay to each other).
- **2.4 GHz:** longer range, crowded, only 3 non-overlapping 20 MHz channels (1, 6, 11).
- **5 GHz:** many more channels, wider channels (40/80/160 MHz), shorter range; some channels need **DFS** (radar avoidance).
- **6 GHz** (Wi-Fi 6E / 7): lots of clean spectrum, WPA3 required, shortest range.
- Signal quality: **RSSI** in dBm (−50 excellent, −70 usable, −80 poor) and **SNR**; better SNR → higher **MCS** (modulation like 1024-QAM) → faster rates.
- **MIMO:** multiple antennas carry multiple **spatial streams** at once.

## Example

```mermaid
flowchart LR
    subgraph ESS["ESS: SSID HomeNet"]
        subgraph BSS1["BSS 1: BSSID aa:bb:cc:00:00:01"]
            AP1[AP 1]
            L[Laptop] -.-> AP1
            P[Phone] -.-> AP1
        end
        subgraph BSS2["BSS 2: BSSID aa:bb:cc:00:00:02"]
            AP2[AP 2]
            T[Tablet] -.-> AP2
        end
    end
    AP1 --- SW[Switch / router]
    AP2 --- SW
    SW --- NET((Internet))
```

## Interview Questions

> [!question]- Difference between SSID and BSSID?
> The SSID is the human-readable network name, which can be shared by many APs. The BSSID is the MAC address of a specific AP radio and uniquely identifies one BSS.

> [!question]- Why are channels 1, 6 and 11 recommended on 2.4 GHz?
> 2.4 GHz channels are only 5 MHz apart but about 20 MHz wide, so neighbouring channels overlap. 1, 6 and 11 are the only three that don't overlap each other (in most regions).

> [!question]- 2.4 GHz vs 5 GHz?
> 2.4 GHz travels further and through walls better but is crowded, with few channels and more interference. 5 GHz offers many more, wider channels and higher speeds, but has shorter range.

---
[[cn-118-wireless-networking-introduction|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-120-wi-fi-joining-flow|Next →]]
