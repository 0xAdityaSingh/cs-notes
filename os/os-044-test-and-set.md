---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 44
title: "Test-and-Set"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Test-and-Set

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> **Test-and-Set (TAS)** atomically **sets a memory word to true and returns its old value**. If the old value was false, the caller got the lock; if true, someone else holds it, so keep trying. It's the simplest way to build a **spinlock**.

## Key Points

- Atomic semantics: `old = *target; *target = true; return old;`.
- Lock: `while (test_and_set(&lock)) ;`. Unlock: `lock = false;`.
- Gives **mutual exclusion**, but **not bounded waiting**: an unlucky thread can keep losing.
- Bounded waiting can be added with a `waiting[]` array that passes the lock round-robin.
- Spinning hammers the cache line; **test-and-test-and-set** (spin on a plain read first) reduces traffic.
- C/C++: `std::atomic_flag::test_and_set()`.

## Example

```cpp
#include <atomic>
std::atomic_flag lock = ATOMIC_FLAG_INIT;

void enter() { while (lock.test_and_set(std::memory_order_acquire)) ; }  // spin
void leave() { lock.clear(std::memory_order_release); }
```

## Interview Questions

> [!question]- What does test-and-set do?
> Atomically reads a boolean, sets it to true, and returns the old value. If it returns false, the caller has acquired the lock.

> [!question]- Does a basic TAS spinlock satisfy bounded waiting?
> No. Whichever thread happens to execute TAS right after the release wins, so a thread could starve. An extra waiting array that hands the lock to the next waiting thread fixes it.

> [!question]- What is test-and-test-and-set?
> Spin on a plain read of the lock until it looks free, then try TAS. This reduces expensive cache-line invalidations while waiting.

---
[[os-043-hardware-synchronization-principles|← Prev]] · [[00-os-index|Operating Systems]] · [[os-045-compare-and-swap|Next →]]
