---
number: 158
title: "Implement Max Heap"
difficulty: Core
topics: [Heaps, Design]
tags: [dsa, heaps, design]
status: todo
---
# Implement Max Heap

<span class="badge core">Core</span> <span class="badge topic">Heaps</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Implement a **max-heap** of integers from scratch (no `priority_queue`) with these operations:
> - `insert(x)`: add `x`.
> - `getMax()`: return the largest element.
> - `extractMax()`: remove and return the largest element.
> - `heapSize()`: number of elements.
> - `isEmpty()`: whether the heap is empty.
>
> `getMax` and `extractMax` are only called on a non-empty heap.

## Examples

> [!example] Example 1
> **Input:** `insert(4)`, `insert(10)`, `insert(3)`, `getMax()`, `extractMax()`, `getMax()`
> **Output:** `10, 10, 4`

> [!example] Example 2
> **Input:** `insert(5)`, `insert(5)`, `extractMax()`, `heapSize()`
> **Output:** `5, 1`
> **Explanation:** Duplicates are kept.

> [!example] Example 3
> **Input:** `isEmpty()` on a new heap
> **Output:** `true`

## Constraints

- `-10^9 <= x <= 10^9`
- At most `10^5` operations.

## Hints

> [!tip]- Hint 1
> An unsorted array makes `insert` O(1) but `getMax` and `extractMax` O(n). A complete binary tree stored in an array can do better.

> [!tip]- Hint 2
> Store the heap in an array where node `i` has children `2i+1` and `2i+2`. After inserting at the end, **sift up**; after moving the last element to the root, **sift down**.

## Brute Force

> [!note]- Pseudo Code
> ```
> data = unsorted list
> insert(x):    data.append(x)
> getMax():     return max(data)
> extractMax(): find index of max, swap it with the last, pop, return it
> ```

> [!info] Complexity
> **Time:** `insert O(1), getMax / extractMax O(n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class MaxHeap {
>     vector<int> data;  // unsorted
> public:
>     void insert(int x) { data.push_back(x); }
>     int getMax() { return *max_element(data.begin(), data.end()); }  // full scan
>     int extractMax() {
>         auto it = max_element(data.begin(), data.end());
>         int best = *it;
>         swap(*it, data.back());
>         data.pop_back();
>         return best;
>     }
>     int heapSize() { return data.size(); }
>     bool isEmpty() { return data.empty(); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> heap = array; children of i are 2i+1 and 2i+2, parent is (i-1)/2
> insert(x):   append x; while x > parent: swap upward
> extractMax(): top = heap[0]; heap[0] = last; pop last
>               sift down: swap with the larger child while it is bigger
> getMax():    heap[0]
> ```

> [!info] Complexity
> **Time:** `insert / extractMax O(log n), getMax O(1)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class MaxHeap {
>     vector<int> h;
>     void siftUp(int i) {
>         while (i > 0 && h[(i - 1) / 2] < h[i]) {
>             swap(h[i], h[(i - 1) / 2]);
>             i = (i - 1) / 2;
>         }
>     }
>     void siftDown(int i) {
>         int n = h.size();
>         while (true) {
>             int big = i, l = 2 * i + 1, r = 2 * i + 2;
>             if (l < n && h[l] > h[big]) big = l;
>             if (r < n && h[r] > h[big]) big = r;
>             if (big == i) return;
>             swap(h[i], h[big]);
>             i = big;
>         }
>     }
> public:
>     void insert(int x) { h.push_back(x); siftUp(h.size() - 1); }
>     int getMax() { return h[0]; }
>     int extractMax() {
>         int top = h[0];
>         h[0] = h.back();  // move the last leaf to the root, then repair downward
>         h.pop_back();
>         if (!h.empty()) siftDown(0);
>         return top;
>     }
>     int heapSize() { return h.size(); }
>     bool isEmpty() { return h.empty(); }
> };
> ```

---
[[157-find-middle-of-linked-list|← Prev]] · [[00-index|All Problems]] · [[159-best-time-to-buy-and-sell-stock-iii|Next →]]
