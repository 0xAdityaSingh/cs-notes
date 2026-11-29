---
number: 70
title: "Rotate Matrix by 90 Degrees"
difficulty: Core
topics: [Arrays, Matrix]
tags: [dsa, arrays, matrix]
status: todo
---
# Rotate Matrix by 90 Degrees

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Matrix</span>

> [!abstract] Problem
> Given an `n x n` matrix, rotate it **90 degrees clockwise**. Do it **in place** if you can, without allocating another matrix.

## Examples

> [!example] Example 1
> **Input:** `matrix = [[1,2,3], [4,5,6], [7,8,9]]`
> **Output:** `[[7,4,1], [8,5,2], [9,6,3]]`
> **Explanation:** The first column, read bottom-up, becomes the first row.

> [!example] Example 2
> **Input:** `matrix = [[5,1,9,11], [2,4,8,10], [13,3,6,7], [15,14,12,16]]`
> **Output:** `[[15,13,2,5], [14,3,4,1], [12,6,8,9], [16,7,10,11]]`

> [!example] Example 3
> **Input:** `matrix = [[1]]`
> **Output:** `[[1]]`
> **Explanation:** A 1 x 1 matrix doesn't change.

## Constraints

- `1 <= n <= 20`
- `-1000 <= matrix[i][j] <= 1000`

## Hints

> [!tip]- Hint 1
> After rotation, the element at `(i, j)` ends up at `(j, n - 1 - i)`. Writing into a copy is easy; doing it in place is the interesting part.

> [!tip]- Hint 2
> A clockwise rotation equals a **transpose** (swap `(i, j)` with `(j, i)`) followed by **reversing each row**. Both steps work in place.

## Brute Force

> [!note]- Pseudo Code
> ```
> rotated = new n x n matrix
> for i, j: rotated[j][n - 1 - i] = matrix[i][j]
> copy rotated back into matrix
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n²)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     void rotate(vector<vector<int>>& matrix) {
>         int n = matrix.size();
>         vector<vector<int>> rotated(n, vector<int>(n));
>         for (int i = 0; i < n; i++)
>             for (int j = 0; j < n; j++)
>                 rotated[j][n - 1 - i] = matrix[i][j];
>         matrix = rotated;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> for i from 0 to n-1:
>     for j from i+1 to n-1: swap(matrix[i][j], matrix[j][i])   // transpose
> for each row: reverse(row)
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     void rotate(vector<vector<int>>& matrix) {
>         int n = matrix.size();
>         for (int i = 0; i < n; i++)
>             for (int j = i + 1; j < n; j++)
>                 swap(matrix[i][j], matrix[j][i]);   // transpose
>         for (auto& row : matrix) reverse(row.begin(), row.end());
>     }
> };
> ```

---
[[069-serialize-and-de-serialize-bt|← Prev]] · [[00-index|All Problems]] · [[071-cheapest-flight-within-k-stops|Next →]]
