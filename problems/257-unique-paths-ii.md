---
number: 257
title: "Unique Paths II"
difficulty: Pro
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Unique Paths II

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> A robot starts at the top-left of an `m x n` grid and moves only **right** or **down** to reach the bottom-right. Some cells are obstacles (`1`); empty cells are `0`. The robot can't enter an obstacle.
>
> Return the number of unique paths.

## Examples

> [!example] Example 1
> **Input:** `grid = [[0,0,0],[0,1,0],[0,0,0]]`
> **Output:** `2`
> **Explanation:** Go around the centre obstacle either above or to the left.

> [!example] Example 2
> **Input:** `grid = [[0,1],[0,0]]`
> **Output:** `1`
> **Explanation:** Only down, then right.

> [!example] Example 3
> **Input:** `grid = [[1]]`
> **Output:** `0`
> **Explanation:** The start itself is blocked.

## Constraints

- `1 <= m, n <= 100`
- `grid[i][j]` is `0` or `1`
- The answer fits in a 32-bit integer.

## Hints

> [!tip]- Hint 1
> Paths into a cell = paths into the cell above + paths into the cell to the left, but obstacle cells have **zero** paths.

> [!tip]- Hint 2
> Fill one row array left to right, row by row: set `dp[j] = 0` on obstacles, otherwise `dp[j] += dp[j−1]`.

## Brute Force

> [!note]- Pseudo Code
> ```
> paths(i, j):
>     if i >= m or j >= n or grid[i][j] == 1: return 0
>     if (i, j) is the bottom-right: return 1
>     return paths(i + 1, j) + paths(i, j + 1)
> return paths(0, 0)
> ```

> [!info] Complexity
> **Time:** `O(2^(m+n))` · **Space:** `O(m + n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int paths(vector<vector<int>>& g, int i, int j) {
>         int m = g.size(), n = g[0].size();
>         if (i >= m || j >= n || g[i][j] == 1) return 0;
>         if (i == m - 1 && j == n - 1) return 1;
>         return paths(g, i + 1, j) + paths(g, i, j + 1);  // down + right, no memo
>     }
> public:
>     int uniquePathsWithObstacles(vector<vector<int>>& obstacleGrid) { return paths(obstacleGrid, 0, 0); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp = array of n zeros, dp[0] = 1
> for each row i:
>     for j from 0 to n-1:
>         if grid[i][j] == 1: dp[j] = 0
>         else if j > 0: dp[j] += dp[j - 1]
> return dp[n - 1]
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int uniquePathsWithObstacles(vector<vector<int>>& obstacleGrid) {
>         int n = obstacleGrid[0].size();
>         vector<long long> dp(n, 0);
>         dp[0] = 1;
>         for (auto& row : obstacleGrid)
>             for (int j = 0; j < n; j++) {
>                 if (row[j] == 1) dp[j] = 0;          // nothing passes through an obstacle
>                 else if (j > 0) dp[j] += dp[j - 1];  // from above (old dp[j]) + from the left
>             }
>         return dp[n - 1];
>     }
> };
> ```

---
[[256-combination-sum-iii|← Prev]] · [[00-index|All Problems]] · [[258-candy|Next →]]
