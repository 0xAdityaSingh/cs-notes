---
number: 147
title: "Implement Queue using Arrays"
difficulty: Core
topics: [Stack & Queues, Design]
tags: [dsa, stack-queues, design]
status: todo
---
# Implement Queue using Arrays

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Implement a **queue** of fixed capacity `k`, backed by an array, with:
> - `push(x)`: add `x` at the rear; return `false` if the queue is full, else `true`.
> - `pop()`: remove and return the front element, or `-1` if empty.
> - `front()`: return the front element, or `-1` if empty.
> - `isEmpty()`: return whether the queue is empty.

## Examples

> [!example] Example 1
> **Input:** capacity 3: `push(5)`, `push(10)`, `front()`, `pop()`, `front()`, `isEmpty()`
> **Output:** `true, true, 5, 5, 10, false`

> [!example] Example 2
> **Input:** capacity 2: `push(1)`, `push(2)`, `push(3)`
> **Output:** `true, true, false`
> **Explanation:** The third push doesn't fit.

> [!example] Example 3
> **Input:** `pop()` on an empty queue
> **Output:** `-1`

## Constraints

- `1 <= k <= 10^5`
- At most `10^5` operations.

## Hints

> [!tip]- Hint 1
> If the front is always at index 0, every pop shifts the remaining elements left: O(n).

> [!tip]- Hint 2
> Use a **circular buffer**: keep `head` (front index) and `size`; the rear slot is `(head + size) % k`. Pop just advances `head`.

## Brute Force

> [!note]- Pseudo Code
> ```
> arr = []                      // front at arr[0]
> push(x): if size == k: return false; append x; return true
> pop():   if empty: return -1; v = arr[0]; shift everything left; return v
> ```

> [!info] Complexity
> **Time:** `push O(1), pop O(n)` · **Space:** `O(k)`

> [!warning]- C++ Code
> ```cpp
> class ArrayQueue {
>     vector<int> arr;
>     int cap;
> public:
>     ArrayQueue(int k) : cap(k) {}
>     bool push(int x) {
>         if ((int)arr.size() == cap) return false;
>         arr.push_back(x);
>         return true;
>     }
>     int pop() {
>         if (arr.empty()) return -1;
>         int v = arr.front();
>         arr.erase(arr.begin());  // shifts every remaining element
>         return v;
>     }
>     int front() { return arr.empty() ? -1 : arr.front(); }
>     bool isEmpty() { return arr.empty(); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> buf = array of k, head = 0, size = 0
> push(x): if size == k: return false; buf[(head + size) % k] = x; size += 1; return true
> pop():   if size == 0: return -1; v = buf[head]; head = (head + 1) % k; size -= 1; return v
> front(): size == 0 ? -1 : buf[head]
> ```

> [!info] Complexity
> **Time:** `O(1) per operation` · **Space:** `O(k)`

> [!success]- C++ Code
> ```cpp
> class ArrayQueue {
>     vector<int> buf;
>     int head = 0, size = 0;
> public:
>     ArrayQueue(int k) : buf(k) {}
>     bool push(int x) {
>         if (size == (int)buf.size()) return false;
>         buf[(head + size) % buf.size()] = x;  // rear wraps around
>         size++;
>         return true;
>     }
>     int pop() {
>         if (size == 0) return -1;
>         int v = buf[head];
>         head = (head + 1) % buf.size();
>         size--;
>         return v;
>     }
>     int front() { return size == 0 ? -1 : buf[head]; }
>     bool isEmpty() { return size == 0; }
> };
> ```

---
[[146-merge-two-sorted-arrays-without-extra-space|← Prev]] · [[00-index|All Problems]] · [[148-longest-palindromic-subsequence|Next →]]
