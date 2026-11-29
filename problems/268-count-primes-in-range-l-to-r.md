---
number: 268
title: "Count Primes in Range L to R"
difficulty: Pro
topics: [Mathematics, Sieve]
tags: [dsa, mathematics, sieve]
status: todo
---
# Count Primes in Range L to R

<span class="badge pro">Pro</span> <span class="badge topic">Mathematics</span> <span class="badge topic">Sieve</span>

> [!abstract] Problem
> Given two integers `L` and `R`, return the number of **prime numbers** in the inclusive range `[L, R]`.
> - `R` can be as large as `10^9`, but the range itself is at most `10^6` wide.

## Examples

> [!example] Example 1
> **Input:** `L = 1`, `R = 10`
> **Output:** `4`
> **Explanation:** 2, 3, 5, 7.

> [!example] Example 2
> **Input:** `L = 10`, `R = 20`
> **Output:** `4`
> **Explanation:** 11, 13, 17, 19.

> [!example] Example 3
> **Input:** `L = 14`, `R = 16`
> **Output:** `0`
> **Explanation:** 14, 15 and 16 are all composite.

## Constraints

- `1 <= L <= R <= 10^9`
- `R - L <= 10^6`

## Hints

> [!tip]- Hint 1
> Trial division of every number up to its square root works for small ranges, but is too slow for `10^6` numbers near `10^9`.

> [!tip]- Hint 2
> **Segmented sieve:** sieve the primes up to `√R` once, then for each such prime cross out its multiples inside `[L, R]` only.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = 0
> for x from L to R:
>     if x < 2: continue
>     prime = true
>     for d from 2 while d * d <= x:
>         if x % d == 0: prime = false; break
>     if prime: count += 1
> return count
> ```

> [!info] Complexity
> **Time:** `O((R − L) · √R)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int countPrimes(int L, int R) {
>         int count = 0;
>         for (long long x = L; x <= R; x++) {
>             if (x < 2) continue;
>             bool prime = true;
>             for (long long d = 2; d * d <= x; d++)  // trial division
>                 if (x % d == 0) { prime = false; break; }
>             count += prime;
>         }
>         return count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lim = floor(sqrt(R))
> base = primes up to lim (simple sieve)
> isPrime = array of (R - L + 1) true
> for p in base:
>     start = max(p * p, first multiple of p >= L)
>     for m from start to R step p: isPrime[m - L] = false
> if L == 1: isPrime[0] = false
> return count of true in isPrime
> ```

> [!info] Complexity
> **Time:** `O((R − L + 1) log log R + √R)` · **Space:** `O(R − L + √R)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int countPrimes(int L, int R) {
>         int lim = (int)sqrt((double)R);
>         while ((long long)(lim + 1) * (lim + 1) <= R) lim++;
>         vector<bool> small(lim + 1, true);
>         vector<int> base;
>         for (int i = 2; i <= lim; i++) {
>             if (!small[i]) continue;
>             base.push_back(i);
>             for (long long j = (long long)i * i; j <= lim; j += i) small[j] = false;
>         }
>         vector<bool> isPrime(R - L + 1, true);
>         for (int p : base) {
>             long long start = max((long long)p * p, ((long long)L + p - 1) / p * p);
>             for (long long m = start; m <= R; m += p) isPrime[m - L] = false;  // only multiples inside [L, R]
>         }
>         if (L == 1) isPrime[0] = false;
>         return count(isPrime.begin(), isPrime.end(), true);
>     }
> };
> ```

---
[[267-number-of-digit-one|← Prev]] · [[00-index|All Problems]] · [[269-maximum-vacation-days|Next →]]
