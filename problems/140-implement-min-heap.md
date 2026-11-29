---
number: 140
title: "Implement Min Heap"
difficulty: Core
topics: [Heaps, Design]
tags: [dsa, heaps, design]
status: todo
---
# Implement Min Heap

<span class="badge core">Core</span> <span class="badge topic">Heaps</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Implement a `MinHeap` of integers that supports:
> - `push(x)`: insert `x`.
> - `pop()`: remove the smallest element.
> - `top()`: return the smallest element without removing it.
> - `size()`: return the number of elements.
>
> `pop` and `top` are only called on a non-empty heap. Don't use `std::priority_queue`.

## Examples

> [!example] Example 1
> **Input:** `push(5)`, `push(3)`, `push(8)`, `top()`, `pop()`, `top()`
> **Output:** `3, 5`
> **Explanation:** After removing 3, the smallest is 5.

> [!example] Example 2
> **Input:** `push(2)`, `push(2)`, `pop()`, `top()`, `size()`
> **Output:** `2, 1`
> **Explanation:** Duplicates are kept.

> [!example] Example 3
> **Input:** `push(-1)`, `top()`, `pop()`, `size()`
> **Output:** `-1, 0`
> **Explanation:** Back to empty.

## Constraints

- `-10^9 <= x <= 10^9`
- At most `10^5` operations.

## Hints

> [!tip]- Hint 1
> An unsorted array gives O(1) `push`, but `top` and `pop` then scan everything for the minimum.

> [!tip]- Hint 2
> Store a **complete binary tree in an array**: children of `i` are `2i+1` and `2i+2`. `push` appends and **sifts up**; `pop` moves the last element to the root and **sifts down**.

## Brute Force

> [!note]- Pseudo Code
> ```
> data = []
> push(x): append x
> top():   return min(data)                 // O(n) scan
> pop():   find the index of the minimum, swap it with the last element, remove last
> size():  return data.size
> ```

> [!info] Complexity
> **Time:** `push O(1), top/pop O(n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class MinHeap {
>     vector<int> data;
>     int minIndex() { return min_element(data.begin(), data.end()) - data.begin(); }  // linear scan
> public:
>     void push(int x) { data.push_back(x); }
>     int top() { return data[minIndex()]; }
>     void pop() { swap(data[minIndex()], data.back()); data.pop_back(); }
>     int size() { return data.size(); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> push(x): a.append(x); i = last
>     while i > 0 and a[parent(i)] > a[i]: swap; i = parent(i)        // sift up
> pop():   a[0] = a.last; remove last; i = 0
>     while a child is smaller: swap with the smaller child; move down  // sift down
> top():   return a[0]
> ```

> [!info] Complexity
> **Time:** `push/pop O(log n), top O(1)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class MinHeap {
>     vector<int> a;
> public:
>     void push(int x) {
>         a.push_back(x);
>         int i = a.size() - 1;
>         while (i > 0 && a[(i - 1) / 2] > a[i]) {  // sift up
>             swap(a[(i - 1) / 2], a[i]);
>             i = (i - 1) / 2;
>         }
>     }
>     int top() { return a[0]; }
>     void pop() {
>         a[0] = a.back();
>         a.pop_back();
>         int i = 0, n = a.size();
>         while (true) {                            // sift down
>             int l = 2 * i + 1, r = 2 * i + 2, m = i;
>             if (l < n && a[l] < a[m]) m = l;
>             if (r < n && a[r] < a[m]) m = r;
>             if (m == i) break;
>             swap(a[i], a[m]);
>             i = m;
>         }
>     }
>     int size() { return a.size(); }
> };
> ```

---
[[139-aggressive-cows|← Prev]] · [[00-index|All Problems]] · [[141-rabin-karp-algorithm|Next →]]
