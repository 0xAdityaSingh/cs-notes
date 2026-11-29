---
number: 89
title: "Non-overlapping Intervals"
difficulty: Core
topics: [Greedy Algorithms, Sorting]
tags: [dsa, greedy-algorithms, sorting]
status: todo
---
# Non-overlapping Intervals

<span class="badge core">Core</span> <span class="badge topic">Greedy Algorithms</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Given an array of `intervals` where `intervals[i] = [start, end]`, return the **minimum number of intervals to remove** so the rest don't overlap. Intervals that only touch at an endpoint (like `[1, 2]` and `[2, 3]`) do **not** overlap.

## Examples

> [!example] Example 1
> **Input:** `intervals = [[1,2], [2,3], [3,4], [1,3]]`
> **Output:** `1`
> **Explanation:** Remove `[1,3]`; the rest touch but don't overlap.

> [!example] Example 2
> **Input:** `intervals = [[1,2], [1,2], [1,2]]`
> **Output:** `2`
> **Explanation:** Only one copy can stay.

> [!example] Example 3
> **Input:** `intervals = [[1,2], [2,3]]`
> **Output:** `0`
> **Explanation:** They already don't overlap.

## Constraints

- `1 <= intervals.length <= 10^5`
- `-5 * 10^4 <= start < end <= 5 * 10^4`

## Hints

> [!tip]- Hint 1
> Removing the minimum is the same as **keeping the maximum** number of non-overlapping intervals. After sorting by start, a DP over "best chain ending at interval i" finds it in O(n²).

> [!tip]- Hint 2
> Greedy: sort by **end** time and always keep the interval that ends earliest. It leaves the most room for the rest. Count how many you have to skip.

## Brute Force

> [!note]- Pseudo Code
> ```
> sort intervals by start
> dp[i] = 1 for all i    // longest non-overlapping chain ending with interval i
> for i: for j < i:
>     if end[j] <= start[i]: dp[i] = max(dp[i], dp[j] + 1)
> return n - max(dp)
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int eraseOverlapIntervals(vector<vector<int>>& intervals) {
>         vector<vector<int>> v = intervals;
>         sort(v.begin(), v.end());
>         int n = v.size(), best = 0;
>         vector<int> dp(n, 1);
>         for (int i = 0; i < n; i++) {
>             for (int j = 0; j < i; j++)
>                 if (v[j][1] <= v[i][0]) dp[i] = max(dp[i], dp[j] + 1);  // chain j before i
>             best = max(best, dp[i]);
>         }
>         return n - best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort intervals by end
> removed = 0, lastEnd = -infinity
> for [s, e] in intervals:
>     if s >= lastEnd: lastEnd = e        // keep it
>     else: removed += 1                  // overlaps the kept one: drop it
> return removed
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(1) extra`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int eraseOverlapIntervals(vector<vector<int>>& intervals) {
>         vector<vector<int>> v = intervals;
>         sort(v.begin(), v.end(), [](const vector<int>& a, const vector<int>& b) { return a[1] < b[1]; });
>         int removed = 0;
>         long long lastEnd = LLONG_MIN;
>         for (auto& in : v) {
>             if (in[0] >= lastEnd) lastEnd = in[1];  // earliest end wins
>             else removed++;
>         }
>         return removed;
>     }
> };
> ```

---
[[088-lowest-common-ancestor-in-bt|← Prev]] · [[00-index|All Problems]] · [[090-graph-valid-tree|Next →]]
