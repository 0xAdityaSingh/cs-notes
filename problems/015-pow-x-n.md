---
number: 15
title: "Pow(x, n)"
difficulty: Core
topics: [Recursion & Backtracking, Math]
tags: [dsa, recursion-backtracking, math]
status: todo
---
# Pow(x, n)

<span class="badge core">Core</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Math</span>

> [!abstract] Problem
> Implement `pow(x, n)`, which returns `x` raised to the power `n`. `n` can be negative.

## Examples

> [!example] Example 1
> **Input:** `x = 2.0`, `n = 10`
> **Output:** `1024.0`

> [!example] Example 2
> **Input:** `x = 2.1`, `n = 3`
> **Output:** `9.261`

> [!example] Example 3
> **Input:** `x = 2.0`, `n = -2`
> **Output:** `0.25`
> **Explanation:** `2^-2 = 1 / 2^2 = 1/4`.

## Constraints

- `-100.0 < x < 100.0`
- `-2^31 <= n <= 2^31 - 1`
- `x != 0` when `n < 0`

## Hints

> [!tip]- Hint 1
> Multiplying `x` by itself `n` times is O(n), which is too slow for `n` near `2^31`.

> [!tip]- Hint 2
> `x^n = (x^2)^(n/2)` when `n` is even, and `x · x^(n-1)` when odd. That halves `n` each step. Handle negative `n` with `1/x`, using a `long long` to avoid overflow on `-2^31`.

## Brute Force

> [!note]- Pseudo Code
> ```
> N = |n|
> result = 1
> repeat N times: result *= x
> if n < 0: result = 1 / result
> return result
> ```

> [!info] Complexity
> **Time:** `O(|n|)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     double myPow(double x, int n) {
>         long long N = llabs((long long)n);
>         double result = 1.0;
>         for (long long i = 0; i < N; i++) result *= x;  // too slow for huge n
>         return n < 0 ? 1.0 / result : result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> N = |n| (as 64-bit)
> result = 1
> while N > 0:
>     if N is odd: result *= x
>     x = x * x
>     N = N / 2
> if n < 0: result = 1 / result
> return result
> ```

> [!info] Complexity
> **Time:** `O(log |n|)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     double myPow(double x, int n) {
>         long long N = llabs((long long)n);  // -2^31 doesn't fit in int when negated
>         double result = 1.0;
>         while (N > 0) {
>             if (N & 1) result *= x;
>             x *= x;  // square the base, halve the exponent
>             N >>= 1;
>         }
>         return n < 0 ? 1.0 / result : result;
>     }
> };
> ```

---
[[014-count-the-number-of-set-bits|← Prev]] · [[00-index|All Problems]] · [[016-longest-substring-without-repeating-characters|Next →]]
