---
number: 299
title: "Fibonacci Number"
difficulty: Core
topics: [Recursion & Backtracking, Dynamic Programming]
tags: [dsa, recursion-backtracking, dynamic-programming]
status: todo
---
# Fibonacci Number

<span class="badge core">Core</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> The Fibonacci numbers are `F(0) = 0`, `F(1) = 1`, and `F(n) = F(n − 1) + F(n − 2)` for `n > 1`. Given `n`, return `F(n)`.

## Examples

> [!example] Example 1
> **Input:** `n = 2`
> **Output:** `1`
> **Explanation:** `F(2) = F(1) + F(0) = 1 + 0`.

> [!example] Example 2
> **Input:** `n = 4`
> **Output:** `3`
> **Explanation:** `0, 1, 1, 2, 3`.

> [!example] Example 3
> **Input:** `n = 0`
> **Output:** `0`
> **Explanation:** Base case.

## Constraints

- `0 <= n <= 30`

## Hints

> [!tip]- Hint 1
> The definition is already a recursion, but it recomputes the same values exponentially many times.

> [!tip]- Hint 2
> Each value only needs the previous two, so build up from `F(0)` and `F(1)` keeping two variables.

## Brute Force

> [!note]- Pseudo Code
> ```
> fib(n):
>     if n <= 1: return n
>     return fib(n - 1) + fib(n - 2)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int fib(int n) {
>         if (n <= 1) return n;
>         return fib(n - 1) + fib(n - 2);  // recomputes subproblems
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if n <= 1: return n
> a = 0, b = 1
> repeat n - 1 times:
>     a, b = b, a + b
> return b
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int fib(int n) {
>         if (n <= 1) return n;
>         int a = 0, b = 1;  // F(i-1), F(i)
>         for (int i = 2; i <= n; i++) {
>             int c = a + b;
>             a = b;
>             b = c;
>         }
>         return b;
>     }
> };
> ```

---
[[298-design-tic-tac-toe|← Prev]] · [[00-index|All Problems]] · [[300-next-greater-element-2|Next →]]
