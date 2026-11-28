---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 69
title: "Traps, Interrupts, and Exceptions"
difficulty: Core
tags: [os, os-module-8]
status: todo
---
# Traps, Interrupts, and Exceptions

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> The CPU stops normal execution and jumps into the kernel on three kinds of events. **Interrupts** are **asynchronous** signals from **hardware** (a key press, disk done, timer). **Exceptions** are **synchronous** errors caused by the current instruction (divide by zero, page fault). **Traps** are **deliberate** synchronous exceptions, most importantly system calls.

## Key Points

- **Interrupt:** external, asynchronous, can arrive between any two instructions. Handled by an **interrupt service routine (ISR)** via the **interrupt vector table**.
- **Exception (fault):** caused by an instruction. Some are recoverable (page fault → retry the instruction), some fatal (segfault → signal the process).
- **Trap:** an intentional exception (`syscall`, breakpoint `int3`); execution continues **after** the instruction.
- Faults restart the faulting instruction; traps continue with the next one; aborts can't recover.
- Interrupts can be **masked** (deferred); non-maskable interrupts (NMI) can't.

## Example

| | Interrupt | Exception | Trap |
|---|---|---|---|
| Source | Hardware device / timer | Current instruction's error | Deliberate instruction |
| Timing | Asynchronous | Synchronous | Synchronous |
| Example | Keyboard, disk done, timer tick | Divide by zero, page fault | System call, breakpoint |
| Resume at | Interrupted instruction | Same instruction (faults) | Next instruction |

## Interview Questions

> [!question]- Difference between an interrupt and a trap?
> An interrupt is an asynchronous hardware signal unrelated to the current instruction; a trap is a synchronous, software-generated event caused deliberately by an instruction, such as a system call.

> [!question]- Is a page fault an interrupt?
> No. It's a synchronous exception (a fault) caused by the current instruction. After the OS loads the page, the instruction is re-executed.

> [!question]- What is the interrupt vector table?
> A table of addresses of interrupt and exception handlers, indexed by vector number, that the CPU uses to jump to the right handler.

---
[[os-068-types-of-system-calls|← Prev]] · [[00-os-index|Operating Systems]] · [[os-070-fork-exec-wait-and-exit|Next →]]
