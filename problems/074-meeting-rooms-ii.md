---
number: 74
title: "Meeting Rooms II"
difficulty: Core
topics: [Greedy Algorithms, Heaps, Sorting]
tags: [dsa, greedy-algorithms, heaps, sorting]
status: todo
---
# Meeting Rooms II

<span class="badge core">Core</span> <span class="badge topic">Greedy Algorithms</span> <span class="badge topic">Heaps</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Given an array of meeting time `intervals` where `intervals[i] = [start, end]`, return the **minimum number of conference rooms** needed so that every meeting gets a room. A meeting ending at `t` frees its room for one starting at `t`.

## Examples

> [!example] Example 1
> **Input:** `intervals = [[0,30],[5,10],[15,20]]`
> **Output:** `2`
> **Explanation:** `[0,30]` runs alongside each of the other two, but those two never overlap.

> [!example] Example 2
> **Input:** `intervals = [[7,10],[2,4]]`
> **Output:** `1`

> [!example] Example 3
> **Input:** `intervals = [[1,5],[2,6],[3,7]]`
> **Output:** `3`
> **Explanation:** All three are running at time 3.

## Constraints

- `1 <= intervals.length <= 10^4`
- `0 <= start < end <= 10^6`

## Hints

> [!tip]- Hint 1
> The answer is the **maximum number of meetings running at the same moment**. That peak always occurs at some meeting's start time.

> [!tip]- Hint 2
> Sort start times and end times separately. Sweep through starts with a pointer into ends: each start needs a room unless the earliest-ending meeting has already finished (`end <= start`), in which case that room is reused.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for each meeting m:
>     running = number of meetings x with x.start <= m.start < x.end
>     best = max(best, running)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minMeetingRooms(vector<vector<int>>& intervals) {
>         int best = 0;
>         for (auto& m : intervals) {
>             int running = 0;   // meetings in progress at the moment m starts
>             for (auto& x : intervals)
>                 if (x[0] <= m[0] && m[0] < x[1]) running++;
>             best = max(best, running);
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> starts = sorted start times, ends = sorted end times
> rooms = 0, e = 0
> for s in starts:
>     if ends[e] <= s: e += 1          // a meeting ended: reuse its room
>     else: rooms += 1                 // all rooms busy: open a new one
> return rooms
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minMeetingRooms(vector<vector<int>>& intervals) {
>         vector<int> starts, ends;
>         for (auto& m : intervals) { starts.push_back(m[0]); ends.push_back(m[1]); }
>         sort(starts.begin(), starts.end());
>         sort(ends.begin(), ends.end());
>         int rooms = 0, e = 0;
>         for (int s : starts) {
>             if (ends[e] <= s) e++;   // earliest-ending meeting is over: reuse its room
>             else rooms++;
>         }
>         return rooms;
>     }
> };
> ```

---
[[073-burst-balloons|← Prev]] · [[00-index|All Problems]] · [[075-check-if-a-tree-is-a-bst-or-not|Next →]]
