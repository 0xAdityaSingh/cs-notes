---
number: 107
title: "Print the Matrix in Spiral Manner"
difficulty: Core
topics: [Arrays, Matrix]
tags: [dsa, arrays, matrix]
status: todo
---
# Print the Matrix in Spiral Manner

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Matrix</span>

> [!abstract] Problem
> Given an `m x n` matrix, return all its elements in **spiral order**: along the top row left to right, down the right column, back along the bottom row, up the left column, then repeat inward.

## Examples

> [!example] Example 1
> **Input:** `matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]`
> **Output:** `[1, 2, 3, 6, 9, 8, 7, 4, 5]`

> [!example] Example 2
> **Input:** `matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]`
> **Output:** `[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]`

> [!example] Example 3
> **Input:** `matrix = [[7]]`
> **Output:** `[7]`
> **Explanation:** A single cell.

## Constraints

- `1 <= m, n <= 10`
- `-100 <= matrix[i][j] <= 100`

## Hints

> [!tip]- Hint 1
> You can simulate walking: move in the current direction and turn right whenever the next cell is outside the matrix or already visited.

> [!tip]- Hint 2
> Avoid the visited grid by tracking four boundaries `top`, `bottom`, `left`, `right`. Walk one side, then move that boundary inward; check the boundaries before walking the bottom row and left column so single rows or columns aren't repeated.

## Brute Force

> [!note]- Pseudo Code
> ```
> visited = m x n false
> dir = right; (r, c) = (0, 0)
> repeat m * n times:
>     output matrix[r][c], visited[r][c] = true
>     (nr, nc) = next cell in dir
>     if (nr, nc) is outside or visited: turn right, recompute (nr, nc)
>     (r, c) = (nr, nc)
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(m·n) visited grid`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> spiralOrder(vector<vector<int>>& matrix) {
>         int m = matrix.size(), n = matrix[0].size();
>         vector<vector<bool>> visited(m, vector<bool>(n, false));
>         int dr[] = {0, 1, 0, -1}, dc[] = {1, 0, -1, 0};  // right, down, left, up
>         vector<int> out;
>         int r = 0, c = 0, d = 0;
>         for (int step = 0; step < m * n; step++) {
>             out.push_back(matrix[r][c]);
>             visited[r][c] = true;
>             int nr = r + dr[d], nc = c + dc[d];
>             if (nr < 0 || nr >= m || nc < 0 || nc >= n || visited[nr][nc]) {
>                 d = (d + 1) % 4;  // turn right
>                 nr = r + dr[d]; nc = c + dc[d];
>             }
>             r = nr; c = nc;
>         }
>         return out;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> top = 0, bottom = m-1, left = 0, right = n-1
> while top <= bottom and left <= right:
>     for c in left..right: out matrix[top][c];        top += 1
>     for r in top..bottom: out matrix[r][right];      right -= 1
>     if top <= bottom:
>         for c in right..left: out matrix[bottom][c]; bottom -= 1
>     if left <= right:
>         for r in bottom..top: out matrix[r][left];   left += 1
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(1) extra`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> spiralOrder(vector<vector<int>>& matrix) {
>         int top = 0, bottom = matrix.size() - 1, left = 0, right = matrix[0].size() - 1;
>         vector<int> out;
>         while (top <= bottom && left <= right) {
>             for (int c = left; c <= right; c++) out.push_back(matrix[top][c]);
>             top++;
>             for (int r = top; r <= bottom; r++) out.push_back(matrix[r][right]);
>             right--;
>             if (top <= bottom) {  // a row is still left
>                 for (int c = right; c >= left; c--) out.push_back(matrix[bottom][c]);
>                 bottom--;
>             }
>             if (left <= right) {  // a column is still left
>                 for (int r = bottom; r >= top; r--) out.push_back(matrix[r][left]);
>                 left++;
>             }
>         }
>         return out;
>     }
> };
> ```

---
[[106-longest-repeating-character-replacement|← Prev]] · [[00-index|All Problems]] · [[108-longest-increasing-path-in-a-matrix|Next →]]
