---
number: 120
title: "Merge Overlapping Subintervals"
difficulty: Core
topics: [Greedy Algorithms, Sorting]
tags: [dsa, greedy-algorithms, sorting]
status: todo
---
# Merge Overlapping Subintervals

<span class="badge core">Core</span> <span class="badge topic">Greedy Algorithms</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Given a list of intervals `[start, end]` in **any order**, merge every group of overlapping intervals and return the result **sorted by start**.
> - Intervals that touch (`[1, 4]` and `[4, 5]`) count as overlapping.

## Examples

> [!example] Example 1
> **Input:** `intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]`
> **Output:** `[[1, 6], [8, 10], [15, 18]]`

> [!example] Example 2
> **Input:** `intervals = [[6, 8], [1, 9], [2, 4], [4, 7]]`
> **Output:** `[[1, 9]]`
> **Explanation:** `[1, 9]` swallows all the others.

> [!example] Example 3
> **Input:** `intervals = [[1, 4], [5, 6]]`
> **Output:** `[[1, 4], [5, 6]]`
> **Explanation:** 4 and 5 don't touch, so nothing merges.

## Constraints

- `1 <= intervals.length <= 10^5`
- `0 <= start <= end <= 10^9`

## Hints

> [!tip]- Hint 1
> Without sorting, you'd have to compare every pair repeatedly, merging until nothing changes.

> [!tip]- Hint 2
> After sorting by start, any interval overlapping the last merged one must come right after it. One pass: extend the last end, or start a new interval.

## Brute Force

> [!note]- Pseudo Code
> ```
> repeat until no merge happens:
>     for every pair (i, j):
>         if they overlap: replace them with their union; restart
> sort the result by start
> ```

> [!info] Complexity
> **Time:** `O(n³) worst case` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> merge(vector<vector<int>>& intervals) {
>         vector<vector<int>> v = intervals;
>         bool merged = true;
>         while (merged) {  // keep merging any overlapping pair until none is left
>             merged = false;
>             for (size_t i = 0; i < v.size() && !merged; i++)
>                 for (size_t j = i + 1; j < v.size() && !merged; j++)
>                     if (v[i][0] <= v[j][1] && v[j][0] <= v[i][1]) {
>                         v[i] = {min(v[i][0], v[j][0]), max(v[i][1], v[j][1])};
>                         v.erase(v.begin() + j);
>                         merged = true;
>                     }
>         }
>         sort(v.begin(), v.end());
>         return v;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort intervals by start
> out = []
> for iv in intervals:
>     if out not empty and iv.start <= out.last.end: out.last.end = max(out.last.end, iv.end)
>     else: out.append(iv)
> return out
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n) output`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> merge(vector<vector<int>>& intervals) {
>         sort(intervals.begin(), intervals.end());
>         vector<vector<int>> out;
>         for (auto& iv : intervals) {
>             if (!out.empty() && iv[0] <= out.back()[1]) out.back()[1] = max(out.back()[1], iv[1]);
>             else out.push_back(iv);
>         }
>         return out;
>     }
> };
> ```

---
[[119-majority-element-ii|← Prev]] · [[00-index|All Problems]] · [[121-kth-largest-element-in-a-stream-of-running-integers|Next →]]
