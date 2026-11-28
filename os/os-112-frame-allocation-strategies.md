---
course: Operating Systems
module: 11
module_name: "Page Replacement Algorithms and Thrashing"
order: 112
title: "Frame Allocation Strategies"
difficulty: Core
tags: [os, os-module-11]
status: todo
---
# Frame Allocation Strategies

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 11: Page Replacement Algorithms and Thrashing</span>

> [!abstract] Concept
> **Frame allocation** decides **how many frames each process gets**. Every process needs a **minimum** (set by the architecture: the pages one instruction can touch), and the rest can be split **equally**, **proportionally** to size, or by **priority**. Replacement can be **global** (take frames from any process) or **local** (only from itself).

## Key Points

- **Equal allocation:** m frames, n processes → m/n each.
- **Proportional allocation:** aᵢ = (sᵢ / S) × m, where sᵢ is the size of process i and S = Σ sᵢ.
- **Priority allocation:** proportional to priority, or take frames from lower-priority processes.
- **Global replacement:** better throughput; a process's fault rate depends on others.
- **Local replacement:** more predictable per process; may under-use free memory.
- **NUMA-aware** allocation prefers frames on the process's local memory node.

## Example

**Proportional allocation:** 62 free frames, process P1 is 10 pages and P2 is 127 pages (S = 137).

- P1 gets 10/137 × 62 ≈ **4** frames
- P2 gets 127/137 × 62 ≈ **57** frames

With **equal allocation**, each would get 31, wasting frames on the small process.

## Interview Questions

> [!question]- Equal vs proportional frame allocation?
> Equal gives every process the same number of frames; proportional gives each process frames in proportion to its size, so larger processes get more.

> [!question]- Global vs local replacement?
> Global lets a faulting process take a frame from any process, improving overall throughput but making performance depend on other processes. Local restricts it to its own frames, which is more predictable but can waste memory.

> [!question]- Why is there a minimum number of frames per process?
> A single instruction may reference several pages (instruction, operands, indirect addresses). The process needs at least that many frames, or the instruction can never complete.

---
[[os-111-thrashing-and-working-set-model|← Prev]] · [[00-os-index|Operating Systems]] · [[os-113-file-system-in-operating-system|Next →]]
