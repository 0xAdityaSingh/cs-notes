---
course: Low-Level Design
module: 7
module_name: "Multithreading and Concurrency"
order: 37
title: "Locks and Synchronization Mechanism"
difficulty: Core
tags: [lld, lld-module-7]
status: todo
---
# Locks and Synchronization Mechanism

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 7: Multithreading and Concurrency</span>

> [!abstract] Concept
> C++ offers a toolbox of synchronisation primitives. **Mutexes** give exclusive access, **RAII lock guards** make sure they're released, **shared mutexes** allow many readers or one writer, **condition variables** let threads wait for a state change, and **atomics** handle simple values without locks. Picking the lightest tool that preserves your invariants is the skill. OS-level details: [[os-046-locks-mutexes-and-types-of-locks|Locks and Mutexes]], [[os-047-semaphores|Semaphores]], [[os-050-condition-variables-in-os|Condition Variables]].

## Key Points

- `std::mutex` + `std::lock_guard` (simple scope lock) or `std::unique_lock` (can unlock early, needed by condition variables).
- `std::scoped_lock(m1, m2)` locks several mutexes at once with deadlock avoidance (C++17).
- `std::shared_mutex` + `std::shared_lock` for readers, `std::unique_lock` for writers: good for read-heavy caches.
- `std::recursive_mutex` lets the same thread lock twice; usually a design smell.
- `std::condition_variable`: always `wait` with a **predicate** to handle spurious wakeups.
- `std::atomic` and `compare_exchange_*` for lock-free counters and flags; C++20 adds `std::counting_semaphore` and `std::latch`.

## Example

```cpp
#include <iostream>
#include <shared_mutex>
#include <string>
#include <thread>
#include <unordered_map>
#include <vector>

// Read-heavy config cache: many readers in parallel, one writer at a time.
class ConfigCache {
public:
    std::string get(const std::string& key) const {
        std::shared_lock<std::shared_mutex> lock(m);   // shared (read) lock
        auto it = data.find(key);
        return it == data.end() ? "" : it->second;
    }
    void set(const std::string& key, std::string value) {
        std::unique_lock<std::shared_mutex> lock(m);   // exclusive (write) lock
        data[key] = std::move(value);
    }
private:
    mutable std::shared_mutex m;
    std::unordered_map<std::string, std::string> data;
};

int main() {
    ConfigCache cache;
    cache.set("mode", "fast");
    std::vector<std::thread> readers;
    int hits[4] = {0, 0, 0, 0};
    for (int t = 0; t < 4; ++t)
        readers.emplace_back([&, t] {
            for (int i = 0; i < 1000; ++i)
                if (!cache.get("mode").empty()) hits[t]++;
        });
    std::thread writer([&] { for (int i = 0; i < 100; ++i) cache.set("mode", i % 2 ? "fast" : "safe"); });
    for (auto& r : readers) r.join();
    writer.join();
    std::cout << "reads: " << hits[0] + hits[1] + hits[2] + hits[3] << "\n";   // 4000
    return hits[0] + hits[1] + hits[2] + hits[3] == 4000 ? 0 : 1;
}
```

## Interview Questions

> [!question]- lock_guard vs unique_lock?
> lock_guard locks in its constructor and unlocks in its destructor, nothing else. unique_lock can be unlocked and relocked, deferred, moved, and is required by condition_variable::wait.

> [!question]- When would you use a shared_mutex?
> When reads vastly outnumber writes, e.g. a configuration cache or routing table. Many readers can hold the shared lock at once, while writers take an exclusive lock.

> [!question]- Why must condition_variable::wait use a predicate?
> Wakeups can be spurious, and another thread may consume the condition before this one reacquires the lock. Re-checking a predicate in a loop (or using the predicate overload) guarantees the condition actually holds.

---
[[lld-036-thread-safety-and-synchronization|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-038-deadlock-and-prevention-techniques|Next →]]
