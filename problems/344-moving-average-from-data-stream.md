---
number: 344
title: "Moving Average from Data Stream"
difficulty: Core
topics: [Stack & Queues, Design]
tags: [dsa, stack-queues, design]
status: todo
---
# Moving Average from Data Stream

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Design a class that receives a stream of integers and returns the **average of the last `size` values** (or of all values so far, if fewer than `size` have arrived).
> - `MovingAverage(size)`: set the window size.
> - `next(val)`: add `val` to the stream and return the current moving average.

## Examples

> [!example] Example 1
> **Input:** `MovingAverage(3)`; `next(1)`, `next(10)`, `next(3)`, `next(5)`
> **Output:** `1.0, 5.5, 4.66667, 6.0`
> **Explanation:** The last call averages `10, 3, 5`; the `1` has left the window.

> [!example] Example 2
> **Input:** `MovingAverage(1)`; `next(4)`, `next(-2)`
> **Output:** `4.0, -2.0`
> **Explanation:** A window of one is just the latest value.

> [!example] Example 3
> **Input:** `MovingAverage(5)`; `next(2)`, `next(4)`
> **Output:** `2.0, 3.0`
> **Explanation:** Fewer values than the window: average everything seen.

## Constraints

- `1 <= size <= 1000`
- `-10^5 <= val <= 10^5`
- At most `10^4` calls to `next`.

## Hints

> [!tip]- Hint 1
> Recomputing the sum of the window on every call is O(size). What changes between two calls?

> [!tip]- Hint 2
> Keep the window in a **queue** with a **running sum**: add the new value, and if the queue grows past `size`, pop the oldest value and subtract it.

## Brute Force

> [!note]- Pseudo Code
> ```
> values = []
> next(val):
>     values.append(val)
>     take the last min(size, len(values)) values, sum them, divide
> ```

> [!info] Complexity
> **Time:** `O(size) per call` · **Space:** `O(total calls)`

> [!warning]- C++ Code
> ```cpp
> class MovingAverage {
>     int size;
>     vector<int> values;
> public:
>     MovingAverage(int size) : size(size) {}
>     double next(int val) {
>         values.push_back(val);
>         int k = min(size, (int)values.size());
>         long long sum = 0;
>         for (int i = (int)values.size() - k; i < (int)values.size(); i++) sum += values[i];  // re-sum every time
>         return (double)sum / k;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> queue = empty, sum = 0
> next(val):
>     queue.push(val), sum += val
>     if queue.size > size: sum -= queue.pop_front()
>     return sum / queue.size
> ```

> [!info] Complexity
> **Time:** `O(1) per call` · **Space:** `O(size)`

> [!success]- C++ Code
> ```cpp
> class MovingAverage {
>     int size;
>     queue<int> window;
>     long long sum = 0;
> public:
>     MovingAverage(int size) : size(size) {}
>     double next(int val) {
>         window.push(val);
>         sum += val;
>         if ((int)window.size() > size) { sum -= window.front(); window.pop(); }  // drop the oldest
>         return (double)sum / window.size();
>     }
> };
> ```

---
[[343-minimum-cost-to-cut-the-stick|← Prev]] · [[00-index|All Problems]] · [[345-one-edit-distance|Next →]]
