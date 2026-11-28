---
course: Operating Systems
module: 5
module_name: "Threads and Multithreading in Operating System"
order: 37
title: "Thread Safety, Reentrancy, and Race Condition"
difficulty: Core
tags: [os, os-module-5]
status: todo
---
# Thread Safety, Reentrancy, and Race Condition

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 5: Threads and Multithreading in Operating System</span>

> [!abstract] Concept
> Code is **thread-safe** if it behaves correctly when called from multiple threads at the same time. Code is **reentrant** if it can be safely interrupted mid-execution and called again (e.g. from a signal handler) before the first call finishes. A **race condition** is a bug where the result depends on the unpredictable timing of threads.

## Key Points

- **Race condition:** two threads access shared data, at least one writes, without synchronization.
- **Thread-safe:** achieved with locks, atomics, immutable data, or thread-local storage.
- **Reentrant:** uses no static or global mutable state, doesn't hold locks across the call, and works only on arguments and locals.
- Reentrant code is usually thread-safe, but thread-safe code (using locks) is not necessarily reentrant: re-entering while holding a lock can **deadlock**.
- Classic example: `strtok` is neither (hidden static state); `strtok_r` is reentrant.

## Example

```c
// NOT thread-safe, NOT reentrant: shared static buffer
char* to_upper(const char* s) {
    static char buf[100];
    ...
    return buf;
}

// Reentrant: caller provides the buffer
void to_upper_r(const char* s, char* out) { ... }
```

## Interview Questions

> [!question]- What is a race condition?
> A situation where the outcome depends on the relative timing of threads accessing shared data, with at least one write and no proper synchronization.

> [!question]- Difference between reentrant and thread-safe?
> Thread-safe: correct when called concurrently from multiple threads (possibly using locks). Reentrant: correct even when interrupted and re-invoked within the same thread, which requires no shared mutable state. Reentrant functions are usually thread-safe; the reverse isn't guaranteed.

> [!question]- How can you make a function thread-safe?
> Avoid shared mutable state (use locals or parameters), or protect it with mutexes or atomics, or give each thread its own copy with thread-local storage.

---
[[os-036-multiprogramming-vs-multitasking-vs-multiprocessing-vs-multithreading|← Prev]] · [[00-os-index|Operating Systems]] · [[os-038-race-conditions-in-operating-systems|Next →]]
