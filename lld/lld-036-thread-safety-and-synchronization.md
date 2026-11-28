---
course: Low-Level Design
module: 7
module_name: "Multithreading and Concurrency"
order: 36
title: "Thread Safety and Synchronization"
difficulty: Core
tags: [lld, lld-module-7]
status: todo
---
# Thread Safety and Synchronization

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 7: Multithreading and Concurrency</span>

> [!abstract] Concept
> A class is **thread-safe** if its methods can be called from multiple threads at once without extra synchronisation by the caller and without breaking its invariants. In C++ an unsynchronised read/write or write/write on the same memory is a **data race**, which is **undefined behaviour**, not just a wrong answer. See [[os-037-thread-safety-reentrancy-and-race-condition|Thread Safety and Race Conditions (OS)]] for the OS view.

## Key Points

- Protect **invariants**, not just fields: if two fields must change together, guard them with the same lock.
- **Check-then-act** (`if (!map.count(k)) map[k] = v;`) is a race unless check and act happen under one lock.
- Use `std::atomic<T>` for single counters and flags; use a `std::mutex` for anything compound.
- **Immutability** and **thread confinement** avoid locking entirely.
- Keep critical sections short; never call unknown code (callbacks) while holding a lock.
- `const` methods aren't automatically safe: mark internal caches `mutable` and protect them.

## Example

```cpp
#include <atomic>
#include <iostream>
#include <mutex>
#include <thread>
#include <unordered_map>
#include <vector>

// Thread-safe inventory: the check and the update happen under one lock.
class Inventory {
public:
    void add(const std::string& item, int qty) {
        std::lock_guard<std::mutex> lock(m);
        stock[item] += qty;
    }
    bool reserve(const std::string& item, int qty) {
        std::lock_guard<std::mutex> lock(m);      // check-then-act is atomic
        auto it = stock.find(item);
        if (it == stock.end() || it->second < qty) return false;
        it->second -= qty;
        return true;
    }
private:
    std::mutex m;
    std::unordered_map<std::string, int> stock;
};

int main() {
    Inventory inv;
    inv.add("book", 100);
    std::atomic<int> granted{0};

    std::vector<std::thread> buyers;
    for (int t = 0; t < 8; ++t)
        buyers.emplace_back([&] {
            for (int i = 0; i < 50; ++i)
                if (inv.reserve("book", 1)) granted++;
        });
    for (auto& b : buyers) b.join();

    std::cout << "granted = " << granted << "\n";   // exactly 100, never more
    return granted == 100 ? 0 : 1;
}
```

## Interview Questions

> [!question]- What is a data race in C++?
> Two threads access the same memory location concurrently, at least one access is a write, and there's no synchronisation between them. The C++ standard makes this undefined behaviour.

> [!question]- What is a check-then-act bug?
> Code checks a condition and then acts on it in separate steps, e.g. 'if seat is free, book it'. Another thread can change the state between the check and the act, so both threads book the same seat. The fix is to make both steps atomic under one lock.

> [!question]- When is std::atomic enough and when do you need a mutex?
> std::atomic is enough for a single independent value such as a counter or flag. If an operation reads or updates several values that must stay consistent, or a container, you need a mutex.

---
[[lld-035-thread-pools-and-executors|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-037-locks-and-synchronization-mechanism|Next →]]
