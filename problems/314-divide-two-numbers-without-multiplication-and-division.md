---
number: 314
title: "Divide Two Numbers Without Multiplication and Division"
difficulty: Core
topics: [Bit Manipulation, Mathematics]
tags: [dsa, bit-manipulation, mathematics]
status: todo
---
# Divide Two Numbers Without Multiplication and Division

<span class="badge core">Core</span> <span class="badge topic">Bit Manipulation</span> <span class="badge topic">Mathematics</span>

> [!abstract] Problem
> Given two integers `dividend` and `divisor`, return their quotient **truncated toward zero**, without using multiplication, division or the mod operator.
> - Assume a 32-bit signed integer range. If the true quotient is above `2^31 - 1`, return `2^31 - 1`.
> - `divisor` is never `0`.

## Examples

> [!example] Example 1
> **Input:** `dividend = 10`, `divisor = 3`
> **Output:** `3`
> **Explanation:** 10 / 3 = 3.33…, truncated to 3.

> [!example] Example 2
> **Input:** `dividend = 7`, `divisor = -3`
> **Output:** `-2`
> **Explanation:** -2.33… truncates toward zero to -2.

> [!example] Example 3
> **Input:** `dividend = -2147483648`, `divisor = -1`
> **Output:** `2147483647`
> **Explanation:** The true answer 2³¹ overflows, so it's clamped.

## Constraints

- `-2^31 <= dividend, divisor <= 2^31 - 1`
- `divisor != 0`

## Hints

> [!tip]- Hint 1
> Repeatedly subtracting the divisor works but can take 2³¹ steps. How can you subtract big multiples of the divisor at once?

> [!tip]- Hint 2
> Work with absolute values in 64-bit. Find the largest `divisor << s` that fits in what's left, subtract it, and add `1 << s` to the quotient. Each step at least halves the remainder's top bit.

## Brute Force

> [!note]- Pseudo Code
> ```
> if dividend == INT_MIN and divisor == -1: return INT_MAX
> a = |dividend|, b = |divisor|    (64-bit)
> q = 0
> while a >= b: a -= b; q += 1
> return sign-adjusted q
> ```

> [!info] Complexity
> **Time:** `O(|dividend| / |divisor|)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int divide(int dividend, int divisor) {
>         if (dividend == INT_MIN && divisor == -1) return INT_MAX;  // only overflow case
>         long long a = llabs((long long)dividend), b = llabs((long long)divisor), q = 0;
>         while (a >= b) { a -= b; q++; }  // subtract one divisor at a time
>         bool neg = (dividend < 0) != (divisor < 0);
>         return (int)(neg ? -q : q);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if dividend == INT_MIN and divisor == -1: return INT_MAX
> a = |dividend|, b = |divisor|, q = 0
> for s from 31 down to 0:
>     if (b << s) <= a: a -= b << s; q += 1 << s
> return sign-adjusted q
> ```

> [!info] Complexity
> **Time:** `O(32) = O(1)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int divide(int dividend, int divisor) {
>         if (dividend == INT_MIN && divisor == -1) return INT_MAX;
>         long long a = llabs((long long)dividend), b = llabs((long long)divisor), q = 0;
>         for (int s = 31; s >= 0; s--)
>             if ((b << s) <= a) {  // largest shifted divisor that still fits
>                 a -= b << s;
>                 q += 1LL << s;
>             }
>         bool neg = (dividend < 0) != (divisor < 0);
>         return (int)(neg ? -q : q);
>     }
> };
> ```

---
[[313-longest-substring-with-at-most-k-distinct-characters|← Prev]] · [[00-index|All Problems]] · [[315-closest-binary-search-tree-value|Next →]]
