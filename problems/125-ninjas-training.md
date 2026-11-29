---
number: 125
title: "Ninja's Training"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Ninja's Training

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> A ninja trains for `n` days. Each day they do exactly **one** of three activities, and `points[day][a]` is the merit for doing activity `a` on that day.
>
> They can't do the **same activity on two consecutive days**. Return the maximum total merit.

## Examples

> [!example] Example 1
> **Input:** `points = [[1, 2, 5], [3, 1, 1], [3, 3, 3]]`
> **Output:** `11`
> **Explanation:** Activity 2 (5), then 0 (3), then 1 (3).

> [!example] Example 2
> **Input:** `points = [[10, 40, 70], [20, 50, 80], [30, 60, 90]]`
> **Output:** `210`
> **Explanation:** 70 + 50 + 90.

> [!example] Example 3
> **Input:** `points = [[18, 11, 19]]`
> **Output:** `19`
> **Explanation:** One day: take the best activity.

## Constraints

- `1 <= n <= 10^5`
- `0 <= points[i][j] <= 100`

## Hints

> [!tip]- Hint 1
> The only thing tomorrow depends on is **which activity you did today**. Define `f(day, last)` = best total from days `0..day` if day `day + 1` used activity `last`.

> [!tip]- Hint 2
> Fill `dp[day][last]` bottom-up. Each row only needs the previous row, so keep an array of 4 values (last = 0, 1, 2, or 3 for none).

## Brute Force

> [!note]- Pseudo Code
> ```
> f(day, last):                       // best for days 0..day, activity on day+1 was `last`
>     best = 0
>     for a in 0..2, a != last:
>         best = max(best, points[day][a] + (day > 0 ? f(day - 1, a) : 0))
>     return best
> return f(n - 1, 3)                  // 3 = no restriction
> ```

> [!info] Complexity
> **Time:** `O(3^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int f(int day, int last, vector<vector<int>>& pts) {
>         int best = 0;
>         for (int a = 0; a < 3; a++) {
>             if (a == last) continue;
>             best = max(best, pts[day][a] + (day > 0 ? f(day - 1, a, pts) : 0));
>         }
>         return best;
>     }
> public:
>     int ninjaTraining(int n, vector<vector<int>>& points) { return f(n - 1, 3, points); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> prev[last] = max over a != last of points[0][a]     for last in 0..3
> for day from 1 to n-1:
>     cur[last] = max over a != last of points[day][a] + prev[a]
>     prev = cur
> return prev[3]
> ```

> [!info] Complexity
> **Time:** `O(n · 4 · 3)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int ninjaTraining(int n, vector<vector<int>>& points) {
>         array<int, 4> prev{};  // prev[last]: best total so far if the next day may not use `last`
>         for (int last = 0; last < 4; last++)
>             for (int a = 0; a < 3; a++)
>                 if (a != last) prev[last] = max(prev[last], points[0][a]);
>         for (int day = 1; day < n; day++) {
>             array<int, 4> cur{};
>             for (int last = 0; last < 4; last++)
>                 for (int a = 0; a < 3; a++)
>                     if (a != last) cur[last] = max(cur[last], points[day][a] + prev[a]);
>             prev = cur;
>         }
>         return prev[3];
>     }
> };
> ```

---
[[124-sort-ll|← Prev]] · [[00-index|All Problems]] · [[126-encode-and-decode-strings|Next →]]
