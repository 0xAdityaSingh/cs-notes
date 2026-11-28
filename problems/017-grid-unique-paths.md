---
number: 17
title: "Grid Unique Paths"
difficulty: Core
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Grid Unique Paths

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> A robot starts at the top-left cell of an `m x n` grid and wants to reach the bottom-right cell. It can only move **right** or **down**. Return the number of unique paths.

## Examples

> [!example] Example 1
> **Input:** `m = 3`, `n = 7`
> **Output:** `28`

> [!example] Example 2
> **Input:** `m = 3`, `n = 2`
> **Output:** `3`
> **Explanation:** Right→Down→Down, Down→Right→Down, Down→Down→Right.

> [!example] Example 3
> **Input:** `m = 1`, `n = 1`
> **Output:** `1`
> **Explanation:** Already at the target.

## Constraints

- `1 <= m, n <= 100`
- The answer fits in a 32-bit signed integer.

## Hints

> [!tip]- Hint 1
> The number of paths to cell `(i, j)` is the paths to the cell above plus the paths to the cell on the left.

> [!tip]- Hint 2
> Fill a DP table row by row. You only need the **previous row**, so one 1D array of size `n` is enough.

## Brute Force

> [!note]- Pseudo Code
> ```
> paths(i, j):
>     if i == m-1 and j == n-1: return 1
>     if i >= m or j >= n: return 0
>     return paths(i + 1, j) + paths(i, j + 1)
>
> return paths(0, 0)
> ```

> [!info] Complexity
> **Time:** `O(2^(m+n))` · **Space:** `O(m + n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int paths(int i, int j, int m, int n) {
>         if (i == m - 1 && j == n - 1) return 1;
>         if (i >= m || j >= n) return 0;
>         return paths(i + 1, j, m, n) + paths(i, j + 1, m, n);  // down + right
>     }
> public:
>     int uniquePaths(int m, int n) { return paths(0, 0, m, n); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> row = array of n ones      // first row: one way to each cell
> repeat m - 1 times:
>     for j from 1 to n-1:
>         row[j] = row[j] + row[j - 1]   // from above + from left
> return row[n - 1]
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int uniquePaths(int m, int n) {
>         vector<int> row(n, 1);
>         for (int i = 1; i < m; i++)
>             for (int j = 1; j < n; j++)
>                 row[j] += row[j - 1];  // row[j] still holds the value from above
>         return row[n - 1];
>     }
> };
> ```

---
[[016-longest-substring-without-repeating-characters|← Prev]] · [[00-index|All Problems]] · [[018-maximum-depth-in-bt|Next →]]
