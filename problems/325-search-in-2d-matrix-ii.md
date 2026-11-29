---
number: 325
title: "Search in 2D Matrix - II"
difficulty: Core
topics: [Binary Search, Matrix]
tags: [dsa, binary-search, matrix]
status: todo
---
# Search in 2D Matrix - II

<span class="badge core">Core</span> <span class="badge topic">Binary Search</span> <span class="badge topic">Matrix</span>

> [!abstract] Problem
> Given an `m x n` matrix where **each row is sorted** left to right and **each column is sorted** top to bottom, return `true` if `target` is in the matrix.
> - Unlike Search in 2D Matrix I, a row's first value can be smaller than the previous row's last value.

## Examples

> [!example] Example 1
> **Input:** `matrix = [[1,4,7,11,15],[2,5,8,12,19],[3,6,9,16,22],[10,13,14,17,24],[18,21,23,26,30]]`, `target = 5`
> **Output:** `true`

> [!example] Example 2
> **Input:** same matrix, `target = 20`
> **Output:** `false`

> [!example] Example 3
> **Input:** `matrix = [[-5]]`, `target = -5`
> **Output:** `true`

## Constraints

- `1 <= m, n <= 300`
- `-10^9 <= matrix[i][j], target <= 10^9`
- Rows and columns are sorted ascending.

## Hints

> [!tip]- Hint 1
> Start at a corner where one direction increases and the other decreases: the **top-right** corner.

> [!tip]- Hint 2
> At `(r, c)`: if the value is too big, column `c` is useless below too, so move left; if too small, row `r` is useless, so move down. Each step discards a row or a column.

## Brute Force

> [!note]- Pseudo Code
> ```
> for each cell (i, j):
>     if matrix[i][j] == target: return true
> return false
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool searchMatrix(vector<vector<int>>& matrix, int target) {
>         for (auto& row : matrix)
>             for (int x : row)
>                 if (x == target) return true;
>         return false;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> r = 0, c = n - 1
> while r < m and c >= 0:
>     if matrix[r][c] == target: return true
>     if matrix[r][c] > target: c -= 1    // everything below in this column is bigger
>     else: r += 1                        // everything left in this row is smaller
> return false
> ```

> [!info] Complexity
> **Time:** `O(m + n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool searchMatrix(vector<vector<int>>& matrix, int target) {
>         int r = 0, c = (int)matrix[0].size() - 1;
>         while (r < (int)matrix.size() && c >= 0) {  // start top-right
>             if (matrix[r][c] == target) return true;
>             if (matrix[r][c] > target) c--;
>             else r++;
>         }
>         return false;
>     }
> };
> ```

---
[[324-rotate-string|← Prev]] · [[00-index|All Problems]] · [[326-shortest-distance-from-all-buildings|Next →]]
