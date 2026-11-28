---
course: Low-Level Design
module: 7
module_name: "Multithreading and Concurrency"
order: 39
title: "Producer Consumer Problem"
difficulty: Core
tags: [lld, lld-module-7]
status: todo
---
# Producer Consumer Problem

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 7: Multithreading and Concurrency</span>

> [!abstract] Concept
> The **producer-consumer** pattern decouples code that **creates** work from code that **processes** it through a **bounded blocking queue**. Producers block when the queue is full (back-pressure) and consumers block when it's empty. It's the backbone of thread pools, logging pipelines and message brokers. The semaphore-based OS version is in [[os-049-producer-consumer-problem|Producer-Consumer (OS)]].

## Key Points

- A **bounded** queue gives **back-pressure**: fast producers slow down instead of exhausting memory.
- Implement with one `std::mutex` and two condition variables: `notFull` and `notEmpty`.
- Always wait with a predicate (`while` loop) to survive spurious wakeups.
- **Shutdown:** a `close()` flag (or a poison-pill item) wakes consumers so they can exit once the queue drains.
- Notify after changing state; notifying outside the lock is fine and slightly faster.
- Many producers and many consumers work with the same queue.

## Example

```cpp
#include <condition_variable>
#include <iostream>
#include <mutex>
#include <optional>
#include <queue>
#include <thread>
#include <vector>

template <class T>
class BoundedQueue {
public:
    explicit BoundedQueue(size_t cap) : capacity(cap) {}

    bool push(T item) {
        std::unique_lock<std::mutex> lock(m);
        notFull.wait(lock, [this] { return q.size() < capacity || closed; });
        if (closed) return false;
        q.push(std::move(item));
        notEmpty.notify_one();
        return true;
    }

    std::optional<T> pop() {                      // empty optional = closed and drained
        std::unique_lock<std::mutex> lock(m);
        notEmpty.wait(lock, [this] { return !q.empty() || closed; });
        if (q.empty()) return std::nullopt;
        T item = std::move(q.front());
        q.pop();
        notFull.notify_one();
        return item;
    }

    void close() {
        { std::lock_guard<std::mutex> lock(m); closed = true; }
        notEmpty.notify_all();
        notFull.notify_all();
    }

private:
    std::queue<T> q;
    size_t capacity;
    bool closed = false;
    std::mutex m;
    std::condition_variable notFull, notEmpty;
};

int main() {
    BoundedQueue<int> queue(5);
    long long consumed = 0;
    std::mutex sumMutex;

    std::vector<std::thread> producers, consumers;
    for (int p = 0; p < 2; ++p)
        producers.emplace_back([&, p] { for (int i = 1; i <= 100; ++i) queue.push(p * 100 + i); });
    for (int c = 0; c < 3; ++c)
        consumers.emplace_back([&] {
            while (auto item = queue.pop()) {
                std::lock_guard<std::mutex> lock(sumMutex);
                consumed += *item;
            }
        });

    for (auto& t : producers) t.join();
    queue.close();                                // let consumers finish
    for (auto& t : consumers) t.join();
    std::cout << "sum = " << consumed << "\n";   // 1..200 = 20100
    return consumed == 20100 ? 0 : 1;
}
```

## Interview Questions

> [!question]- Why use a bounded queue rather than an unbounded one?
> A bounded queue applies back-pressure: when consumers fall behind, producers block instead of filling memory until the process crashes.

> [!question]- Why two condition variables?
> Producers wait for 'not full' and consumers wait for 'not empty'. Separate condition variables wake only the threads that can make progress, instead of waking everyone.

> [!question]- How do consumers know when to stop?
> The queue is closed (or a poison-pill item is enqueued). pop() then returns 'empty' once the remaining items are drained, so consumer loops exit cleanly.

---
[[lld-038-deadlock-and-prevention-techniques|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-040-dependency-injection|Next →]]
