---
number: 231
title: "Find Median in a Stream"
difficulty: Pro
topics: [Heaps, Design]
tags: [dsa, heaps, design]
status: todo
---
# Find Median in a Stream

<span class="badge pro">Pro</span> <span class="badge topic">Heaps</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Numbers arrive one at a time. Design a `MedianFinder` with:
> - `addNum(num)`: add `num` to the data seen so far.
> - `findMedian()`: return the median of all numbers added so far. With an even count, the median is the average of the two middle values.

## Examples

> [!example] Example 1
> **Input:** `addNum(1)`, `addNum(2)`, `findMedian()`, `addNum(3)`, `findMedian()`
> **Output:** `1.5, 2.0`
> **Explanation:** After 1 and 2 the middle values are 1 and 2; after adding 3 the middle value is 2.

> [!example] Example 2
> **Input:** `addNum(-1)`, `addNum(-2)`, `addNum(-3)`, `findMedian()`
> **Output:** `-2.0`
> **Explanation:** Sorted: `-3, -2, -1`.

> [!example] Example 3
> **Input:** `addNum(5)`, `findMedian()`
> **Output:** `5.0`
> **Explanation:** A single number is its own median.

## Constraints

- `-10^5 <= num <= 10^5`
- `findMedian` is only called after at least one `addNum`.
- At most `5 * 10^4` calls in total.

## Hints

> [!tip]- Hint 1
> If you kept all numbers sorted, the median would just be the middle element(s). The cost is in keeping them sorted.

> [!tip]- Hint 2
> Split the numbers into a **max-heap** for the smaller half and a **min-heap** for the larger half, keeping their sizes within one. The median is on the heap tops.

## Brute Force

> [!note]- Pseudo Code
> ```
> sorted = empty list
> addNum(x): insert x at its sorted position (binary search, then shift)
> findMedian():
>     k = sorted.size
>     if k is odd: return sorted[k / 2]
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
>     high.push(low.pop())               // largest of the low half moves up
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
>     priority_queue<int> low;                              // max-heap: smaller half
>     priority_queue<int, vector<int>, greater<int>> high;  // min-heap: larger half
> public:
>     void addNum(int num) {
>         low.push(num);
>         high.push(low.top()); low.pop();
>         if (high.size() > low.size()) { low.push(high.top()); high.pop(); }
>     }
>     double findMedian() {
>         if (low.size() > high.size()) return low.top();
>         return (low.top() + (double)high.top()) / 2.0;
>     }
> };
> ```

---
[[230-bst-iterator|← Prev]] · [[00-index|All Problems]] · [[232-surrounded-regions|Next →]]
