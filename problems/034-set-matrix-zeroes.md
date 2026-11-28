---
number: 34
title: "Set Matrix Zeroes"
difficulty: Core
topics: [Arrays, Matrix]
tags: [dsa, arrays, matrix]
status: todo
---
# Set Matrix Zeroes

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Matrix</span>

> [!abstract] Problem
> Given an `m x n` integer matrix, if an element is `0`, set its **entire row and column** to `0`. Do it **in place**.

## Examples

> [!example] Example 1
> **Input:** `matrix = [[1,1,1], [1,0,1], [1,1,1]]`
> **Output:** `[[1,0,1], [0,0,0], [1,0,1]]`

> [!example] Example 2
> **Input:** `matrix = [[0,1,2,0], [3,4,5,2], [1,3,1,5]]`
> **Output:** `[[0,0,0,0], [0,4,5,0], [0,3,1,0]]`

> [!example] Example 3
> **Input:** `matrix = [[1]]`
> **Output:** `[[1]]`
> **Explanation:** No zeros.

## Constraints

- `1 <= m, n <= 200`
- `-2^31 <= matrix[i][j] <= 2^31 - 1`

## Hints

> [!tip]- Hint 1
> If you zero things out as you scan, the new zeros trigger more zeroing. First **record** which rows and columns need clearing.

> [!tip]- Hint 2
> Use the **first row and first column** of the matrix itself as those markers. Keep one extra flag for whether column 0 itself needs clearing.

## Brute Force

> [!note]- Pseudo Code
> ```
> zeroRow = array of m false, zeroCol = array of n false
> for each cell (i, j):
>     if matrix[i][j] == 0: zeroRow[i] = true, zeroCol[j] = true
> for each cell (i, j):
>     if zeroRow[i] or zeroCol[j]: matrix[i][j] = 0
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(m + n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     void setZeroes(vector<vector<int>>& matrix) {
>         int m = matrix.size(), n = matrix[0].size();
>         vector<bool> zeroRow(m, false), zeroCol(n, false);
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++)
>                 if (matrix[i][j] == 0) zeroRow[i] = zeroCol[j] = true;
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++)
>                 if (zeroRow[i] || zeroCol[j]) matrix[i][j] = 0;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> col0 = false
> for each cell (i, j):
>     if matrix[i][j] == 0:
>         matrix[i][0] = 0                 // mark row i
>         if j == 0: col0 = true
>         else: matrix[0][j] = 0           // mark column j
> for i from m-1 down to 0:
>     for j from n-1 down to 1:
>         if matrix[i][0] == 0 or matrix[0][j] == 0: matrix[i][j] = 0
>     if col0: matrix[i][0] = 0
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     void setZeroes(vector<vector<int>>& matrix) {
>         int m = matrix.size(), n = matrix[0].size();
>         bool col0 = false;  // matrix[0][0] marks row 0, so column 0 needs its own flag
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++)
>                 if (matrix[i][j] == 0) {
>                     matrix[i][0] = 0;
>                     if (j == 0) col0 = true;
>                     else matrix[0][j] = 0;
>                 }
>         // go bottom-up, right-to-left so the markers are read before they're overwritten
>         for (int i = m - 1; i >= 0; i--) {
>             for (int j = n - 1; j >= 1; j--)
>                 if (matrix[i][0] == 0 || matrix[0][j] == 0) matrix[i][j] = 0;
>             if (col0) matrix[i][0] = 0;
>         }
>     }
> };
> ```

---
[[033-kth-smallest-and-largest-element-in-bst|← Prev]] · [[00-index|All Problems]] · [[035-longest-increasing-subsequence|Next →]]
