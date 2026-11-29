---
number: 150
title: "Minimum Number of Platforms Required for a Railway"
difficulty: Core
topics: [Greedy Algorithms, Sorting]
tags: [dsa, greedy-algorithms, sorting]
status: todo
---
# Minimum Number of Platforms Required for a Railway

<span class="badge core">Core</span> <span class="badge topic">Greedy Algorithms</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Given the arrival times `arr` and departure times `dep` of `n` trains at a station (train `i` arrives at `arr[i]` and leaves at `dep[i]`), return the **minimum number of platforms** needed so that no train waits.
> - If a train arrives at the same time another departs, they need **separate** platforms (the departing train is still there).

## Examples

> [!example] Example 1
> **Input:** `arr = [900, 940, 950, 1100, 1500, 1800]`, `dep = [910, 1200, 1120, 1130, 1900, 2000]`
> **Output:** `3`
> **Explanation:** Between 1100 and 1120, trains 2, 3 and 4 are all at the station.

> [!example] Example 2
> **Input:** `arr = [900, 1100, 1235]`, `dep = [1000, 1200, 1240]`
> **Output:** `1`
> **Explanation:** No two trains overlap.

> [!example] Example 3
> **Input:** `arr = [1000, 1005]`, `dep = [1005, 1010]`
> **Output:** `2`
> **Explanation:** The second train arrives at 1005, while the first is still departing.

## Constraints

- `1 <= n <= 10^5`
- `0 <= arr[i] <= dep[i] <= 2359`

## Hints

> [!tip]- Hint 1
> The answer is the largest number of trains present at the same moment. Checking, for each train's arrival, how many trains are present is O(n²).

> [!tip]- Hint 2
> Sort `arr` and `dep` separately and sweep them like a merge: an arrival (when `arr[i] <= dep[j]`) needs one more platform; a departure frees one. Track the maximum.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for i from 0 to n-1:
>     present = number of trains j with arr[j] <= arr[i] <= dep[j]
>     best = max(best, present)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findPlatform(vector<int>& arr, vector<int>& dep) {
>         int n = arr.size(), best = 0;
>         for (int i = 0; i < n; i++) {
>             int present = 0;
>             for (int j = 0; j < n; j++)  // who is at the station when train i arrives?
>                 if (arr[j] <= arr[i] && arr[i] <= dep[j]) present++;
>             best = max(best, present);
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort arr, sort dep
> i = 0, j = 0, platforms = 0, best = 0
> while i < n:
>     if arr[i] <= dep[j]: platforms += 1; i += 1     // arrival first (ties: still occupied)
>     else: platforms -= 1; j += 1
>     best = max(best, platforms)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(1) extra (sorts in place)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findPlatform(vector<int>& arr, vector<int>& dep) {
>         sort(arr.begin(), arr.end());
>         sort(dep.begin(), dep.end());
>         int n = arr.size(), i = 0, j = 0, platforms = 0, best = 0;
>         while (i < n) {
>             if (arr[i] <= dep[j]) { platforms++; i++; }  // next event is an arrival
>             else { platforms--; j++; }                   // next event is a departure
>             best = max(best, platforms);
>         }
>         return best;
>     }
> };
> ```

---
[[149-rotate-a-ll|← Prev]] · [[00-index|All Problems]] · [[151-best-time-to-buy-and-sell-stock-ii|Next →]]
