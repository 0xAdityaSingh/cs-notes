---
course: Operating Systems
module: 14
module_name: "OS Security, Virtualization, Containers, and Interview Revision"
order: 156
title: "Must-Know OS Interview and Exam Checklist"
difficulty: 
tags: [os, os-module-14]
status: todo
---
# Must-Know OS Interview and Exam Checklist

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 14: OS Security, Virtualization, Containers, and Interview Revision</span>

> [!abstract] Concept
> A one-page revision list of the OS topics interviewers and exams ask about most, with links back to the full notes. Use it the night before: if you can't explain a row in two sentences, open its page.

## Key Points

- **Processes and threads:** states, PCB, fork/exec, context switch, process vs thread.
- **CPU scheduling:** FCFS, SJF/SRTF, RR, priority; compute CT, TAT, WT from a table.
- **Synchronization:** race conditions, critical section requirements, mutex vs semaphore, producer-consumer.
- **Deadlock:** four conditions, prevention vs avoidance, Banker's algorithm numerical.
- **Memory:** paging, TLB effective access time, page faults, page replacement (FIFO / LRU / OPT, Belady).
- **Files and storage:** inodes, hard vs soft links, disk scheduling (SCAN / C-SCAN / LOOK), RAID levels.
- **Modern:** system calls, virtualization vs containers, namespaces and cgroups.

## Example

| Area | Must be able to explain | Notes |
|---|---|---|
| Processes | States, PCB, zombie vs orphan | [[os-008-process-states-and-process-control-block\|States & PCB]], [[os-072-zombie-and-orphan-processes\|Zombie & Orphan]] |
| Threads | Process vs thread, user vs kernel threads | [[os-029-threads-vs-processes\|Threads vs Processes]], [[os-031-user-level-threads-vs-kernel-level-threads\|ULT vs KLT]] |
| System calls | What happens on a syscall, fork/exec/wait | [[os-067-system-calls-in-operating-system\|System Calls]], [[os-070-fork-exec-wait-and-exit\|fork/exec]] |
| Scheduling | Compute TAT/WT; RR quantum trade-off | [[os-012-cpu-scheduling-basics\|Basics]], [[os-015-shortest-remaining-time-first-srtf-scheduling\|SRTF]], [[os-017-round-robin-rr-scheduling\|Round Robin]] |
| Synchronization | Critical section rules, mutex vs semaphore | [[os-039-critical-section-problem-and-mutual-exclusion\|Critical Section]], [[os-048-mutex-vs-semaphores\|Mutex vs Semaphore]] |
| Classic problems | Producer-consumer, readers-writers, dining philosophers | [[os-049-producer-consumer-problem\|Producer-Consumer]], [[os-054-dining-philosophers-problem\|Dining Philosophers]] |
| Deadlock | Coffman conditions, Banker's safety check | [[os-056-conditions-for-deadlock\|Conditions]], [[os-061-bankers-algorithm\|Banker's]] |
| Memory | Paging translation, TLB EAT, page fault steps | [[os-092-paging-in-operating-system\|Paging]], [[os-099-effective-access-time-with-tlb\|EAT]], [[os-102-page-fault-in-operating-system\|Page Fault]] |
| Page replacement | FIFO vs LRU vs OPT, Belady's anomaly, thrashing | [[os-107-lru-page-replacement\|LRU]], [[os-110-beladys-anomaly\|Belady]], [[os-111-thrashing-and-working-set-model\|Thrashing]] |
| File systems | Inode contents, hard vs soft link | [[os-117-inode-fcb-and-file-metadata\|Inode]], [[os-118-hard-link-vs-soft-link\|Links]] |
| Storage | Disk scheduling numericals, RAID levels | [[os-133-scan-and-c-scan-disk-scheduling\|SCAN / C-SCAN]], [[os-135-raid-in-operating-system\|RAID]] |
| I/O | Interrupts vs polling, DMA | [[os-140-polling-vs-interrupts-and-blocking-vs-non-blocking-i-o\|Polling vs Interrupts]], [[os-139-dma-in-operating-system\|DMA]] |
| Virtualization | VM vs container, namespaces & cgroups | [[os-150-containers-vs-virtual-machines\|Containers vs VMs]], [[os-151-namespaces-and-cgroups\|Namespaces & cgroups]] |

## Interview Questions

> [!question]- Explain what happens, end to end, when you run a program from the shell.
> The shell forks a child, which execs the program; the kernel creates an address space and loads the executable lazily via demand paging; the process joins the ready queue and is scheduled; its system calls trap into the kernel; on exit, the parent's wait reaps it.

> [!question]- How would you explain the difference between a mutex, a semaphore and a monitor in one breath?
> A mutex is an owned lock for mutual exclusion; a semaphore is a counter with atomic wait/signal used for signalling and counting resources; a monitor is a language-level construct bundling data, procedures and condition variables with automatic mutual exclusion.

> [!question]- What are the most common OS numericals in exams?
> CPU scheduling tables (CT, TAT, WT for FCFS, SJF, SRTF, RR, priority), Banker's algorithm safety sequences, paging address translation and page-table sizes, TLB effective access time, page replacement fault counts, and disk scheduling head-movement totals.

---
[[os-155-cpu-scheduling-exam-add-ons-convoy-effect-ljf-and-lrtf|← Prev]] · [[00-os-index|Operating Systems]]
