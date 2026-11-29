---
number: 321
title: "Frog Jump"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Frog Jump

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> A frog stands on stair `0` of a staircase with `n` stairs; `heights[i]` is the height of stair `i`. From stair `i` the frog can jump to stair `i + 1` or `i + 2`, and a jump from `i` to `j` costs `|heights[i] - heights[j]|` energy.
>
> Return the **minimum total energy** needed to reach stair `n - 1`.

## Examples

> [!example] Example 1
> **Input:** `heights = [10, 20, 30, 10]`
> **Output:** `20`
> **Explanation:** Jump 0 → 1 (cost 10), then 1 → 3 (cost 10).

> [!example] Example 2
> **Input:** `heights = [30, 10, 60, 10, 60, 50]`
> **Output:** `40`
> **Explanation:** 0 → 2 (30), 2 → 4 (0), 4 → 5 (10).

> [!example] Example 3
> **Input:** `heights = [7]`
> **Output:** `0`
> **Explanation:** The frog is already on the last stair.

## Constraints

- `1 <= n <= 10^5`
- `0 <= heights[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> The cheapest way to reach stair `i` comes from either stair `i - 1` or stair `i - 2`, whichever gives the smaller total.

> [!tip]- Hint 2
> Let `dp[i]` = minimum energy to reach stair `i`. You only ever need the previous two values, so two variables are enough.

## Brute Force

> [!note]- Pseudo Code
> ```
> cost(i):                       // min energy to reach stair i
>     if i == 0: return 0
>     one = cost(i - 1) + |h[i] - h[i-1]|
>     two = (i > 1) ? cost(i - 2) + |h[i] - h[i-2]| : infinity
>     return min(one, two)
> return cost(n - 1)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int cost(const vector<int>& h, int i) {
>         if (i == 0) return 0;
>         int one = cost(h, i - 1) + abs(h[i] - h[i - 1]);
>         int two = i > 1 ? cost(h, i - 2) + abs(h[i] - h[i - 2]) : INT_MAX;  // recomputes the same stairs
>         return min(one, two);
>     }
> public:
>     int frogJump(vector<int>& heights) { return cost(heights, heights.size() - 1); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> prev2 = 0, prev1 = 0          // dp[i-2], dp[i-1]
> for i from 1 to n-1:
>     one = prev1 + |h[i] - h[i-1]|
>     two = (i > 1) ? prev2 + |h[i] - h[i-2]| : infinity
>     prev2 = prev1
>     prev1 = min(one, two)
> return prev1
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int frogJump(vector<int>& heights) {
>         int prev2 = 0, prev1 = 0;  // best cost to reach stairs i-2 and i-1
>         for (int i = 1; i < (int)heights.size(); i++) {
>             int one = prev1 + abs(heights[i] - heights[i - 1]);
>             int two = i > 1 ? prev2 + abs(heights[i] - heights[i - 2]) : INT_MAX;
>             prev2 = prev1;
>             prev1 = min(one, two);
>         }
>         return prev1;
>     }
> };
> ```

---
[[320-dot-product-of-two-sparse-vectors|← Prev]] · [[00-index|All Problems]] · [[322-sparse-matrix-multiplication|Next →]]
