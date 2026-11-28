---
course: Low-Level Design
module: 13
module_name: "Interview Problems (Part-3)"
order: 65
title: "Types of Locking Mechanism"
difficulty: Core
tags: [lld, lld-module-13]
status: todo
---
# Types of Locking Mechanism

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 13: Interview Problems (Part-3)</span>

> [!abstract] Concept
> When several requests modify the same data (a wallet balance, a seat, a stock count), you need a **locking strategy**. **Pessimistic locking** locks the data **before** reading it, assuming conflicts are likely. **Optimistic locking** reads freely and **checks at write time** (via a version number) that nobody else changed the data, retrying if they did. Locks also differ in **granularity** (row vs table) and **scope** (single process vs distributed).

## Key Points

- **Pessimistic:** `SELECT ... FOR UPDATE`, mutexes. Safe under heavy contention, but holds locks longer and can deadlock.
- **Optimistic:** `UPDATE ... SET balance = ?, version = version + 1 WHERE id = ? AND version = ?`; 0 rows updated means a conflict, so retry. Great when conflicts are rare.
- **Row lock vs table lock:** row locks allow concurrency on other rows; table locks are simpler but serialize everything.
- **Shared (read) vs exclusive (write) locks:** many readers or one writer.
- **Distributed locks:** across services or machines, e.g. Redis (`SET key value NX PX ttl`) or ZooKeeper / etcd; always use a TTL and a **fencing token** so a stale holder can't write.
- **Avoid deadlock:** acquire multiple locks in a **global order** (e.g. by id), keep critical sections short, use timeouts.
- Choose: hot contended rows → pessimistic; mostly-independent updates → optimistic.

## Example

```mermaid
flowchart LR
    A[Read row + version] --> B[Compute new value]
    B --> C{"UPDATE ... WHERE version = old"}
    C -->|1 row updated| D[Success]
    C -->|0 rows: someone else won| A
```

Both strategies in one runnable program: a pessimistic, deadlock-free transfer with `std::scoped_lock`, and an optimistic counter with a version-check retry loop.

```cpp
#include <atomic>
#include <iostream>
#include <mutex>
#include <thread>
#include <vector>

struct Account {
    int id;
    long balance;
    std::mutex m;
};

// Pessimistic: lock both accounts. scoped_lock acquires them with a
// deadlock-avoidance algorithm, so A->B and B->A in parallel can't deadlock.
bool transfer(Account& from, Account& to, long amount) {
    std::scoped_lock lock(from.m, to.m);
    if (from.balance < amount) return false;
    from.balance -= amount;
    to.balance += amount;
    return true;
}

// Optimistic: value and version packed together; write only if nobody changed it.
struct Versioned {
    long value;
    long version;
};

std::atomic<Versioned> stock{Versioned{100, 0}};
std::atomic<int> retries{0};

bool buy(long qty) {
    Versioned cur = stock.load();
    while (true) {
        if (cur.value < qty) return false;
        Versioned next{cur.value - qty, cur.version + 1};
        if (stock.compare_exchange_weak(cur, next)) return true;  // version matched
        retries++;  // someone else updated first: cur now holds the fresh value, retry
    }
}

int main() {
    Account a{1, 1000, {}}, b{2, 1000, {}};
    std::vector<std::thread> ts;
    for (int i = 0; i < 4; i++) {
        ts.emplace_back([&] { for (int k = 0; k < 1000; k++) transfer(a, b, 1); });
        ts.emplace_back([&] { for (int k = 0; k < 1000; k++) transfer(b, a, 1); });
    }
    for (auto& t : ts) t.join();
    std::cout << "A=" << a.balance << " B=" << b.balance
              << " total=" << a.balance + b.balance << std::endl;  // total stays 2000

    std::vector<std::thread> buyers;
    std::atomic<int> sold{0};
    for (int i = 0; i < 8; i++)
        buyers.emplace_back([&] { for (int k = 0; k < 20; k++) if (buy(1)) sold++; });
    for (auto& t : buyers) t.join();
    std::cout << "sold=" << sold << " left=" << stock.load().value
              << " version=" << stock.load().version << std::endl;  // sold=100 left=0
    return (a.balance + b.balance == 2000 && sold == 100) ? 0 : 1;
}
```

## Interview Questions

> [!question]- Optimistic vs pessimistic locking: when do you use each?
> Pessimistic locking (lock before read) suits high-contention data where conflicts are common, like a popular seat or a hot wallet, because retries would waste work. Optimistic locking (version check at write) suits low-contention data: no locks are held while working, and the rare conflict is handled by retrying.

> [!question]- How do you implement optimistic locking in SQL?
> Add a version column. Read the row and its version, then `UPDATE t SET ..., version = version + 1 WHERE id = ? AND version = ?`. If the update affects 0 rows, another transaction changed it first, so re-read and retry (or report a conflict).

> [!question]- What can go wrong with a Redis-based distributed lock?
> The holder can pause (GC, network) past the TTL, the lock expires, another client acquires it, and both write. Use short critical sections, a TTL, release only if you still own the lock (compare the stored token), and fencing tokens checked by the storage layer to reject stale writers.

---
[[lld-064-digital-wallet-design|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-066-digital-wallet-code|Next →]]
