---
number: 286
title: "Minimum Falling Path Sum"
difficulty: Core
topics: [Dynamic Programming, Matrix]
tags: [dsa, dynamic-programming, matrix]
status: todo
---
# Minimum Falling Path Sum

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Matrix</span>

> [!abstract] Problem
> Given an `n x n` integer matrix, return the minimum sum of a **falling path**. A falling path starts at any cell in the first row and, from cell `(r, c)`, moves to `(r + 1, c - 1)`, `(r + 1, c)` or `(r + 1, c + 1)` until it reaches the last row.

## Examples

> [!example] Example 1
> **Input:** `matrix = [[2, 1, 3], [6, 5, 4], [7, 8, 9]]`
> **Output:** `13`
> **Explanation:** Two paths reach 13: `1 → 5 → 7` and `1 → 4 → 8`.

> [!example] Example 2
> **Input:** `matrix = [[-19, 57], [-40, -5]]`
> **Output:** `-59`
> **Explanation:** `-19 → -40`.

> [!example] Example 3
> **Input:** `matrix = [[5]]`
> **Output:** `5`
> **Explanation:** A single cell.

## Constraints

- `1 <= n <= 100`
- `-100 <= matrix[i][j] <= 100`

## Hints

> [!tip]- Hint 1
> From each cell the path can go to three cells below. Trying every path from every starting cell is exponential.

> [!tip]- Hint 2
> Let `dp[r][c]` be the best path sum ending at `(r, c)`: `matrix[r][c] + min(dp[r-1][c-1], dp[r-1][c], dp[r-1][c+1])`. You only need the previous row.

## Brute Force

> [!note]- Pseudo Code
> ```
> best(r, c):                 // min falling sum starting at (r, c)
>     if c out of range: return infinity
>     if r == n - 1: return matrix[r][c]
>     return matrix[r][c] + min(best(r+1, c-1), best(r+1, c), best(r+1, c+1))
> return min over c of best(0, c)
> ```

> [!info] Complexity
> **Time:** `O(n · 3ⁿ)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int best(vector<vector<int>>& m, int r, int c) {
>         int n = m.size();
>         if (c < 0 || c >= n) return INT_MAX;
>         if (r == n - 1) return m[r][c];
>         int down = min({best(m, r + 1, c - 1), best(m, r + 1, c), best(m, r + 1, c + 1)});  // tries every path
>         return m[r][c] + down;
>     }
> public:
>     int minFallingPathSum(vector<vector<int>>& matrix) {
>         int ans = INT_MAX;
>         for (int c = 0; c < (int)matrix.size(); c++) ans = min(ans, best(matrix, 0, c));
>         return ans;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> prev = matrix[0]
> for r from 1 to n-1:
>     cur[c] = matrix[r][c] + min(prev[c-1], prev[c], prev[c+1])   (skip out-of-range)
>     prev = cur
> return min(prev)
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minFallingPathSum(vector<vector<int>>& matrix) {
>         int n = matrix.size();
>         vector<int> prev = matrix[0], cur(n);
>         for (int r = 1; r < n; r++) {
>             for (int c = 0; c < n; c++) {
>                 int best = prev[c];
>                 if (c > 0) best = min(best, prev[c - 1]);
>                 if (c + 1 < n) best = min(best, prev[c + 1]);
>                 cur[c] = matrix[r][c] + best;
>             }
>             swap(prev, cur);
>         }
>         return *min_element(prev.begin(), prev.end());
>     }
> };
> ```

---
[[285-maximum-product-of-three-numbers|← Prev]] · [[00-index|All Problems]] · [[287-find-the-position-of-a-substring-within-a-string|Next →]]
