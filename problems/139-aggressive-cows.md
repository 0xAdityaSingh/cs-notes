---
number: 139
title: "Aggressive Cows"
difficulty: Pro
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Aggressive Cows

<span class="badge pro">Pro</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> You have `stalls` at given positions on a line and `k` cows. Place the cows in **distinct stalls** so that the **minimum distance between any two cows is as large as possible**. Return that largest minimum distance.

## Examples

> [!example] Example 1
> **Input:** `stalls = [0, 3, 4, 7, 10, 9]`, `k = 4`
> **Output:** `3`
> **Explanation:** Cows at 0, 3, 7, 10: closest pair is 3 apart.

> [!example] Example 2
> **Input:** `stalls = [4, 2, 1, 3, 6]`, `k = 2`
> **Output:** `5`
> **Explanation:** Put them at the ends, 1 and 6.

> [!example] Example 3
> **Input:** `stalls = [10, 1, 2, 7, 5]`, `k = 3`
> **Output:** `4`
> **Explanation:** Cows at 1, 5, 10 (or 1, 5, 7... no: 1, 5, 10 gives min 4).

## Constraints

- `2 <= k <= stalls.length <= 10^5`
- `0 <= stalls[i] <= 10^9`
- All positions are distinct.

## Hints

> [!tip]- Hint 1
> For a fixed distance `d`, you can check feasibility greedily: sort, put a cow in the first stall, then in the next stall at least `d` away, and so on.

> [!tip]- Hint 2
> Feasibility is **monotonic**: if `d` works, every smaller `d` works. **Binary search** on `d` between 1 and `max − min`.

## Brute Force

> [!note]- Pseudo Code
> ```
> sort stalls
> for d from 1 to max - min:
>     if not canPlace(d): return d - 1
> return max - min
>
> canPlace(d): place greedily from the left; true if at least k cows fit
> ```

> [!info] Complexity
> **Time:** `O(n · (max − min))` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool canPlace(vector<int>& s, int k, int d) {
>         int cows = 1, last = s[0];
>         for (size_t i = 1; i < s.size(); i++)
>             if (s[i] - last >= d) { cows++; last = s[i]; }
>         return cows >= k;
>     }
> public:
>     int aggressiveCows(vector<int> stalls, int k) {
>         sort(stalls.begin(), stalls.end());
>         int range = stalls.back() - stalls.front();
>         for (int d = 1; d <= range; d++)  // ponytail: linear in the position range
>             if (!canPlace(stalls, k, d)) return d - 1;
>         return range;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort stalls
> lo = 1, hi = max - min, ans = 0
> while lo <= hi:
>     mid = (lo + hi) / 2
>     if canPlace(mid): ans = mid; lo = mid + 1   // try farther apart
>     else: hi = mid - 1
> return ans
> ```

> [!info] Complexity
> **Time:** `O(n log n + n log(max − min))` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     bool canPlace(vector<int>& s, int k, int d) {
>         int cows = 1, last = s[0];
>         for (size_t i = 1; i < s.size(); i++)
>             if (s[i] - last >= d) { cows++; last = s[i]; }  // greedy: earliest valid stall
>         return cows >= k;
>     }
> public:
>     int aggressiveCows(vector<int> stalls, int k) {
>         sort(stalls.begin(), stalls.end());
>         int lo = 1, hi = stalls.back() - stalls.front(), ans = 0;
>         while (lo <= hi) {
>             int mid = lo + (hi - lo) / 2;
>             if (canPlace(stalls, k, mid)) { ans = mid; lo = mid + 1; }
>             else hi = mid - 1;
>         }
>         return ans;
>     }
> };
> ```

---
[[138-find-the-repeating-and-missing-number|← Prev]] · [[00-index|All Problems]] · [[140-implement-min-heap|Next →]]
