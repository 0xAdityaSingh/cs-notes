---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 42
title: "Bakery Algorithm"
difficulty: Pro
tags: [os, os-module-6]
status: todo
---
# Bakery Algorithm

<span class="badge pro">Pro</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> **Lamport's Bakery algorithm** solves the critical section problem for **N processes**. It works like a bakery: each process takes a **ticket number** one larger than any it can see, and the process with the **smallest ticket** enters first. Ties are broken by **process ID**.

## Key Points

- Shared: `bool choosing[N]`, `int number[N]`.
- Taking a ticket: `number[i] = 1 + max(number[0..N-1])`.
- Two processes can get the same number (they read max simultaneously), so compare pairs `(number, id)` lexicographically.
- `choosing[i]` makes others wait until process i has finished picking its number.
- Provides mutual exclusion, progress and **FCFS fairness** (bounded waiting).
- Ticket numbers can grow without bound; uses busy waiting.

## Example

```c
choosing[i] = true;
number[i] = 1 + max(number[0], ..., number[N-1]);
choosing[i] = false;
for (int j = 0; j < N; j++) {
    while (choosing[j]) ;                        // wait while j picks
    while (number[j] != 0 &&
           (number[j], j) < (number[i], i)) ;    // j goes first
}
/* critical section */
number[i] = 0;
```

## Interview Questions

> [!question]- How does the Bakery algorithm break ties between equal tickets?
> By comparing process IDs: the pair (number, id) is compared lexicographically, so the lower ID goes first.

> [!question]- Why is the choosing array needed?
> Without it, a process could compare against another process that is midway through computing its ticket, and both could enter the critical section.

> [!question]- What's a drawback of the Bakery algorithm?
> Ticket numbers can grow without limit, and it relies on busy waiting and N-way scanning.

---
[[os-041-petersons-algorithm|← Prev]] · [[00-os-index|Operating Systems]] · [[os-043-hardware-synchronization-principles|Next →]]
