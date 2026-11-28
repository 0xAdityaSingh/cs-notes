---
course: Operating Systems
module: 6
module_name: "Process Synchronization and Concurrency Control"
order: 54
title: "Dining Philosophers Problem"
difficulty: Core
tags: [os, os-module-6]
status: todo
---
# Dining Philosophers Problem

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 6: Process Synchronization and Concurrency Control</span>

> [!abstract] Concept
> In the **Dining Philosophers problem**, **five philosophers** sit at a round table with **one fork between each pair**. To eat, a philosopher needs **both** adjacent forks. If everyone picks up their left fork at the same time, nobody can get a right fork, causing **deadlock**. It illustrates deadlock and starvation when processes need multiple shared resources.

## Key Points

- Naive solution (each fork is a semaphore; take left then right) can **deadlock**.
- Fix 1: allow at most **4** philosophers at the table at once (a counting semaphore = 4).
- Fix 2: **asymmetric order**: odd philosophers take left first, even take right first (breaks the circular wait).
- Fix 3: take forks **only if both are free** (in a critical section / monitor with states THINKING, HUNGRY, EATING).
- Fix 4: number forks and always take the **lower-numbered fork first** (resource ordering).
- Starvation is still possible in some fixes unless fairness is added.

## Example

```mermaid
flowchart LR
    P0((P0)) --- F0[fork 0] --- P1((P1)) --- F1[fork 1] --- P2((P2))
    P2 --- F2[fork 2] --- P3((P3)) --- F3[fork 3] --- P4((P4))
    P4 --- F4[fork 4] --- P0
```

Resource ordering fix:
```c
void philosopher(int i) {
    int first = min(i, (i + 1) % 5), second = max(i, (i + 1) % 5);
    while (1) {
        think();
        sem_wait(&fork[first]);    // always lower-numbered fork first
        sem_wait(&fork[second]);
        eat();
        sem_post(&fork[second]);
        sem_post(&fork[first]);
    }
}
```

## Interview Questions

> [!question]- Why can the naive dining philosophers solution deadlock?
> If all five pick up their left fork simultaneously, each waits forever for the right fork held by a neighbour: a circular wait.

> [!question]- Give ways to prevent deadlock in dining philosophers.
> Limit diners to four, use asymmetric pick-up order, acquire both forks atomically (monitor), or order the forks and always take the lower-numbered one first.

> [!question]- Which deadlock condition does resource ordering break?
> Circular wait: if everyone acquires resources in a global order, a cycle of waiting processes can't form.

---
[[os-053-sleeping-barber-problem|← Prev]] · [[00-os-index|Operating Systems]] · [[os-055-deadlock-in-operating-systems|Next →]]
