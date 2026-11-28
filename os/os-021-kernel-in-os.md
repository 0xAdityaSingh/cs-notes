---
course: Operating Systems
module: 4
module_name: "Kernel, OS Structures, and Advanced Scheduling"
order: 21
title: "Kernel in OS"
difficulty: Basic
tags: [os, os-module-4]
status: todo
---
# Kernel in OS

<span class="badge basic">Basic</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 4: Kernel, OS Structures, and Advanced Scheduling</span>

> [!abstract] Concept
> The **kernel** is the core of the operating system. It is always resident in memory, runs in **kernel mode**, and handles the most fundamental jobs: process scheduling, memory management, device control and system calls. Everything else (shells, GUIs, utilities) runs on top of it in user mode.

## Key Points

- Responsibilities: process/thread management, memory management, device drivers & I/O, file systems, IPC, security.
- Runs with full hardware privileges; a kernel bug can crash the whole machine.
- User programs reach the kernel only through **system calls**, **interrupts** and **exceptions**.
- The kernel is the OS core; the full OS also includes system programs and libraries.
- Kernel space vs user space: separate memory regions protected by hardware.

## Example

![[layers-364a23fe.svg]]

## Interview Questions

> [!question]- What is a kernel?
> The central, always-resident part of the OS that runs in privileged mode and manages CPU, memory, devices and system calls.

> [!question]- Difference between the kernel and the OS?
> The kernel is the core component that manages hardware and resources; the OS is the kernel plus system utilities, libraries, shells and often a GUI.

> [!question]- What is the difference between kernel space and user space?
> Kernel space is protected memory where the kernel runs with full privileges; user space is where applications run with restricted privileges and must use system calls to request kernel services.

---
[[os-020-multilevel-feedback-queue-mlfq-scheduling|← Prev]] · [[00-os-index|Operating Systems]] · [[os-022-types-of-operating-systems|Next →]]
