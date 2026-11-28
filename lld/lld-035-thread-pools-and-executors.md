---
course: Low-Level Design
module: 7
module_name: "Multithreading and Concurrency"
order: 35
title: "Thread Pools and Executors"
difficulty: Core
tags: [lld, lld-module-7]
status: todo
---
# Thread Pools and Executors

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 7: Multithreading and Concurrency</span>

> [!abstract] Concept
> A **thread pool** keeps a fixed set of worker threads alive and feeds them tasks from a **queue**. Callers **submit** work and get a `std::future` back instead of creating a thread per task. This bounds resource use, avoids thread-creation cost, and is the C++ equivalent of Java's `ExecutorService`. The OS-level idea is in [[os-034-thread-pools|Thread Pools (OS)]].

## Key Points

- Parts: a **task queue**, a **mutex + condition variable** guarding it, **N worker threads**, and a **stop flag**.
- Workers loop: wait for a task (or stop), pop it, run it **outside the lock**.
- `submit()` wraps the callable in a `std::packaged_task` so the caller gets a `std::future` with the result or exception.
- Shutdown: set `stop`, `notify_all`, then **join** every worker; usually let queued tasks drain first.
- Pool size: about `hardware_concurrency()` for CPU-bound work, larger for I/O-bound work.
- Pitfall: a task that blocks waiting on another task in the **same** small pool can deadlock the pool.

## Example

```mermaid
flowchart LR
    C[Callers: submit task] --> Q[(Task queue + mutex + condition variable)]
    Q --> W1[Worker 1]
    Q --> W2[Worker 2]
    Q --> W3[Worker 3]
    W1 --> F[std::future results back to callers]
    W2 --> F
    W3 --> F
```

```cpp
#include <condition_variable>
#include <functional>
#include <future>
#include <iostream>
#include <memory>
#include <mutex>
#include <queue>
#include <thread>
#include <vector>

class ThreadPool {
public:
    explicit ThreadPool(size_t n) {
        for (size_t i = 0; i < n; ++i)
            workers.emplace_back([this] { workerLoop(); });
    }

    template <class F>
    auto submit(F f) -> std::future<decltype(f())> {
        using R = decltype(f());
        auto task = std::make_shared<std::packaged_task<R()>>(std::move(f));
        std::future<R> fut = task->get_future();
        {
            std::lock_guard<std::mutex> lock(m);
            tasks.push([task] { (*task)(); });
        }
        cv.notify_one();
        return fut;
    }

    ~ThreadPool() {
        {
            std::lock_guard<std::mutex> lock(m);
            stop = true;
        }
        cv.notify_all();
        for (auto& w : workers) w.join();          // queued tasks drain first
    }

private:
    void workerLoop() {
        while (true) {
            std::function<void()> task;
            {
                std::unique_lock<std::mutex> lock(m);
                cv.wait(lock, [this] { return stop || !tasks.empty(); });
                if (stop && tasks.empty()) return;
                task = std::move(tasks.front());
                tasks.pop();
            }
            task();                                // run outside the lock
        }
    }

    std::vector<std::thread> workers;
    std::queue<std::function<void()>> tasks;
    std::mutex m;
    std::condition_variable cv;
    bool stop = false;
};

int main() {
    ThreadPool pool(4);
    std::vector<std::future<int>> results;
    for (int i = 1; i <= 8; ++i)
        results.push_back(pool.submit([i] { return i * i; }));

    int sum = 0;
    for (auto& r : results) sum += r.get();
    std::cout << "sum of squares 1..8 = " << sum << "\n";   // 204
    return sum == 204 ? 0 : 1;
}
```

## Interview Questions

> [!question]- Why use a thread pool instead of a thread per task?
> Creating and destroying threads is expensive, and unbounded threads can exhaust memory and thrash the scheduler. A pool reuses a fixed number of threads and queues the excess work.

> [!question]- Why does the worker run the task outside the lock?
> Holding the queue mutex while running a task would serialise all workers and block submitters. The lock only protects the queue, so it's released before the task executes.

> [!question]- How does submit() return a result to the caller?
> It wraps the callable in a std::packaged_task, keeps its std::future, and pushes a small lambda that invokes the task. When a worker runs it, the result (or exception) is stored in the shared state and the caller's future.get() returns it.

---
[[lld-034-creating-and-managing-threads|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-036-thread-safety-and-synchronization|Next →]]
