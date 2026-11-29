---
number: 91
title: "Koko Eating Bananas"
difficulty: Pro
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Koko Eating Bananas

<span class="badge pro">Pro</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> There are `piles` of bananas and a guard returns in `h` hours. Each hour Koko picks one pile and eats `k` bananas from it; if the pile has fewer than `k`, she finishes it and waits for the rest of that hour.
>
> Return the **minimum integer speed `k`** that lets her eat all the bananas within `h` hours.

## Examples

> [!example] Example 1
> **Input:** `piles = [3, 6, 7, 11]`, `h = 8`
> **Output:** `4`
> **Explanation:** At speed 4 she needs 1 + 2 + 2 + 3 = 8 hours.

> [!example] Example 2
> **Input:** `piles = [30, 11, 23, 4, 20]`, `h = 5`
> **Output:** `30`
> **Explanation:** One pile per hour, so `k` must cover the largest pile.

> [!example] Example 3
> **Input:** `piles = [30, 11, 23, 4, 20]`, `h = 6`
> **Output:** `23`
> **Explanation:** At 23: 2 + 1 + 1 + 1 + 1 = 6 hours.

## Constraints

- `1 <= piles.length <= 10^4`
- `piles.length <= h <= 10^9`
- `1 <= piles[i] <= 10^9`

## Hints

> [!tip]- Hint 1
> Hours needed at speed `k` is `sum(ceil(p / k))`. Try `k = 1, 2, 3, ...` until it fits in `h`.

> [!tip]- Hint 2
> The hours needed only go **down** as `k` grows, so **binary search** `k` in `[1, max(piles)]` for the smallest speed that works.

## Brute Force

> [!note]- Pseudo Code
> ```
> for k from 1 to max(piles):
>     if hours(k) <= h: return k
> hours(k) = sum over piles of ceil(p / k)
> ```

> [!info] Complexity
> **Time:** `O(max(piles) · n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     long long hours(const vector<int>& piles, int k) {
>         long long t = 0;
>         for (int p : piles) t += (p + (long long)k - 1) / k;  // ceil(p / k)
>         return t;
>     }
> public:
>     int minEatingSpeed(vector<int>& piles, int h) {
>         int mx = *max_element(piles.begin(), piles.end());
>         for (int k = 1; k <= mx; k++)
>             if (hours(piles, k) <= h) return k;  // first speed that works
>         return mx;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lo = 1, hi = max(piles)
> while lo < hi:
>     mid = (lo + hi) / 2
>     if hours(mid) <= h: hi = mid      // mid works, try slower
>     else: lo = mid + 1
> return lo
> ```

> [!info] Complexity
> **Time:** `O(n log max(piles))` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     long long hours(const vector<int>& piles, int k) {
>         long long t = 0;
>         for (int p : piles) t += (p + (long long)k - 1) / k;
>         return t;
>     }
> public:
>     int minEatingSpeed(vector<int>& piles, int h) {
>         int lo = 1, hi = *max_element(piles.begin(), piles.end());
>         while (lo < hi) {
>             int mid = lo + (hi - lo) / 2;
>             if (hours(piles, mid) <= h) hi = mid;  // feasible: search lower
>             else lo = mid + 1;
>         }
>         return lo;
>     }
> };
> ```

---
[[090-graph-valid-tree|← Prev]] · [[00-index|All Problems]] · [[092-sudoku-solver|Next →]]
