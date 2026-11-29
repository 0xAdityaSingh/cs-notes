---
number: 77
title: "Search in a 2D Matrix"
difficulty: Core
topics: [Binary Search, Matrix]
tags: [dsa, binary-search, matrix]
status: todo
---
# Search in a 2D Matrix

<span class="badge core">Core</span> <span class="badge topic">Binary Search</span> <span class="badge topic">Matrix</span>

> [!abstract] Problem
> You're given an `m x n` integer matrix where **each row is sorted** in ascending order and the **first value of each row is greater than the last value of the previous row**. Return `true` if `target` is in the matrix.

## Examples

> [!example] Example 1
> **Input:** `matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]`, `target = 3`
> **Output:** `true`

> [!example] Example 2
> **Input:** `matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]`, `target = 13`
> **Output:** `false`

> [!example] Example 3
> **Input:** `matrix = [[1]]`, `target = 2`
> **Output:** `false`
> **Explanation:** A single cell that doesn't match.

## Constraints

- `1 <= m, n <= 100`
- `-10^4 <= matrix[i][j], target <= 10^4`

## Hints

> [!tip]- Hint 1
> Because of the two ordering rules, reading the rows one after another gives a single **sorted list** of `m · n` values.

> [!tip]- Hint 2
> Binary search over indices `0 … m·n − 1` and map index `k` to cell `(k / n, k % n)`.

## Brute Force

> [!note]- Pseudo Code
> ```
> for each row:
>     for each value in row:
>         if value == target: return true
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
>             for (int v : row)
>                 if (v == target) return true;
>         return false;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lo = 0, hi = m·n - 1
> while lo <= hi:
>     mid = (lo + hi) / 2
>     v = matrix[mid / n][mid % n]
>     if v == target: return true
>     if v < target: lo = mid + 1 else: hi = mid - 1
> return false
> ```

> [!info] Complexity
> **Time:** `O(log(m·n))` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool searchMatrix(vector<vector<int>>& matrix, int target) {
>         int m = matrix.size(), n = matrix[0].size();
>         int lo = 0, hi = m * n - 1;
>         while (lo <= hi) {
>             int mid = lo + (hi - lo) / 2;
>             int v = matrix[mid / n][mid % n];   // flattened index -> cell
>             if (v == target) return true;
>             if (v < target) lo = mid + 1;
>             else hi = mid - 1;
>         }
>         return false;
>     }
> };
> ```

---
[[076-n-queen|← Prev]] · [[00-index|All Problems]] · [[078-merge-k-sorted-lists|Next →]]
