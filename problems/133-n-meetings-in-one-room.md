---
number: 133
title: "N Meetings in One Room"
difficulty: Core
topics: [Greedy Algorithms]
tags: [dsa, greedy-algorithms]
status: todo
---
# N Meetings in One Room

<span class="badge core">Core</span> <span class="badge topic">Greedy Algorithms</span>

> [!abstract] Problem
> There is one meeting room and `n` meetings, where meeting `i` runs from `start[i]` to `end[i]`. Return the **maximum number of meetings** that can be held in the room.
> - Only one meeting can happen at a time.
> - A meeting can start only **strictly after** the previous one ends (`start > previous end`).

## Examples

> [!example] Example 1
> **Input:** `start = [1, 3, 0, 5, 8, 5]`, `end = [2, 4, 6, 7, 9, 9]`
> **Output:** `4`
> **Explanation:** Meetings (1,2), (3,4), (5,7), (8,9).

> [!example] Example 2
> **Input:** `start = [10, 12, 20]`, `end = [20, 25, 30]`
> **Output:** `1`
> **Explanation:** Every pair overlaps; `20` is not strictly after `20`.

> [!example] Example 3
> **Input:** `start = [1]`, `end = [2]`
> **Output:** `1`

## Constraints

- `1 <= n <= 10^5`
- `0 <= start[i] < end[i] <= 10^5`

## Hints

> [!tip]- Hint 1
> Trying every subset of meetings is exponential. Which meeting should you **always** keep first?

> [!tip]- Hint 2
> Sort by **end time** and greedily take each meeting that starts after the last chosen one ends. Finishing earliest leaves the most room for the rest.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for every subset of meetings (bitmask):
>     sort chosen meetings by start
>     if each starts strictly after the previous ends: best = max(best, size)
> return best
> ```

> [!info] Complexity
> **Time:** `O(2^n · n log n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxMeetings(vector<int>& start, vector<int>& end) {
>         int n = start.size(), best = 0;
>         for (int mask = 0; mask < (1 << n); mask++) {  // ponytail: exponential, only for tiny n
>             vector<pair<int, int>> chosen;
>             for (int i = 0; i < n; i++)
>                 if (mask & (1 << i)) chosen.push_back({start[i], end[i]});
>             sort(chosen.begin(), chosen.end());
>             bool ok = true;
>             for (size_t i = 1; i < chosen.size() && ok; i++)
>                 if (chosen[i].first <= chosen[i - 1].second) ok = false;
>             if (ok) best = max(best, (int)chosen.size());
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> meetings = pairs (end, start), sorted by end
> count = 0, lastEnd = -infinity
> for (e, s) in meetings:
>     if s > lastEnd: count += 1; lastEnd = e
> return count
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxMeetings(vector<int>& start, vector<int>& end) {
>         vector<pair<int, int>> m;
>         for (size_t i = 0; i < start.size(); i++) m.push_back({end[i], start[i]});
>         sort(m.begin(), m.end());  // earliest finishing first
>         int count = 0, lastEnd = INT_MIN;
>         for (auto [e, s] : m)
>             if (s > lastEnd) { count++; lastEnd = e; }
>         return count;
>     }
> };
> ```

---
[[132-find-the-mst-weight|← Prev]] · [[00-index|All Problems]] · [[134-clone-a-ll-with-random-and-next-pointer|Next →]]
