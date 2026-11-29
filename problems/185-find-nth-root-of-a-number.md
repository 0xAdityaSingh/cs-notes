---
number: 185
title: "Find Nth Root of a Number"
difficulty: Core
topics: [Binary Search, Mathematics]
tags: [dsa, binary-search, mathematics]
status: todo
---
# Find Nth Root of a Number

<span class="badge core">Core</span> <span class="badge topic">Binary Search</span> <span class="badge topic">Mathematics</span>

> [!abstract] Problem
> Given two integers `n` and `m`, return the **integer** `x` such that `x^n = m`. If no integer satisfies this exactly, return `-1`.

## Examples

> [!example] Example 1
> **Input:** `n = 3`, `m = 27`
> **Output:** `3`
> **Explanation:** 3³ = 27.

> [!example] Example 2
> **Input:** `n = 4`, `m = 69`
> **Output:** `-1`
> **Explanation:** 2⁴ = 16 and 3⁴ = 81, so 69 has no integer 4th root.

> [!example] Example 3
> **Input:** `n = 5`, `m = 1`
> **Output:** `1`

## Constraints

- `1 <= n <= 30`
- `1 <= m <= 10^9`

## Hints

> [!tip]- Hint 1
> Trying `x = 1, 2, 3, …` until `x^n >= m` works but can take up to m steps when n is 1.

> [!tip]- Hint 2
> `x^n` grows with `x`, so **binary search** `x` in `[1, m]`. Compute `x^n` carefully: stop multiplying as soon as the product exceeds `m` to avoid overflow.

## Brute Force

> [!note]- Pseudo Code
> ```
> for x from 1 to m:
>     p = x^n (stop early once p > m)
>     if p == m: return x
>     if p > m: return -1
> return -1
> ```

> [!info] Complexity
> **Time:** `O(m · n) worst case` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     long long powCapped(long long x, int n, long long cap) {  // x^n, or cap+1 if it exceeds cap
>         long long p = 1;
>         for (int i = 0; i < n; i++) { p *= x; if (p > cap) return cap + 1; }
>         return p;
>     }
> public:
>     int nthRoot(int n, int m) {
>         for (long long x = 1; x <= m; x++) {  // try every candidate
>             long long p = powCapped(x, n, m);
>             if (p == m) return x;
>             if (p > m) return -1;
>         }
>         return -1;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lo = 1, hi = m
> while lo <= hi:
>     mid = (lo + hi) / 2
>     p = mid^n (stop early once p > m)
>     if p == m: return mid
>     if p < m: lo = mid + 1 else: hi = mid - 1
> return -1
> ```

> [!info] Complexity
> **Time:** `O(n · log m)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     long long powCapped(long long x, int n, long long cap) {
>         long long p = 1;
>         for (int i = 0; i < n; i++) { p *= x; if (p > cap) return cap + 1; }  // cap keeps it overflow-safe
>         return p;
>     }
> public:
>     int nthRoot(int n, int m) {
>         long long lo = 1, hi = m;
>         while (lo <= hi) {
>             long long mid = lo + (hi - lo) / 2;
>             long long p = powCapped(mid, n, m);
>             if (p == m) return mid;
>             if (p < m) lo = mid + 1;
>             else hi = mid - 1;
>         }
>         return -1;
>     }
> };
> ```

---
[[184-m-coloring-problem|← Prev]] · [[00-index|All Problems]] · [[186-0-and-1-knapsack|Next →]]
