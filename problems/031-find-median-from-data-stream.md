---
number: 31
title: "Find Median from Data Stream"
difficulty: Pro
topics: [Heaps, Design]
tags: [dsa, heaps, design]
status: todo
---
# Find Median from Data Stream

<span class="badge pro">Pro</span> <span class="badge topic">Heaps</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Design a `MedianFinder` that receives numbers one at a time:
> - `addNum(num)`: add `num` to the data structure.
> - `findMedian()`: return the median of all numbers added so far. With an even count, it's the average of the two middle values.

## Examples

> [!example] Example 1
> **Input:** `addNum(1)`, `addNum(2)`, `findMedian()`, `addNum(3)`, `findMedian()`
> **Output:** `1.5, 2.0`

> [!example] Example 2
> **Input:** `addNum(5)`, `findMedian()`
> **Output:** `5.0`

> [!example] Example 3
> **Input:** `addNum(-1)`, `addNum(-2)`, `addNum(-3)`, `findMedian()`
> **Output:** `-2.0`

## Constraints

- `-10^5 <= num <= 10^5`
- `findMedian` is called only after at least one `addNum`.
- At most `5 * 10^4` calls.

## Hints

> [!tip]- Hint 1
> Keeping a sorted list makes `findMedian` O(1), but each insert shifts elements: O(n).

> [!tip]- Hint 2
> Split the numbers into a **max-heap** (smaller half) and a **min-heap** (larger half), keeping their sizes within one. The median sits on the heap tops.

## Brute Force

> [!note]- Pseudo Code
> ```
> sorted = empty list
> addNum(x): insert x at its sorted position (binary search + shift)
> findMedian():
>     k = sorted.size
>     if k odd: return sorted[k / 2]
>     return (sorted[k/2 - 1] + sorted[k/2]) / 2
> ```

> [!info] Complexity
> **Time:** `addNum O(n), findMedian O(1)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class MedianFinder {
>     vector<int> sorted;
> public:
>     void addNum(int num) {
>         sorted.insert(upper_bound(sorted.begin(), sorted.end(), num), num);  // O(n) shift
>     }
>     double findMedian() {
>         int k = sorted.size();
>         return k % 2 ? sorted[k / 2] : (sorted[k / 2 - 1] + sorted[k / 2]) / 2.0;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> low  = max-heap (smaller half)
> high = min-heap (larger half)
> addNum(x):
>     low.push(x)
>     high.push(low.pop())          // keep every low <= every high
>     if high.size > low.size: low.push(high.pop())
> findMedian():
>     if low.size > high.size: return low.top
>     return (low.top + high.top) / 2
> ```

> [!info] Complexity
> **Time:** `addNum O(log n), findMedian O(1)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class MedianFinder {
>     priority_queue<int> low;                             // max-heap: smaller half
>     priority_queue<int, vector<int>, greater<int>> high; // min-heap: larger half
> public:
>     void addNum(int num) {
>         low.push(num);
>         high.push(low.top()); low.pop();  // move the largest of low across
>         if (high.size() > low.size()) { low.push(high.top()); high.pop(); }
>     }
>     double findMedian() {
>         if (low.size() > high.size()) return low.top();
>         return (low.top() + (double)high.top()) / 2.0;
>     }
> };
> ```

---
[[030-longest-palindromic-substring|← Prev]] · [[00-index|All Problems]] · [[032-inorder-traversal|Next →]]
