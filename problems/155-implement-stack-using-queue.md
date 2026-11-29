---
number: 155
title: "Implement Stack using Queue"
difficulty: Core
topics: [Stack & Queues, Design]
tags: [dsa, stack-queues, design]
status: todo
---
# Implement Stack using Queue

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Implement a **LIFO stack** using only standard **queue** operations (push to back, pop from front, front, size, empty):
> - `push(x)`, `pop()` (removes and returns the top), `top()`, `empty()`.
> - You may assume `pop` and `top` are only called on a non-empty stack.

## Examples

> [!example] Example 1
> **Input:** `push(1)`, `push(2)`, `top()`, `pop()`, `empty()`
> **Output:** `2, 2, false`

> [!example] Example 2
> **Input:** `push(1)`, `pop()`, `empty()`
> **Output:** `1, true`

> [!example] Example 3
> **Input:** `push(3)`, `push(4)`, `push(5)`, `pop()`, `top()`
> **Output:** `5, 4`

## Constraints

- `1 <= x <= 9`
- At most 100 calls.

## Hints

> [!tip]- Hint 1
> With two queues, push into one queue; to pop, move all but the last element to the other queue. Pop then costs O(n).

> [!tip]- Hint 2
> With a single queue, after pushing `x`, rotate the queue `size - 1` times (pop front, push back) so `x` ends up at the front. Now `pop` and `top` are O(1).

## Brute Force

> [!note]- Pseudo Code
> ```
> q1, q2 = queues
> push(x): q1.push(x)
> pop():   move all but the last element of q1 into q2
>          v = q1.front; q1.pop(); swap(q1, q2); return v
> top():   v = pop(); q1.push(v); return v
> ```

> [!info] Complexity
> **Time:** `push O(1), pop/top O(n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class MyStack {
>     queue<int> q1, q2;
> public:
>     void push(int x) { q1.push(x); }
>     int pop() {
>         while (q1.size() > 1) { q2.push(q1.front()); q1.pop(); }  // move everything except the newest
>         int v = q1.front(); q1.pop();
>         swap(q1, q2);
>         return v;
>     }
>     int top() {
>         int v = pop();
>         q1.push(v);  // put it back as the newest
>         return v;
>     }
>     bool empty() { return q1.empty(); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> q = queue
> push(x): q.push(x); repeat q.size - 1 times: q.push(q.front); q.pop()
> pop():   v = q.front; q.pop(); return v
> top():   q.front
> ```

> [!info] Complexity
> **Time:** `push O(n), pop/top O(1)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class MyStack {
>     queue<int> q;
> public:
>     void push(int x) {
>         q.push(x);
>         for (size_t i = 1; i < q.size(); i++) { q.push(q.front()); q.pop(); }  // rotate x to the front
>     }
>     int pop() { int v = q.front(); q.pop(); return v; }
>     int top() { return q.front(); }
>     bool empty() { return q.empty(); }
> };
> ```

---
[[154-book-allocation-problem|← Prev]] · [[00-index|All Problems]] · [[156-z-function|Next →]]
