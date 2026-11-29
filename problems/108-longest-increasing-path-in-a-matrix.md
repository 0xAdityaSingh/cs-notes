---
number: 108
title: "Longest Increasing Path in a Matrix"
difficulty: Pro
topics: [Dynamic Programming, DFS, Matrix]
tags: [dsa, dynamic-programming, dfs, matrix]
status: todo
---
# Longest Increasing Path in a Matrix

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">DFS</span> <span class="badge topic">Matrix</span>

> [!abstract] Problem
> Given an `m x n` integer matrix, return the length of the **longest strictly increasing path**. From each cell you can move up, down, left or right (no diagonals, no wrapping around).

## Examples

> [!example] Example 1
> **Input:** `matrix = [[9, 9, 4], [6, 6, 8], [2, 1, 1]]`
> **Output:** `4`
> **Explanation:** `1 → 2 → 6 → 9`.

> [!example] Example 2
> **Input:** `matrix = [[3, 4, 5], [3, 2, 6], [2, 2, 1]]`
> **Output:** `4`
> **Explanation:** `3 → 4 → 5 → 6`.

> [!example] Example 3
> **Input:** `matrix = [[1]]`
> **Output:** `1`
> **Explanation:** A single cell.

## Constraints

- `1 <= m, n <= 200`
- `0 <= matrix[i][j] <= 2^31 - 1`

## Hints

> [!tip]- Hint 1
> From every cell, DFS into strictly larger neighbours and take the longest path. No visited set is needed: a strictly increasing path can never come back to a cell.

> [!tip]- Hint 2
> The longest path starting at a cell is the same no matter how you reached it, so **memoise** `best[r][c]`. Each cell is then computed once.

## Brute Force

> [!note]- Pseudo Code
> ```
> longest(r, c):
>     best = 1
>     for each neighbour (nr, nc) with matrix[nr][nc] > matrix[r][c]:
>         best = max(best, 1 + longest(nr, nc))
>     return best
> return max over all cells of longest(r, c)
> ```

> [!info] Complexity
> **Time:** `Exponential in the worst case` · **Space:** `O(m·n) recursion depth`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int m, n;
>     int longest(vector<vector<int>>& g, int r, int c) {
>         static const int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         int best = 1;
>         for (int k = 0; k < 4; k++) {
>             int nr = r + dr[k], nc = c + dc[k];
>             if (nr >= 0 && nr < m && nc >= 0 && nc < n && g[nr][nc] > g[r][c])
>                 best = max(best, 1 + longest(g, nr, nc));  // recomputed every time we arrive here
>         }
>         return best;
>     }
> public:
>     int longestIncreasingPath(vector<vector<int>>& matrix) {
>         m = matrix.size(); n = matrix[0].size();
>         int best = 0;
>         for (int r = 0; r < m; r++)
>             for (int c = 0; c < n; c++) best = max(best, longest(matrix, r, c));
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> memo = m x n zeros
> longest(r, c):
>     if memo[r][c] > 0: return memo[r][c]
>     best = 1
>     for each neighbour (nr, nc) with matrix[nr][nc] > matrix[r][c]:
>         best = max(best, 1 + longest(nr, nc))
>     memo[r][c] = best
>     return best
> return max over all cells of longest(r, c)
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(m·n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     int m, n;
>     vector<vector<int>> memo;
>     int longest(vector<vector<int>>& g, int r, int c) {
>         if (memo[r][c]) return memo[r][c];
>         static const int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         int best = 1;
>         for (int k = 0; k < 4; k++) {
>             int nr = r + dr[k], nc = c + dc[k];
>             if (nr >= 0 && nr < m && nc >= 0 && nc < n && g[nr][nc] > g[r][c])
>                 best = max(best, 1 + longest(g, nr, nc));
>         }
>         return memo[r][c] = best;  // each cell solved once
>     }
> public:
>     int longestIncreasingPath(vector<vector<int>>& matrix) {
>         m = matrix.size(); n = matrix[0].size();
>         memo.assign(m, vector<int>(n, 0));
>         int best = 0;
>         for (int r = 0; r < m; r++)
>             for (int c = 0; c < n; c++) best = max(best, longest(matrix, r, c));
>         return best;
>     }
> };
> ```

---
[[107-print-the-matrix-in-spiral-manner|← Prev]] · [[00-index|All Problems]] · [[109-dijkstras-algorithm|Next →]]
