---
number: 327
title: "Count Good Numbers"
difficulty: Core
topics: [Recursion & Backtracking, Math]
tags: [dsa, recursion-backtracking, math]
status: todo
---
# Count Good Numbers

<span class="badge core">Core</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Math</span>

> [!abstract] Problem
> A digit string is **good** if the digits at **even** indices (0-based) are even (`0, 2, 4, 6, 8`) and the digits at **odd** indices are prime (`2, 3, 5, 7`).
>
> Given `n`, return the number of good digit strings of length `n`, modulo `10^9 + 7`. Leading zeros are allowed.

## Examples

> [!example] Example 1
> **Input:** `n = 1`
> **Output:** `5`
> **Explanation:** `"0"`, `"2"`, `"4"`, `"6"`, `"8"`.

> [!example] Example 2
> **Input:** `n = 4`
> **Output:** `400`
> **Explanation:** `5 · 4 · 5 · 4 = 400`.

> [!example] Example 3
> **Input:** `n = 50`
> **Output:** `564908303`
> **Explanation:** `5^25 · 4^25` modulo `10^9 + 7`.

## Constraints

- `1 <= n <= 10^15`

## Hints

> [!tip]- Hint 1
> Positions are independent: there are `ceil(n/2)` even positions with 5 choices and `floor(n/2)` odd positions with 4 choices.

> [!tip]- Hint 2
> So the answer is `5^ceil(n/2) · 4^floor(n/2) mod 1e9+7`. With `n` up to `10^15`, compute the powers by **fast exponentiation**.

## Brute Force

> [!note]- Pseudo Code
> ```
> ans = 1
> for i in 0..n-1:
>     ans = ans * (i even ? 5 : 4) mod MOD
> return ans
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int countGoodNumbers(long long n) {
>         const long long MOD = 1e9 + 7;
>         long long ans = 1;
>         for (long long i = 0; i < n; i++)  // too slow for n near 1e15
>             ans = ans * (i % 2 == 0 ? 5 : 4) % MOD;
>         return ans;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> power(b, e):                  // fast exponentiation mod MOD
>     result = 1
>     while e > 0:
>         if e odd: result = result * b mod MOD
>         b = b * b mod MOD, e = e / 2
>     return result
> return power(5, (n + 1) / 2) * power(4, n / 2) mod MOD
> ```

> [!info] Complexity
> **Time:** `O(log n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     static constexpr long long MOD = 1e9 + 7;
>     long long power(long long b, long long e) {
>         long long r = 1;
>         b %= MOD;
>         while (e > 0) {
>             if (e & 1) r = r * b % MOD;
>             b = b * b % MOD;  // square the base, halve the exponent
>             e >>= 1;
>         }
>         return r;
>     }
> public:
>     int countGoodNumbers(long long n) {
>         return power(5, (n + 1) / 2) * power(4, n / 2) % MOD;
>     }
> };
> ```

---
[[326-shortest-distance-from-all-buildings|← Prev]] · [[00-index|All Problems]] · [[328-lemonade-change|Next →]]
