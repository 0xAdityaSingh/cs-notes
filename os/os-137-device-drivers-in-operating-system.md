---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 137
title: "Device Drivers in Operating System"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# Device Drivers in Operating System

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> A **device driver** is the kernel code that knows how to talk to one kind of hardware device. It translates generic OS requests (read this block, send this packet) into **device-specific commands** written to the controller's registers, and handles the device's interrupts. Drivers let the rest of the kernel treat very different hardware through **uniform interfaces**.

## Key Points

- Device classes: **block** (disks: random access to fixed-size blocks), **character** (keyboards, serial: byte streams), **network** (packets via sockets).
- Drivers talk to **device controllers** through I/O ports or **memory-mapped I/O** registers.
- Linux drivers are often **loadable kernel modules** (`insmod`, `modprobe`).
- A buggy driver runs in kernel mode and can crash the whole system; most kernel crashes are driver bugs.
- User-space drivers (microkernels, FUSE, UIO, VFIO) trade some speed for isolation.
- Driver split: **top half** (fast interrupt handler) and **bottom half** (deferred work: softirqs, tasklets, workqueues).

## Example

![[layers-885eb37e.svg]]

## Interview Questions

> [!question]- What is a device driver?
> Kernel software that controls a specific hardware device, translating generic OS I/O requests into commands for the device controller and handling its interrupts.

> [!question]- Block device vs character device?
> A block device (disk) supports random access in fixed-size blocks and goes through the buffer cache; a character device (keyboard, serial port) transfers an unstructured stream of bytes, usually sequentially.

> [!question]- Why are device drivers a common source of kernel crashes?
> They run in kernel mode with full privileges, are often written by third parties for diverse hardware, and a single bad pointer or race in a driver can corrupt kernel memory.

---
[[os-136-fragmentation-swap-space-and-bad-blocks|← Prev]] · [[00-os-index|Operating Systems]] · [[os-138-interrupts-in-operating-system|Next →]]
