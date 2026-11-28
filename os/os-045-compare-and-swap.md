---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 45
title: "Compare-and-Swap"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Compare-and-Swap

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> **Compare-and-Swap (CAS)** atomically checks whether a memory location still holds an **expected** value and, only if it does, replaces it with a **new** value. It returns whether it succeeded (or the old value). CAS is the foundation of most **lock-free** algorithms.

## Key Points

- Semantics: `if (*addr == expected) { *addr = new; return true; } return false;`, all atomically.
- Typical pattern: read → compute → CAS; **retry in a loop** if someone changed it meanwhile.
- x86 `CMPXCHG`; C++ `compare_exchange_weak/strong`; Java `AtomicInteger.compareAndSet`.
- More powerful than TAS: can implement any lock-free data structure (consensus number ∞).
- **ABA problem:** value changes A → B → A, and CAS wrongly succeeds. Fixed with version tags or hazard pointers.

## Example

```cpp
#include <atomic>
std::atomic<int> counter{0};

void increment() {
    int old = counter.load();
    while (!counter.compare_exchange_weak(old, old + 1))
        ;  // 'old' is refreshed on failure; retry
}
```

## Interview Questions

> [!question]- How does compare-and-swap work?
> It atomically compares the value at an address with an expected value and, if equal, writes a new value. Otherwise it fails and (usually) reports the current value.

> [!question]- What is the ABA problem?
> A thread reads A, gets delayed, and meanwhile another thread changes the value to B and back to A. The first thread's CAS succeeds even though the state changed. Version counters or tagged pointers prevent it.

> [!question]- CAS vs test-and-set?
> TAS can only set a flag; CAS can conditionally install any value, so it supports lock-free counters, stacks and queues, not just locks.

---
[[os-044-test-and-set|← Prev]] · [[00-os-index|Operating Systems]] · [[os-046-locks-mutexes-and-types-of-locks|Next →]]
