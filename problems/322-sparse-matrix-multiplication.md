---
number: 322
title: "Sparse Matrix Multiplication"
difficulty: Core
topics: [Arrays, Matrix]
tags: [dsa, arrays, matrix]
status: todo
---
# Sparse Matrix Multiplication

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Matrix</span>

> [!abstract] Problem
> Given two **sparse** matrices `mat1` (`m x k`) and `mat2` (`k x n`), return their product `mat1 × mat2`.
> - Most entries are `0`, so a good solution should skip work on zeros.

## Examples

> [!example] Example 1
> **Input:** `mat1 = [[1,0,0],[-1,0,3]]`, `mat2 = [[7,0,0],[0,0,0],[0,0,1]]`
> **Output:** `[[7,0,0],[-7,0,3]]`
> **Explanation:** Row 2: `-1·7 = -7` in column 0 and `3·1 = 3` in column 2.

> [!example] Example 2
> **Input:** `mat1 = [[0]]`, `mat2 = [[0]]`
> **Output:** `[[0]]`

> [!example] Example 3
> **Input:** `mat1 = [[1,2]]`, `mat2 = [[3],[4]]`
> **Output:** `[[11]]`
> **Explanation:** `1·3 + 2·4 = 11`.

## Constraints

- `1 <= m, n, k <= 100`
- `-100 <= mat1[i][j], mat2[i][j] <= 100`

## Hints

> [!tip]- Hint 1
> `result[i][j] = Σ mat1[i][t] · mat2[t][j]`. When `mat1[i][t]` is zero, that whole term contributes nothing for every `j`.

> [!tip]- Hint 2
> Loop `i`, then `t`, and skip when `mat1[i][t] == 0`; otherwise add `mat1[i][t] · mat2[t][j]` into every `result[i][j]`. For very sparse inputs, precompute the non-zero entries of each row of `mat2` too.

## Brute Force

> [!note]- Pseudo Code
> ```
> result = m x n zeros
> for i in 0..m-1:
>     for j in 0..n-1:
>         for t in 0..k-1:
>             result[i][j] += mat1[i][t] * mat2[t][j]
> return result
> ```

> [!info] Complexity
> **Time:** `O(m·k·n)` · **Space:** `O(1) extra`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> multiply(vector<vector<int>>& mat1, vector<vector<int>>& mat2) {
>         int m = mat1.size(), k = mat2.size(), n = mat2[0].size();
>         vector<vector<int>> res(m, vector<int>(n, 0));
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++)
>                 for (int t = 0; t < k; t++)  // multiplies zeros too
>                     res[i][j] += mat1[i][t] * mat2[t][j];
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> nz2[t] = list of (j, mat2[t][j]) where mat2[t][j] != 0
> result = m x n zeros
> for i in 0..m-1:
>     for t in 0..k-1:
>         if mat1[i][t] == 0: continue
>         for (j, v) in nz2[t]:
>             result[i][j] += mat1[i][t] * v
> return result
> ```

> [!info] Complexity
> **Time:** `O(m·k + nnz(mat1)·(non-zeros per row of mat2))` · **Space:** `O(nnz(mat2))`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> multiply(vector<vector<int>>& mat1, vector<vector<int>>& mat2) {
>         int m = mat1.size(), k = mat2.size(), n = mat2[0].size();
>         vector<vector<pair<int, int>>> nz2(k);  // non-zero entries of each row of mat2
>         for (int t = 0; t < k; t++)
>             for (int j = 0; j < n; j++)
>                 if (mat2[t][j]) nz2[t].push_back({j, mat2[t][j]});
>         vector<vector<int>> res(m, vector<int>(n, 0));
>         for (int i = 0; i < m; i++)
>             for (int t = 0; t < k; t++) {
>                 if (!mat1[i][t]) continue;  // skip zero terms
>                 for (auto [j, v] : nz2[t]) res[i][j] += mat1[i][t] * v;
>             }
>         return res;
>     }
> };
> ```

---
[[321-frog-jump|← Prev]] · [[00-index|All Problems]] · [[323-correct-bst-with-two-nodes-swapped|Next →]]
