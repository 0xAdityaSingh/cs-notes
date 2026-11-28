---
course: Low-Level Design
module: 7
module_name: "Multithreading and Concurrency"
order: 34
title: "Creating and Managing Threads"
difficulty: Core
tags: [lld, lld-module-7]
status: todo
---
# Creating and Managing Threads

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 7: Multithreading and Concurrency</span>

> [!abstract] Concept
> In C++ a thread is created with **`std::thread`**, which starts running a callable immediately. Every `std::thread` must be either **joined** (wait for it to finish) or **detached** (let it run independently) before it is destroyed, otherwise the program calls `std::terminate`. For returning results, **`std::async`** and **`std::future`** are usually simpler than raw threads.

## Key Points

- `std::thread t(f, args...)` starts `f(args...)` on a new thread; arguments are **copied** unless wrapped in `std::ref`.
- `t.join()` blocks until the thread finishes; `t.detach()` releases it (dangerous if it uses stack data that goes out of scope).
- A joinable `std::thread` destroyed without join/detach calls **`std::terminate`**. C++20's `std::jthread` joins automatically.
- `std::async(std::launch::async, f)` returns a `std::future<T>`; `future.get()` waits and returns the result (or rethrows the exception).
- `std::this_thread::sleep_for`, `std::this_thread::get_id()` and `std::thread::hardware_concurrency()` are handy utilities.
- Don't create one thread per request in a server; reuse threads with a **thread pool**.

## Example

```cpp
#include <future>
#include <iostream>
#include <thread>
#include <vector>
#include <numeric>

long long partialSum(const std::vector<int>& v, size_t lo, size_t hi) {
    return std::accumulate(v.begin() + lo, v.begin() + hi, 0LL);
}

int main() {
    std::vector<int> data(1000);
    std::iota(data.begin(), data.end(), 1);          // 1..1000

    // Raw thread: result written through a reference
    long long firstHalf = 0;
    std::thread t([&] { firstHalf = partialSum(data, 0, 500); });

    // std::async: result returned through a future
    std::future<long long> secondHalf =
        std::async(std::launch::async, partialSum, std::cref(data), 500, 1000);

    t.join();                                        // must join before reading firstHalf
    long long total = firstHalf + secondHalf.get();
    std::cout << "sum = " << total << "\n";          // 500500
    return total == 500500 ? 0 : 1;
}
```

## Interview Questions

> [!question]- What happens if a std::thread is destroyed while still joinable?
> The destructor calls std::terminate, crashing the program. You must call join() or detach() first, or use C++20's std::jthread, which joins in its destructor.

> [!question]- join() vs detach()?
> join() blocks the caller until the thread finishes and is the safe default. detach() lets the thread run on its own; it's risky because the thread may outlive data it references, and you can no longer wait for it.

> [!question]- When would you use std::async instead of std::thread?
> When you want a result or an exception back from the task. std::async returns a future, so you call get() instead of sharing a variable and joining manually.

---
[[lld-033-multithreading-and-concurrency|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-035-thread-pools-and-executors|Next →]]
