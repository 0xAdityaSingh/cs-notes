---
course: Operating Systems
module: 1
module_name: "Operating System Basics and OS Introduction"
order: 1
title: "Why Do We Need an Operating System?"
difficulty: Basic
tags: [os, os-module-1]
status: todo
---
# Why Do We Need an Operating System?

<span class="badge basic">Basic</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 1: Operating System Basics and OS Introduction</span>

> [!abstract] Concept
> Hardware on its own only understands raw instructions, memory addresses and device registers. Without an operating system, every program would have to drive the disk, the screen and the network card itself, and nothing would stop one program from overwriting another.
>
> The **operating system** is the software layer between programs and hardware. It gives programs simple, safe abstractions (files, processes, sockets) and decides who gets the CPU, memory and devices.

## Key Points

- **Abstraction:** programs call `read()` on a file instead of talking to disk sectors.
- **Resource sharing:** many programs share one CPU, one RAM and one disk without knowing about each other.
- **Protection:** one buggy program can't crash or spy on the others or the OS itself.
- **Convenience:** a common interface (system calls, drivers) means the same program runs on different hardware.
- **Efficiency:** the OS keeps the CPU and devices busy instead of idle while a program waits for I/O.
- Examples: Linux, Windows, macOS, Android, iOS.

## Example

| Without an OS | With an OS |
|---|---|
| Each app writes its own disk driver | Apps call `open()` / `read()` |
| One app runs at a time | Many apps share the CPU |
| Any app can overwrite any memory | Each app gets its own protected address space |

## Interview Questions

> [!question]- What is an operating system?
> System software that manages hardware resources and provides services and abstractions (processes, files, memory, I/O) to application programs. It sits between user programs and the hardware.

> [!question]- What are the main goals of an OS?
> Convenience (easy-to-use abstractions), efficiency (keep hardware utilised), and protection/isolation (programs can't interfere with each other or the OS).

> [!question]- Can a computer run without an OS?
> Yes: embedded firmware or a single bare-metal program can run directly on hardware. But then that program must handle devices itself and nothing else can safely share the machine.

---
[[00-os-index|Operating Systems]] · [[os-002-operating-system-as-a-manager|Next →]]
