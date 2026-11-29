---
number: 72
title: "Meeting Rooms"
difficulty: Basic
topics: [Greedy Algorithms, Sorting]
tags: [dsa, greedy-algorithms, sorting]
status: todo
---
# Meeting Rooms

<span class="badge basic">Basic</span> <span class="badge topic">Greedy Algorithms</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Given an array of meeting time `intervals` where `intervals[i] = [start, end]`, determine whether one person could **attend every meeting**, i.e. no two meetings overlap. A meeting ending at time `t` doesn't overlap one starting at `t`.

## Examples

> [!example] Example 1
> **Input:** `intervals = [[0,30],[5,10],[15,20]]`
> **Output:** `false`
> **Explanation:** `[0,30]` overlaps both other meetings.

> [!example] Example 2
> **Input:** `intervals = [[7,10],[2,4]]`
> **Output:** `true`

> [!example] Example 3
> **Input:** `intervals = [[1,5],[5,8]]`
> **Output:** `true`
> **Explanation:** Back-to-back meetings are fine.

## Constraints

- `0 <= intervals.length <= 10^4`
- `0 <= start < end <= 10^6`

## Hints

> [!tip]- Hint 1
> Two meetings `a` and `b` overlap when `a.start < b.end` and `b.start < a.end`. Checking every pair works but is O(n²).

> [!tip]- Hint 2
> **Sort by start time**. Then any overlap must show up between neighbours: just check `intervals[i].start < intervals[i-1].end`.

## Brute Force

> [!note]- Pseudo Code
> ```
> for each pair (i, j), i < j:
>     if a[i].start < a[j].end and a[j].start < a[i].end: return false
> return true
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool canAttendMeetings(vector<vector<int>>& intervals) {
>         int n = intervals.size();
>         for (int i = 0; i < n; i++)
>             for (int j = i + 1; j < n; j++)
>                 if (intervals[i][0] < intervals[j][1] && intervals[j][0] < intervals[i][1])
>                     return false;  // the two meetings overlap
>         return true;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort intervals by start
> for i from 1 to n-1:
>     if intervals[i].start < intervals[i-1].end: return false
> return true
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(1) extra`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool canAttendMeetings(vector<vector<int>>& intervals) {
>         sort(intervals.begin(), intervals.end());
>         for (int i = 1; i < (int)intervals.size(); i++)
>             if (intervals[i][0] < intervals[i - 1][1]) return false;
>         return true;
>     }
> };
> ```

---
[[071-cheapest-flight-within-k-stops|← Prev]] · [[00-index|All Problems]] · [[073-burst-balloons|Next →]]
