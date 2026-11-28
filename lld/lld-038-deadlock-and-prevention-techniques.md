---
course: Low-Level Design
module: 7
module_name: "Multithreading and Concurrency"
order: 38
title: "Deadlock and Prevention Techniques"
difficulty: Core
tags: [lld, lld-module-7]
status: todo
---
# Deadlock and Prevention Techniques

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 7: Multithreading and Concurrency</span>

> [!abstract] Concept
> A **deadlock** happens when threads each hold a lock and wait for a lock another one holds, so none can continue. In application code the classic case is two objects locked in opposite orders, like transferring money between two accounts from both directions at once. The four Coffman conditions and OS-level handling are in [[os-056-conditions-for-deadlock|Conditions for Deadlock]] and [[os-059-deadlock-prevention|Deadlock Prevention]].

## Key Points

- **Lock ordering:** always acquire locks in one global order (e.g. by account ID or address).
- **Lock several at once:** `std::scoped_lock(a, b)` / `std::lock(a, b)` acquire both without deadlock.
- **Try-lock with timeout/backoff:** `try_lock_for` then release everything and retry.
- **Hold fewer locks:** keep critical sections small; never call external code while holding a lock.
- **Avoid nested locking** across classes; prefer one coarse lock to many fine ones until profiling says otherwise.
- Detect in practice with thread dumps, ThreadSanitizer (`-fsanitize=thread`) and lock-order checkers.

## Example

```mermaid
flowchart LR
    T1((Thread 1: A to B)) -- holds --> LA[Lock A]
    T1 -. waits for .-> LB[Lock B]
    T2((Thread 2: B to A)) -- holds --> LB
    T2 -. waits for .-> LA
```

Fixed with `std::scoped_lock`, which acquires both locks with a deadlock-avoidance algorithm:

```cpp
#include <iostream>
#include <mutex>
#include <thread>
#include <vector>

struct Account {
    int id;
    long long balance;
    std::mutex m;
};

bool transfer(Account& from, Account& to, long long amount) {
    std::scoped_lock lock(from.m, to.m);   // locks both, no deadlock regardless of order
    if (from.balance < amount) return false;
    from.balance -= amount;
    to.balance += amount;
    return true;
}

int main() {
    Account a{1, 1000}, b{2, 1000};
    std::vector<std::thread> ts;
    for (int i = 0; i < 4; ++i) {
        ts.emplace_back([&] { for (int k = 0; k < 1000; ++k) transfer(a, b, 1); });
        ts.emplace_back([&] { for (int k = 0; k < 1000; ++k) transfer(b, a, 1); });
    }
    for (auto& t : ts) t.join();
    std::cout << "total = " << a.balance + b.balance << "\n";   // always 2000
    return a.balance + b.balance == 2000 ? 0 : 1;
}
```

## Interview Questions

> [!question]- How do you prevent deadlock when transferring between two accounts?
> Acquire both locks in a consistent global order (for example lower account ID first) or use std::scoped_lock / std::lock, which acquires multiple mutexes without deadlock.

> [!question]- What is lock ordering?
> A rule that every thread acquires locks in the same predefined order. It makes a circular wait impossible, which breaks one of the four necessary conditions for deadlock.

> [!question]- How would you find a deadlock in a running service?
> Take a thread dump (gdb 'thread apply all bt', jstack, etc.), find threads blocked acquiring locks, and map which thread holds which lock to find the cycle. Tools like ThreadSanitizer can flag lock-order inversions in testing.

---
[[lld-037-locks-and-synchronization-mechanism|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-039-producer-consumer-problem|Next →]]
