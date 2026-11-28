---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 19
title: "Mac address"
difficulty: Basic
tags: [cn, cn-module-3]
status: todo
---
# Mac address

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> A **MAC (Media Access Control) address** is a **48-bit hardware address** that identifies a network interface on a **local** network segment. It's written as six hex bytes, like `3C:22:FB:1A:9E:07`. The first 3 bytes are the **OUI** (the manufacturer's ID) and the last 3 are assigned by the manufacturer.

## Key Points

- 48 bits → 2⁴⁸ ≈ 281 trillion addresses.
- Used by Layer 2 (Ethernet, Wi-Fi) to deliver frames **within one LAN**; IP addresses deliver across networks.
- Bit 0 of the first byte: **0 = unicast, 1 = multicast**. Bit 1: **0 = globally unique, 1 = locally administered**.
- Broadcast address: `FF:FF:FF:FF:FF:FF`.
- Burned into the NIC but can be changed in software (**spoofing**); phones use **randomised MACs** for privacy on Wi-Fi.
- IP → MAC mapping is found with **ARP** (IPv4) or **NDP** (IPv6).

## Example

| Part | Bytes | Example `3C:22:FB:1A:9E:07` |
|---|---|---|
| OUI (vendor ID) | First 3 | `3C:22:FB` |
| NIC-specific | Last 3 | `1A:9E:07` |

First byte `0x3C` = `00111100`: lowest bit 0 → **unicast**, next bit 0 → **globally unique**.

## Interview Questions

> [!question]- What is a MAC address and how long is it?
> A 48-bit (6-byte) Layer 2 hardware address that uniquely identifies a network interface on a local network, written as 12 hexadecimal digits.

> [!question]- MAC address vs IP address?
> A MAC address is a flat, hardware-level address used for delivery within a local network segment. An IP address is a hierarchical, logical address used for routing across networks and can change when the device moves.

> [!question]- What is the broadcast MAC address?
> FF:FF:FF:FF:FF:FF: frames sent to it are delivered to every device in the broadcast domain.

---
[[cn-018-network-device|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-020-error-detection|Next →]]
