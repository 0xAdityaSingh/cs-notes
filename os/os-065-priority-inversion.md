---
course: Operating Systems
module: 7
module_name: "Deadlock, Starvation, and Concurrency Bugs"
order: 65
title: "Priority Inversion"
difficulty: Pro
tags: [os, os-module-7]
status: todo
---
# Priority Inversion

<span class="badge pro">Pro</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 7: Deadlock, Starvation, and Concurrency Bugs</span>

> [!abstract] Concept
> **Priority inversion** happens when a **high-priority** task waits for a lock held by a **low-priority** task, and a **medium-priority** task preempts the low-priority one, so the high-priority task is effectively blocked by a medium-priority task it has nothing to do with. It famously caused system resets on the **Mars Pathfinder** (1997).

## Key Points

- Needs: a shared lock, at least three priority levels, and preemptive scheduling.
- The high-priority task's wait becomes **unbounded**, since it depends on the medium task.
- **Priority inheritance:** the lock holder temporarily inherits the priority of the highest task waiting for the lock.
- **Priority ceiling:** each lock has a ceiling priority; a task holding it runs at that priority.
- Supported by RTOSes and POSIX (`PTHREAD_PRIO_INHERIT`).

## Example

![[gantt-f78935a1.svg]]

Low takes the lock, High arrives and blocks on it, then Medium preempts Low. High can't run until Medium finishes and Low releases the lock. With **priority inheritance**, Low would run at High's priority, and Medium couldn't preempt it.

## Interview Questions

> [!question]- What is priority inversion?
> When a high-priority task is blocked waiting for a resource held by a low-priority task, and medium-priority tasks preempt the low-priority one, effectively making the high-priority task wait on lower-priority work.

> [!question]- How does priority inheritance solve it?
> The low-priority lock holder temporarily inherits the high priority of the blocked task, so medium tasks can't preempt it; it releases the lock quickly and drops back to its own priority.

> [!question]- What happened on the Mars Pathfinder?
> A low-priority meteorological task held a bus mutex that a high-priority bus-management task needed, while medium-priority tasks preempted it. A watchdog saw the high-priority task miss its deadline and reset the system. Enabling priority inheritance fixed it.

---
[[os-064-starvation-vs-deadlock-vs-livelock|← Prev]] · [[00-os-index|Operating Systems]] · [[os-066-debugging-concurrency-bugs|Next →]]
