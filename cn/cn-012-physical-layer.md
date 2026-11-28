---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 12
title: "Physical Layer"
difficulty: Basic
tags: [cn, cn-module-3]
status: todo
---
# Physical Layer

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> The **Physical layer** (Layer 1) moves raw **bits** over a medium. It defines the **electrical, optical or radio** characteristics: voltage levels, light pulses, frequencies, connector shapes, cable types, bit timing and data rate. It doesn't understand frames or addresses, only 0s and 1s as signals.

## Key Points

- **Line coding / encoding:** how bits become signals (NRZ, Manchester, 4B/5B, PAM4).
- **Bit synchronisation:** sender and receiver clocks must agree on bit boundaries.
- **Data rate:** bits per second; limited by bandwidth and noise (**Nyquist**: 2B·log₂L for noiseless; **Shannon**: B·log₂(1 + SNR) maximum).
- **Transmission mode:** simplex, half duplex, full duplex.
- **Topology and media:** cables, fibre, wireless; connectors (RJ-45, LC).
- Devices: **hubs**, **repeaters**, modems, NIC transceivers, cables.
- Impairments: **attenuation**, **noise**, **distortion**.

## Example

**Shannon capacity:** a 3,000 Hz phone line with SNR = 3162 (≈ 35 dB):

C = 3000 × log₂(1 + 3162) ≈ 3000 × 11.63 ≈ **34.9 kbps**, which is why analog modems topped out around 33.6–56 kbps.

## Interview Questions

> [!question]- What are the responsibilities of the physical layer?
> Transmitting raw bits over a medium: defining signals, encoding, data rate, synchronisation, transmission mode, physical topology, connectors and cables.

> [!question]- What is the Shannon capacity formula?
> C = B × log₂(1 + S/N), the theoretical maximum error-free data rate of a channel with bandwidth B and signal-to-noise ratio S/N.

> [!question]- Which devices operate at the physical layer?
> Hubs, repeaters, cables, connectors, modems and the transceiver part of NICs.

---
[[cn-011-encapsulation-and-decapsulation|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-013-transmission-media|Next →]]
