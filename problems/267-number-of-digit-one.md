---
number: 267
title: "Number of Digit One"
difficulty: Pro
topics: [Dynamic Programming, Mathematics]
tags: [dsa, dynamic-programming, mathematics]
status: todo
---
# Number of Digit One

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Mathematics</span>

> [!abstract] Problem
> Given an integer `n`, count the **total number of digit `1`s** appearing in all non-negative integers from `0` to `n`.

## Examples

> [!example] Example 1
> **Input:** `n = 13`
> **Output:** `6`
> **Explanation:** 1, 10, 11 (two 1s), 12, 13.

> [!example] Example 2
> **Input:** `n = 0`
> **Output:** `0`

> [!example] Example 3
> **Input:** `n = 100`
> **Output:** `21`
> **Explanation:** Units place: 10 ones; tens place: 10 (10–19); hundreds place: 1 (100).

## Constraints

- `0 <= n <= 10^9`

## Hints

> [!tip]- Hint 1
> Count digit-1 occurrences **one position at a time** (units, tens, hundreds, …) instead of number by number.

> [!tip]- Hint 2
> For position `p = 10^i`, split `n` into `high = n / (10p)`, `cur = (n / p) % 10`, `low = n % p`. Ones at this position: `high·p`, plus `low + 1` if `cur == 1`, plus `p` if `cur > 1`.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = 0
> for x from 1 to n:
>     while x > 0:
>         if x % 10 == 1: count += 1
>         x = x / 10
> return count
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int countDigitOne(int n) {
>         long long count = 0;
>         for (int x = 1; x <= n; x++)
>             for (int y = x; y > 0; y /= 10)  // inspect every digit of every number
>                 count += y % 10 == 1;
>         return (int)count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> count = 0
> for p = 1, 10, 100, ... while p <= n:
>     high = n / (p * 10)
>     cur  = (n / p) % 10
>     low  = n % p
>     count += high * p
>     if cur == 1: count += low + 1
>     if cur > 1:  count += p
> return count
> ```

> [!info] Complexity
> **Time:** `O(log n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int countDigitOne(int n) {
>         long long count = 0;
>         for (long long p = 1; p <= n; p *= 10) {
>             long long high = n / (p * 10), cur = (n / p) % 10, low = n % p;
>             count += high * p;                 // full cycles of 1s at this position
>             if (cur == 1) count += low + 1;     // partial cycle
>             else if (cur > 1) count += p;
>         }
>         return (int)count;
>     }
> };
> ```

---
[[266-power-set-bit-manipulation|← Prev]] · [[00-index|All Problems]] · [[268-count-primes-in-range-l-to-r|Next →]]
