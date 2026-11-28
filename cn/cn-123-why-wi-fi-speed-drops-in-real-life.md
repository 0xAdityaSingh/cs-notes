---
course: Computer Networks
module: 13
module_name: "Wireless Networking"
order: 123
title: "Why Wi-Fi speed drops in Real Life"
difficulty: Core
tags: [cn, cn-module-13]
status: todo
---
# Why Wi-Fi speed drops in Real Life

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 13: Wireless Networking</span>

> [!abstract] Concept
> A router advertising "1,200 Mbps" rarely delivers more than a few hundred megabits to one device. Wi-Fi is a **shared, half-duplex** medium with heavy **protocol overhead**, and the link rate drops as **signal quality** falls. Distance, walls, interference, crowded channels and slow neighbours on the same AP all eat into airtime.

## Key Points

- **Overhead:** preambles, inter-frame gaps, backoff and ACKs → real TCP throughput is often only **50–70%** of the PHY rate.
- **Half duplex + shared airtime:** every client on the channel takes turns, including uploads and the AP's own transmissions.
- **Rate adaptation:** distance and walls lower the SNR, so the device switches to a slower, more robust **MCS**.
- **Interference:** neighbouring networks on the same or overlapping channel, microwaves and Bluetooth (2.4 GHz), radar (DFS channel switching on 5 GHz).
- **Rate anomaly:** one slow, distant client uses lots of airtime and drags everyone down; **airtime fairness** helps.
- **Retransmissions** after collisions or errors, especially with **hidden nodes**.
- The bottleneck may not be Wi-Fi at all: the ISP plan, router CPU, or a server far away.

## Example

```mermaid
flowchart LR
    A["Advertised: 1200 Mbps (all streams, ideal)"] --> B["One 2x2 phone: ~600 Mbps PHY"]
    B --> C["Walls / distance: lower MCS, ~300 Mbps"]
    C --> D["Protocol overhead: ~200 Mbps"]
    D --> E["Shared with other devices and neighbours: ~80 Mbps actual"]
```
Illustrative numbers only; real values vary with environment and hardware.

## Interview Questions

> [!question]- Why is real Wi-Fi throughput much lower than the advertised speed?
> Advertised speeds are theoretical PHY rates for ideal conditions and all spatial streams. In practice protocol overhead, half-duplex sharing, lower rates from weak signals, interference and retransmissions reduce what one device gets.

> [!question]- What is the Wi-Fi rate anomaly?
> Because clients get roughly equal transmission opportunities, a slow client at a low rate occupies the channel for much longer per frame, reducing throughput for all faster clients.

> [!question]- How can you improve Wi-Fi performance at home?
> Use 5 or 6 GHz where possible, choose an uncongested channel, place the AP centrally and in the open, add mesh nodes or wired APs for coverage, upgrade old clients, and use wired connections for stationary devices.

---
[[cn-122-ieee-802-11-and-wi-fi-generations|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-124-how-wi-fi-avoids-collisions|Next →]]
