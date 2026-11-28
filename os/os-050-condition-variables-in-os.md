---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 50
title: "Condition Variables in OS"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Condition Variables in OS

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> A **condition variable** lets a thread **sleep until some condition becomes true**, while temporarily giving up a mutex. It's always used **with a mutex**: `wait()` atomically releases the mutex and sleeps, and re-acquires it when woken. Other threads call `signal()` (wake one) or `broadcast()` (wake all) after changing the condition.

## Key Points

- Pattern: lock → `while (!condition) wait(cv, mutex)` → work → unlock.
- Always wait in a **while loop**, not `if`: **spurious wakeups** happen, and another thread may consume the condition first.
- `signal` / `notify_one` wakes one waiter; `broadcast` / `notify_all` wakes all.
- A condition variable has **no memory**: a signal with no waiters is lost (unlike a semaphore).
- Mesa semantics (POSIX, Java): the signaller keeps running; the woken thread re-checks later.

## Example

```cpp
std::mutex m;
std::condition_variable cv;
bool ready = false;

void waiter() {
    std::unique_lock<std::mutex> lk(m);
    cv.wait(lk, [] { return ready; });   // loops internally on spurious wakeups
    /* proceed */
}

void notifier() {
    { std::lock_guard<std::mutex> lk(m); ready = true; }
    cv.notify_one();
}
```

## Interview Questions

> [!question]- Why must a condition variable be used with a mutex?
> The condition being waited on is shared state. The mutex protects it, and wait must release the mutex atomically with going to sleep, so a signal can't slip in between the check and the sleep (lost wakeup).

> [!question]- Why use a while loop around wait?
> Because of spurious wakeups, and because by the time the woken thread re-acquires the mutex, another thread may have changed the condition again.

> [!question]- Condition variable vs semaphore?
> A semaphore keeps a count, so a signal is remembered even with no waiter. A condition variable has no state; a signal with no waiting thread is lost, and the actual condition lives in separate shared variables.

---
[[os-049-producer-consumer-problem|← Prev]] · [[00-os-index|Operating Systems]] · [[os-051-monitoring-in-os|Next →]]
