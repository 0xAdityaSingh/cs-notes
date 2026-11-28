---
course: Operating Systems
module: 7
module_name: "Deadlock, Starvation, and Concurrency Bugs"
order: 66
title: "Debugging Concurrency Bugs"
difficulty: Pro
tags: [os, os-module-7]
status: todo
---
# Debugging Concurrency Bugs

<span class="badge pro">Pro</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 7: Deadlock, Starvation, and Concurrency Bugs</span>

> [!abstract] Concept
> **Concurrency bugs** (races, deadlocks, atomicity and ordering violations) are hard to debug because they depend on **timing**: they're often **non-deterministic**, disappear under a debugger (Heisenbugs), and show up only under load. Debugging relies on tools that detect bad patterns rather than waiting for the bug to strike.

## Key Points

- Common bug types: **data races**, **atomicity violations** (check-then-act), **order violations** (use before init), **deadlocks**.
- **ThreadSanitizer** (`-fsanitize=thread`): detects data races at runtime.
- **Helgrind / DRD** (Valgrind): races and lock-order problems.
- Deadlock debugging: dump all thread stacks (`gdb thread apply all bt`, `jstack`) and look for a cycle of threads waiting on locks.
- **Lock-order checking:** Linux kernel **lockdep** reports possible deadlocks before they happen.
- Make bugs reproducible: stress tests, more threads than cores, random sleeps / schedule fuzzing.
- Prevention beats debugging: immutable data, message passing, coarse locks first, consistent lock order.

## Example

```bash
g++ -fsanitize=thread -g race.cpp -o race && ./race
# WARNING: ThreadSanitizer: data race
#   Write of size 4 at 0x... by thread T2: ...
#   Previous write of size 4 at 0x... by thread T1: ...
```

## Interview Questions

> [!question]- Why are concurrency bugs hard to reproduce?
> They depend on the exact interleaving of threads, which changes with timing, load, CPU count, and even debugging or logging overhead.

> [!question]- How would you debug a suspected deadlock in production?
> Take a thread dump (gdb `thread apply all bt`, `jstack`, `pstack`), find threads blocked on lock acquisition, and identify the cycle of which thread holds which lock.

> [!question]- What is a check-then-act (atomicity) bug?
> Code checks a condition and then acts on it (e.g. `if (!map.contains(k)) map.put(k, v)`), but another thread changes the state between the check and the action. The check and act must be in one atomic operation.

---
[[os-065-priority-inversion|← Prev]] · [[00-os-index|Operating Systems]] · [[os-067-system-calls-in-operating-system|Next →]]
