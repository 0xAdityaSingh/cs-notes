---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 15
title: "Fiber Optic Cable"
difficulty: Basic
tags: [cn, cn-module-3]
status: todo
---
# Fiber Optic Cable

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> **Fibre optic cable** carries data as **pulses of light** through a thin glass or plastic **core**, kept inside by **total internal reflection** at the boundary with the **cladding**. It offers enormous bandwidth, very low loss over long distances, and complete immunity to electromagnetic interference.

## Key Points

- Structure: **core** → **cladding** (lower refractive index) → buffer coating → jacket.
- **Single-mode (SMF):** tiny core (~9 µm), one light path, laser; tens to hundreds of km; backbone and undersea cables.
- **Multi-mode (MMF):** larger core (50/62.5 µm), many paths, LED/VCSEL; up to a few hundred metres; data centres. Suffers **modal dispersion**.
- Light in glass travels at about **2 × 10⁸ m/s** (refractive index ≈ 1.5).
- Pros: high bandwidth, low attenuation, EMI immunity, hard to tap, thin and light.
- Cons: fragile, harder to splice and terminate, more expensive transceivers.

## Example

| | Single-mode | Multi-mode |
|---|---|---|
| Core diameter | ~9 µm | 50 or 62.5 µm |
| Light source | Laser | LED / VCSEL |
| Distance | 10–100+ km | Up to ~550 m |
| Dispersion | Very low | Modal dispersion |
| Typical use | ISP backbone, undersea | Data centre, campus |

## Interview Questions

> [!question]- How does light stay inside an optical fibre?
> Total internal reflection: the core has a higher refractive index than the cladding, so light hitting the boundary at a shallow angle reflects back into the core.

> [!question]- Single-mode vs multi-mode fibre?
> Single-mode has a tiny core allowing one light path, so it supports very long distances with a laser source. Multi-mode has a larger core allowing many paths, which causes modal dispersion and limits it to shorter distances, but it's cheaper.

> [!question]- Why is fibre immune to electromagnetic interference?
> It carries light, not electrical current, so external electromagnetic fields don't induce noise in it.

---
[[cn-014-twisted-pair-cable|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-016-coaxial-cable|Next →]]
