---
number: 343
title: "Minimum Cost to Cut a Stick"
difficulty: Pro
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Minimum Cost to Cut a Stick

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> A wooden stick of length `n` is marked at positions `0..n`. You must make cuts at every position in `cuts`, **in any order you choose**. Each cut costs the **length of the piece being cut**.
>
> Return the **minimum total cost** to make all the cuts.

## Examples

> [!example] Example 1
> **Input:** `n = 7`, `cuts = [1, 3, 4, 5]`
> **Output:** `16`
> **Explanation:** Cut at 3 (7), then 5 (4), then 1 (3), then 4 (2): `7 + 4 + 3 + 2 = 16`. Cutting in the given order costs 20.

> [!example] Example 2
> **Input:** `n = 9`, `cuts = [5, 6, 1, 4, 2]`
> **Output:** `22`
> **Explanation:** Ordering `[4, 6, 5, 2, 1]` reaches the minimum of 22.

> [!example] Example 3
> **Input:** `n = 10`, `cuts = [5]`
> **Output:** `10`
> **Explanation:** A single cut always costs the full length.

## Constraints

- `2 <= n <= 10^6`
- `1 <= cuts.length <= min(n - 1, 100)`
- `1 <= cuts[i] <= n - 1`, all distinct.

## Hints

> [!tip]- Hint 1
> Sort the cuts and add the ends `0` and `n`. The cost of finishing a segment between two marks doesn't depend on what happens outside it.

> [!tip]- Hint 2
> Let `dp[i][j]` be the cheapest way to make every cut strictly between marks `i` and `j`. Try each cut `k` between them as the **first** cut: `dp[i][j] = (c[j] - c[i]) + min(dp[i][k] + dp[k][j])`.

## Brute Force

> [!note]- Pseudo Code
> ```
> c = [0] + sorted(cuts) + [n]
> cost(i, j):                       // all cuts strictly between c[i] and c[j]
>     if j - i <= 1: return 0
>     return (c[j] - c[i]) + min over i < k < j of cost(i, k) + cost(k, j)
> return cost(0, len(c) - 1)
> ```

> [!info] Complexity
> **Time:** `Exponential` · **Space:** `O(m) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int cost(const vector<int>& c, int i, int j) {
>         if (j - i <= 1) return 0;
>         int best = INT_MAX;
>         for (int k = i + 1; k < j; k++)  // cut c[k] first; recomputes overlapping intervals
>             best = min(best, cost(c, i, k) + cost(c, k, j));
>         return best + (c[j] - c[i]);
>     }
> public:
>     int minCost(int n, vector<int>& cuts) {
>         vector<int> c = cuts;
>         c.push_back(0); c.push_back(n);
>         sort(c.begin(), c.end());
>         return cost(c, 0, c.size() - 1);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> c = [0] + sorted(cuts) + [n], m = len(c)
> dp = m x m zeros
> for gap from 2 to m-1:
>     for i from 0 to m-1-gap:
>         j = i + gap
>         dp[i][j] = (c[j] - c[i]) + min over i < k < j of dp[i][k] + dp[k][j]
> return dp[0][m-1]
> ```

> [!info] Complexity
> **Time:** `O(m³) where m = number of cuts` · **Space:** `O(m²)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minCost(int n, vector<int>& cuts) {
>         vector<int> c = cuts;
>         c.push_back(0); c.push_back(n);
>         sort(c.begin(), c.end());
>         int m = c.size();
>         vector<vector<int>> dp(m, vector<int>(m, 0));
>         for (int gap = 2; gap < m; gap++)
>             for (int i = 0; i + gap < m; i++) {
>                 int j = i + gap, best = INT_MAX;
>                 for (int k = i + 1; k < j; k++) best = min(best, dp[i][k] + dp[k][j]);
>                 dp[i][j] = best + (c[j] - c[i]);  // shorter intervals are already solved
>             }
>         return dp[0][m - 1];
>     }
> };
> ```

---
[[342-count-number-of-nice-subarrays|← Prev]] · [[00-index|All Problems]] · [[344-moving-average-from-data-stream|Next →]]
