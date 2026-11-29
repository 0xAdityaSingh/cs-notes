---
number: 297
title: "Capacity to Ship Packages Within D Days"
difficulty: Pro
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Capacity to Ship Packages Within D Days

<span class="badge pro">Pro</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> Packages with weights `weights[i]` must be shipped **in the given order** within `days` days. Each day the ship is loaded with consecutive packages up to its capacity. Return the **least ship capacity** that ships everything within `days` days.

## Examples

> [!example] Example 1
> **Input:** `weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`, `days = 5`
> **Output:** `15`
> **Explanation:** Days: `[1..5]`, `[6,7]`, `[8]`, `[9]`, `[10]`.

> [!example] Example 2
> **Input:** `weights = [3, 2, 2, 4, 1, 4]`, `days = 3`
> **Output:** `6`
> **Explanation:** Days: `[3,2]`, `[2,4]`, `[1,4]`.

> [!example] Example 3
> **Input:** `weights = [1, 2, 3, 1, 1]`, `days = 4`
> **Output:** `3`
> **Explanation:** Days: `[1]`, `[2]`, `[3]`, `[1,1]`.

## Constraints

- `1 <= days <= weights.length <= 5 * 10^4`
- `1 <= weights[i] <= 500`

## Hints

> [!tip]- Hint 1
> The capacity must be at least the heaviest package and at most the total weight. For a fixed capacity, a greedy pass tells you how many days you need.

> [!tip]- Hint 2
> Days needed only go **down** as capacity goes up, so **binary search** for the smallest capacity that needs at most `days` days.

## Brute Force

> [!note]- Pseudo Code
> ```
> daysNeeded(cap): fill each day greedily; count days
> for cap from max(weights) to sum(weights):
>     if daysNeeded(cap) <= days: return cap
> ```

> [!info] Complexity
> **Time:** `O(n × (sum − max))` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int daysNeeded(const vector<int>& w, int cap) {
>         int days = 1, load = 0;
>         for (int x : w) {
>             if (load + x > cap) { days++; load = 0; }
>             load += x;
>         }
>         return days;
>     }
> public:
>     int shipWithinDays(vector<int>& weights, int days) {
>         int lo = *max_element(weights.begin(), weights.end());
>         int hi = accumulate(weights.begin(), weights.end(), 0);
>         for (int cap = lo; cap <= hi; cap++)  // try every capacity
>             if (daysNeeded(weights, cap) <= days) return cap;
>         return hi;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lo = max(weights), hi = sum(weights)
> while lo < hi:
>     mid = (lo + hi) / 2
>     if daysNeeded(mid) <= days: hi = mid
>     else: lo = mid + 1
> return lo
> ```

> [!info] Complexity
> **Time:** `O(n log(sum))` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     int daysNeeded(const vector<int>& w, int cap) {
>         int days = 1, load = 0;
>         for (int x : w) {
>             if (load + x > cap) { days++; load = 0; }
>             load += x;
>         }
>         return days;
>     }
> public:
>     int shipWithinDays(vector<int>& weights, int days) {
>         int lo = *max_element(weights.begin(), weights.end());
>         int hi = accumulate(weights.begin(), weights.end(), 0);
>         while (lo < hi) {
>             int mid = lo + (hi - lo) / 2;
>             if (daysNeeded(weights, mid) <= days) hi = mid;  // feasible: try smaller
>             else lo = mid + 1;
>         }
>         return lo;
>     }
> };
> ```

---
[[296-highest-occurring-element-in-an-array|← Prev]] · [[00-index|All Problems]] · [[298-design-tic-tac-toe|Next →]]
