---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 51
title: "Monitoring in OS"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Monitoring in OS

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> A **monitor** is a high-level synchronization construct: an object or module that bundles **shared data**, the **procedures** that operate on it, and **condition variables**, with the guarantee that **only one thread is active inside the monitor at a time**. The compiler or runtime inserts the locking, so programmers can't forget it.

## Key Points

- Mutual exclusion is **automatic** for all monitor procedures.
- Condition variables inside the monitor: `x.wait()` and `x.signal()`.
- **Hoare semantics:** the signalled thread runs immediately. **Mesa semantics:** the signaller continues and the waiter re-checks later (used in practice).
- Java: every object is a monitor (`synchronized`, `wait()`, `notify()`, `notifyAll()`).
- Safer than raw semaphores: less risk of a mismatched wait/signal.

## Example

```java
class BoundedCounter {
    private int count = 0;
    private final int max = 10;

    public synchronized void increment() throws InterruptedException {
        while (count == max) wait();   // releases the monitor lock
        count++;
        notifyAll();
    }

    public synchronized void decrement() throws InterruptedException {
        while (count == 0) wait();
        count--;
        notifyAll();
    }
}
```

## Interview Questions

> [!question]- What is a monitor?
> A synchronization construct that encapsulates shared data with the procedures that access it, ensuring only one thread executes inside at a time, plus condition variables for waiting.

> [!question]- Monitor vs semaphore?
> Semaphores are low-level and error-prone (you must place every wait and signal correctly). Monitors provide built-in mutual exclusion and structured condition waiting at the language level.

> [!question]- Hoare vs Mesa monitor semantics?
> Hoare: on signal, the waiting thread runs immediately and the signaller waits. Mesa: the signaller continues; the woken thread is merely made runnable and must re-check its condition (hence while loops).

---
[[os-050-condition-variables-in-os|← Prev]] · [[00-os-index|Operating Systems]] · [[os-052-readers-writers-problem|Next →]]
