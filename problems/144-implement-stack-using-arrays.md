---
number: 144
title: "Implement Stack using Arrays"
difficulty: Core
topics: [Stack & Queues, Design]
tags: [dsa, stack-queues, design]
status: todo
---
# Implement Stack using Arrays

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Implement a **stack** backed by an array, with:
> - `push(x)`: add `x` on top.
> - `pop()`: remove and return the top element, or `-1` if the stack is empty.
> - `top()`: return the top element without removing it, or `-1` if empty.
> - `isEmpty()`: return whether the stack is empty.

## Examples

> [!example] Example 1
> **Input:** `push(1)`, `push(2)`, `top()`, `pop()`, `top()`, `isEmpty()`
> **Output:** `2, 2, 1, false`

> [!example] Example 2
> **Input:** `pop()` on an empty stack
> **Output:** `-1`
> **Explanation:** Underflow returns -1 instead of crashing.

> [!example] Example 3
> **Input:** `push(5)`, `pop()`, `isEmpty()`
> **Output:** `5, true`

## Constraints

- `-10^9 <= x <= 10^9`
- At most `10^5` operations.

## Hints

> [!tip]- Hint 1
> If the top of the stack is at index 0, every push and pop shifts the whole array.

> [!tip]- Hint 2
> Keep the top at the **end** of the array and track it with an index (or the array size). Push and pop then touch one slot.

## Brute Force

> [!note]- Pseudo Code
> ```
> arr = []                     // top lives at arr[0]
> push(x): insert x at index 0 (shift everything right)
> pop():   if empty: return -1; v = arr[0]; erase index 0 (shift left); return v
> top():   empty ? -1 : arr[0]
> ```

> [!info] Complexity
> **Time:** `push/pop O(n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class ArrayStack {
>     vector<int> arr;  // top at index 0
> public:
>     void push(int x) { arr.insert(arr.begin(), x); }  // shifts every element
>     int pop() {
>         if (arr.empty()) return -1;
>         int v = arr.front();
>         arr.erase(arr.begin());
>         return v;
>     }
>     int top() { return arr.empty() ? -1 : arr.front(); }
>     bool isEmpty() { return arr.empty(); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> arr = [], topIndex = -1      // top lives at the end
> push(x): topIndex += 1; arr[topIndex] = x
> pop():   if topIndex == -1: return -1; return arr[topIndex--]
> top():   topIndex == -1 ? -1 : arr[topIndex]
> ```

> [!info] Complexity
> **Time:** `O(1) per operation (amortised)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class ArrayStack {
>     vector<int> arr;
>     int topIndex = -1;
> public:
>     void push(int x) {
>         if (++topIndex == (int)arr.size()) arr.push_back(x);  // grow when full
>         else arr[topIndex] = x;
>     }
>     int pop() { return topIndex == -1 ? -1 : arr[topIndex--]; }
>     int top() { return topIndex == -1 ? -1 : arr[topIndex]; }
>     bool isEmpty() { return topIndex == -1; }
> };
> ```

---
[[143-bridges-in-graph|← Prev]] · [[00-index|All Problems]] · [[145-number-of-distinct-substrings-in-a-string|Next →]]
