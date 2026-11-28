---
number: 40
title: "Insert Interval"
difficulty: Core
topics: [Greedy Algorithms]
tags: [dsa, greedy-algorithms]
status: todo
---
# Insert Interval

<span class="badge core">Core</span> <span class="badge topic">Greedy Algorithms</span>

> [!abstract] Problem
> You're given a list of **non-overlapping** intervals sorted by start, and a `newInterval`. Insert `newInterval` so the list stays sorted and non-overlapping, **merging** where needed.

## Examples

> [!example] Example 1
> **Input:** `intervals = [[1,3], [6,9]]`, `newInterval = [2,5]`
> **Output:** `[[1,5], [6,9]]`

> [!example] Example 2
> **Input:** `intervals = [[1,2], [3,5], [6,7], [8,10], [12,16]]`, `newInterval = [4,8]`
> **Output:** `[[1,2], [3,10], [12,16]]`
> **Explanation:** `[4,8]` overlaps `[3,5]`, `[6,7]` and `[8,10]`.

> [!example] Example 3
> **Input:** `intervals = []`, `newInterval = [5,7]`
> **Output:** `[[5,7]]`

## Constraints

- `0 <= intervals.length <= 10^4`
- `0 <= start <= end <= 10^5`
- `intervals` is sorted by start and non-overlapping.

## Hints

> [!tip]- Hint 1
> Appending `newInterval` and re-running Merge Intervals works but re-sorts an already sorted list.

> [!tip]- Hint 2
> One pass in three phases: copy intervals that end **before** `newInterval` starts, merge every interval that overlaps it, then copy the rest.

## Brute Force

> [!note]- Pseudo Code
> ```
> intervals.append(newInterval)
> sort intervals by start
> merge overlapping intervals (as in Merge Intervals)
> return merged
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& newInterval) {
>         intervals.push_back(newInterval);
>         sort(intervals.begin(), intervals.end());  // ignores that it was already sorted
>         vector<vector<int>> result;
>         for (auto& in : intervals) {
>             if (!result.empty() && in[0] <= result.back()[1])
>                 result.back()[1] = max(result.back()[1], in[1]);
>             else
>                 result.push_back(in);
>         }
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> result = [], i = 0
> while i < n and intervals[i].end < newInterval.start:
>     result.append(intervals[i]), i += 1
> while i < n and intervals[i].start <= newInterval.end:
>     newInterval.start = min(newInterval.start, intervals[i].start)
>     newInterval.end   = max(newInterval.end,   intervals[i].end)
>     i += 1
> result.append(newInterval)
> append the remaining intervals
> return result
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) output`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& newInterval) {
>         vector<vector<int>> result;
>         int i = 0, n = intervals.size();
>         while (i < n && intervals[i][1] < newInterval[0]) result.push_back(intervals[i++]);  // before
>         while (i < n && intervals[i][0] <= newInterval[1]) {                                 // overlapping
>             newInterval[0] = min(newInterval[0], intervals[i][0]);
>             newInterval[1] = max(newInterval[1], intervals[i][1]);
>             i++;
>         }
>         result.push_back(newInterval);
>         while (i < n) result.push_back(intervals[i++]);                                      // after
>         return result;
>     }
> };
> ```

---
[[039-largest-rectangle-in-a-histogram|← Prev]] · [[00-index|All Problems]] · [[041-word-break|Next →]]
