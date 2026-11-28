---
number: 10
title: "Merge Intervals"
difficulty: Core
topics: [Greedy Algorithms, Sorting]
tags: [dsa, greedy-algorithms, sorting]
status: todo
---
# Merge Intervals

<span class="badge core">Core</span> <span class="badge topic">Greedy Algorithms</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Given an array of `intervals` where `intervals[i] = [start, end]`, **merge all overlapping intervals** and return the non-overlapping intervals that cover every input interval.

## Examples

> [!example] Example 1
> **Input:** `intervals = [[1,3], [2,6], [8,10], [15,18]]`
> **Output:** `[[1,6], [8,10], [15,18]]`
> **Explanation:** `[1,3]` and `[2,6]` overlap.

> [!example] Example 2
> **Input:** `intervals = [[1,4], [4,5]]`
> **Output:** `[[1,5]]`
> **Explanation:** Touching intervals count as overlapping.

> [!example] Example 3
> **Input:** `intervals = [[1,4], [0,0]]`
> **Output:** `[[0,0], [1,4]]`
> **Explanation:** No overlap; output is sorted.

## Constraints

- `1 <= intervals.length <= 10^4`
- `0 <= start <= end <= 10^4`

## Hints

> [!tip]- Hint 1
> After sorting by start time, any interval that overlaps the current one must come right after it.

> [!tip]- Hint 2
> Walk the sorted list. If the next interval starts at or before the last merged interval's end, extend that end; otherwise start a new merged interval.

## Brute Force

> [!note]- Pseudo Code
> ```
> sort intervals by start
> result = []
> i = 0
> while i < n:
>     start, end = intervals[i]
>     j = i + 1
>     while j < n and intervals[j].start <= end:   // swallow everything that overlaps
>         end = max(end, intervals[j].end)
>         j += 1
>     result.append([start, end])
>     i = j
> return result
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n) output`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> merge(vector<vector<int>>& intervals) {
>         sort(intervals.begin(), intervals.end());
>         vector<vector<int>> result;
>         int n = intervals.size(), i = 0;
>         while (i < n) {
>             int start = intervals[i][0], end = intervals[i][1];
>             int j = i + 1;
>             while (j < n && intervals[j][0] <= end) end = max(end, intervals[j++][1]);
>             result.push_back({start, end});
>             i = j;
>         }
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort intervals by start
> result = [intervals[0]]
> for each interval in intervals[1..]:
>     if interval.start <= result.last.end:
>         result.last.end = max(result.last.end, interval.end)
>     else:
>         result.append(interval)
> return result
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n) output`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> merge(vector<vector<int>>& intervals) {
>         sort(intervals.begin(), intervals.end());
>         vector<vector<int>> result = {intervals[0]};
>         for (int i = 1; i < (int)intervals.size(); i++) {
>             if (intervals[i][0] <= result.back()[1])
>                 result.back()[1] = max(result.back()[1], intervals[i][1]);  // overlap: extend
>             else
>                 result.push_back(intervals[i]);
>         }
>         return result;
>     }
> };
> ```

---
[[009-k-th-largest-element-in-an-array|← Prev]] · [[00-index|All Problems]] · [[011-trie-implementation-and-operations|Next →]]
