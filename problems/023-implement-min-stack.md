---
number: 23
title: "Implement Min Stack"
difficulty: Core
topics: [Stack & Queues, Design]
tags: [dsa, stack-queues, design]
status: todo
---
# Implement Min Stack

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Design a stack that supports these operations, each in **O(1)** time:
> - `push(val)`, `pop()`, `top()`
> - `getMin()`: return the minimum element currently in the stack.

## Examples

> [!example] Example 1
> **Input:** `push(-2)`, `push(0)`, `push(-3)`, `getMin()`, `pop()`, `top()`, `getMin()`
> **Output:** `-3, 0, -2`
> **Explanation:** After popping `-3`, the minimum goes back to `-2`.

> [!example] Example 2
> **Input:** `push(5)`, `push(5)`, `pop()`, `getMin()`
> **Output:** `5`
> **Explanation:** Duplicate minimums are handled.

> [!example] Example 3
> **Input:** `push(1)`, `push(2)`, `getMin()`, `top()`
> **Output:** `1, 2`

## Constraints

- `-2^31 <= val <= 2^31 - 1`
- `pop`, `top` and `getMin` are only called on a non-empty stack.
- At most `3 * 10^4` calls.

## Hints

> [!tip]- Hint 1
> Scanning the stack for the minimum costs O(n). The minimum only changes when you push or pop.

> [!tip]- Hint 2
> Store **pairs** `(value, minimum so far)` on the stack. The current minimum is always in the top pair.

## Brute Force

> [!note]- Pseudo Code
> ```
> stack = empty list
> push(v): append v
> pop():   remove last
> top():   return last
> getMin(): return min over the whole list
> ```

> [!info] Complexity
> **Time:** `getMin O(n), others O(1)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class MinStack {
>     vector<int> st;
> public:
>     void push(int val) { st.push_back(val); }
>     void pop() { st.pop_back(); }
>     int top() { return st.back(); }
>     int getMin() { return *min_element(st.begin(), st.end()); }  // full scan
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> stack of pairs (value, minSoFar)
> push(v):  m = stack empty ? v : min(v, stack.top.minSoFar)
>           stack.push((v, m))
> pop():    stack.pop()
> top():    return stack.top.value
> getMin(): return stack.top.minSoFar
> ```

> [!info] Complexity
> **Time:** `O(1) per operation` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class MinStack {
>     stack<pair<int, int>> st;  // {value, min of everything at or below}
> public:
>     void push(int val) {
>         int m = st.empty() ? val : min(val, st.top().second);
>         st.push({val, m});
>     }
>     void pop() { st.pop(); }
>     int top() { return st.top().first; }
>     int getMin() { return st.top().second; }
> };
> ```

---
[[022-detect-a-loop-in-ll|← Prev]] · [[00-index|All Problems]] · [[024-jump-game-i|Next →]]
