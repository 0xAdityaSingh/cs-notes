---
number: 68
title: "Implement Queue using Stacks"
difficulty: Core
topics: [Stack & Queues, Design]
tags: [dsa, stack-queues, design]
status: todo
---
# Implement Queue using Stacks

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Implement a first-in-first-out **queue** using only **two stacks**. Support:
> - `push(x)`: add `x` to the back.
> - `pop()`: remove and return the front element.
> - `peek()`: return the front element.
> - `empty()`: return whether the queue is empty.
>
> Only standard stack operations (push to top, pop/peek top, size, empty) are allowed.

## Examples

> [!example] Example 1
> **Input:** `push(1)`, `push(2)`, `peek()`, `pop()`, `empty()`
> **Output:** `1, 1, false`

> [!example] Example 2
> **Input:** `push(5)`, `pop()`, `empty()`
> **Output:** `5, true`

> [!example] Example 3
> **Input:** `push(1)`, `push(2)`, `pop()`, `push(3)`, `pop()`, `pop()`
> **Output:** `1, 2, 3`
> **Explanation:** Pushes after a pop still come out in arrival order.

## Constraints

- `1 <= x <= 9`
- At most `100` calls.
- `pop` and `peek` are only called on a non-empty queue.

## Hints

> [!tip]- Hint 1
> A stack reverses order. Reversing twice gives the original order back.

> [!tip]- Hint 2
> Keep an `in` stack for pushes and an `out` stack for pops. Only when `out` is empty, pour all of `in` into it. Each element moves at most twice, so operations are **amortized O(1)**.

## Brute Force

> [!note]- Pseudo Code
> ```
> st = stack (top = back of queue)
> push(x):
>     move everything from st to tmp
>     st.push(x)
>     move everything back from tmp to st   // now x is at the bottom... front stays on top
> pop():  return st.pop()
> peek(): return st.top
> ```

> [!info] Complexity
> **Time:** `push O(n), pop/peek O(1)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class MyQueue {
>     stack<int> st, tmp;  // st.top() is always the front of the queue
> public:
>     void push(int x) {
>         while (!st.empty()) { tmp.push(st.top()); st.pop(); }
>         st.push(x);                                          // x goes to the bottom
>         while (!tmp.empty()) { st.push(tmp.top()); tmp.pop(); }
>     }
>     int pop() { int x = st.top(); st.pop(); return x; }
>     int peek() { return st.top(); }
>     bool empty() { return st.empty(); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> in, out = two stacks
> push(x): in.push(x)
> shift(): if out is empty: move everything from in to out
> pop():   shift(); return out.pop()
> peek():  shift(); return out.top
> empty(): return in and out both empty
> ```

> [!info] Complexity
> **Time:** `amortized O(1) per operation` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class MyQueue {
>     stack<int> in, out;
>     void shift() {
>         if (out.empty())
>             while (!in.empty()) { out.push(in.top()); in.pop(); }  // reverse once
>     }
> public:
>     void push(int x) { in.push(x); }
>     int pop() { shift(); int x = out.top(); out.pop(); return x; }
>     int peek() { shift(); return out.top(); }
>     bool empty() { return in.empty() && out.empty(); }
> };
> ```

---
[[067-minimum-window-substring|← Prev]] · [[00-index|All Problems]] · [[069-serialize-and-de-serialize-bt|Next →]]
