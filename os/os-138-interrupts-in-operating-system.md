---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 138
title: "Interrupts in Operating System"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# Interrupts in Operating System

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> An **interrupt** is a signal from hardware telling the CPU that something needs attention, like a disk finishing a read or a packet arriving. The CPU **pauses** the current work, saves its state, runs the matching **interrupt handler (ISR)** found through the **interrupt vector table**, then resumes. Interrupts let the CPU do useful work instead of constantly checking devices.

## Key Points

- Raised over interrupt lines through an **interrupt controller** (APIC); modern devices use **MSI/MSI-X** (message-signalled interrupts).
- **Maskable** interrupts can be deferred; **non-maskable interrupts (NMI)** can't (hardware errors, watchdogs).
- **Priorities:** higher-priority interrupts can preempt lower-priority handlers.
- Handlers must be **fast**: do minimal work (top half) and defer the rest (bottom half).
- The **timer interrupt** drives preemptive scheduling.
- Heavy interrupt rates cause **interrupt storms / livelock**; NICs use **interrupt coalescing** or switch to polling (Linux NAPI).

## Example

```mermaid
sequenceDiagram
    participant Dev as Device
    participant CPU
    participant ISR as Interrupt handler
    CPU->>CPU: running a process
    Dev->>CPU: raise interrupt (IRQ)
    CPU->>CPU: finish current instruction, save state
    CPU->>ISR: jump via interrupt vector table
    ISR->>Dev: acknowledge, read status / data
    ISR->>CPU: schedule deferred work, return
    CPU->>CPU: restore state, resume (or reschedule)
```

## Interview Questions

> [!question]- What happens when an interrupt occurs?
> The CPU finishes the current instruction, saves the program counter and registers, switches to kernel mode, looks up the handler in the interrupt vector table, runs it, then restores state and resumes (or schedules another process).

> [!question]- Maskable vs non-maskable interrupts?
> Maskable interrupts can be temporarily disabled by the CPU (e.g. during critical kernel sections). Non-maskable interrupts can't be ignored and signal critical events like hardware failures.

> [!question]- Why are interrupt handlers split into top and bottom halves?
> While the top half runs, other interrupts may be masked, so it does only urgent work (acknowledge the device, grab data). Longer processing is deferred to a bottom half that runs later with interrupts enabled.

---
[[os-137-device-drivers-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-139-dma-in-operating-system|Next →]]
