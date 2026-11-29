---
number: 310
title: "Candy Crush"
difficulty: Core
topics: [Arrays, Matrix, Simulation]
tags: [dsa, arrays, matrix, simulation]
status: todo
---
# Candy Crush

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Matrix</span> <span class="badge topic">Simulation</span>

> [!abstract] Problem
> An `m x n` `board` holds candies: `board[i][j] > 0` is a candy type and `0` is an empty cell. Repeat until the board is **stable**:
> 1. Find every candy that is part of **three or more** equal candies in a row **horizontally or vertically**, and crush all of them **at the same time** (set to `0`).
> 2. Let candies **fall**: in each column, candies drop down to fill empty cells below them.
>
> Return the stable board.

## Examples

> [!example] Example 1
> **Input:** `board = [[1,3,5,5,2], [3,4,3,3,1], [3,2,4,5,2], [2,4,4,5,5], [1,4,4,1,1]]`
> **Output:** `[[1,3,0,0,0], [3,4,0,5,2], [3,2,0,3,1], [2,4,0,5,2], [1,4,3,1,1]]`
> **Explanation:** Several rounds of crushing and dropping.

> [!example] Example 2
> **Input:** `board = [[1,1,1], [2,3,4], [5,6,7]]`
> **Output:** `[[0,0,0], [2,3,4], [5,6,7]]`
> **Explanation:** The top row is crushed; nothing is above it to fall.

> [!example] Example 3
> **Input:** `board = [[2,1,2], [3,1,3], [4,1,2]]`
> **Output:** `[[2,0,2], [3,0,3], [4,0,2]]`
> **Explanation:** The middle column is crushed vertically.

## Constraints

- `3 <= m, n <= 50`
- `1 <= board[i][j] <= 2000` or `0`

## Hints

> [!tip]- Hint 1
> Crushes in one round must be simultaneous, so first **mark** everything to crush, then clear. A cell can be in a horizontal and a vertical run at once.

> [!tip]- Hint 2
> Mark by scanning every horizontal and vertical window of three equal non-zero cells. To drop a column, walk from the bottom with a write pointer, copying non-zero cells down and zero-filling the rest.

## Brute Force

> [!note]- Pseudo Code
> ```
> loop:
>     crush = empty set
>     for every non-empty cell (i, j):
>         count equal cells extending left+right; if run >= 3: add (i, j)
>         count equal cells extending up+down;    if run >= 3: add (i, j)
>     if crush empty: return board
>     set every cell in crush to 0
>     for each column: rebuild it with non-zero cells at the bottom
> ```

> [!info] Complexity
> **Time:** `O((m·n)·(m+n)) per round` · **Space:** `O(m·n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> candyCrush(vector<vector<int>>& board) {
>         int m = board.size(), n = board[0].size();
>         while (true) {
>             vector<pair<int, int>> crush;
>             for (int i = 0; i < m; i++)
>                 for (int j = 0; j < n; j++) {
>                     int v = board[i][j];
>                     if (!v) continue;
>                     int l = j, r = j, u = i, d = i;  // measure runs through (i, j)
>                     while (l > 0 && board[i][l - 1] == v) l--;
>                     while (r + 1 < n && board[i][r + 1] == v) r++;
>                     while (u > 0 && board[u - 1][j] == v) u--;
>                     while (d + 1 < m && board[d + 1][j] == v) d++;
>                     if (r - l + 1 >= 3 || d - u + 1 >= 3) crush.push_back({i, j});
>                 }
>             if (crush.empty()) return board;
>             for (auto [i, j] : crush) board[i][j] = 0;
>             for (int j = 0; j < n; j++) {
>                 vector<int> col;
>                 for (int i = 0; i < m; i++) if (board[i][j]) col.push_back(board[i][j]);
>                 int zeros = m - col.size();
>                 for (int i = 0; i < m; i++) board[i][j] = i < zeros ? 0 : col[i - zeros];
>             }
>         }
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> loop:
>     found = false
>     for every horizontal window of 3 equal non-zero |values|: mark them negative, found = true
>     for every vertical window of 3 equal non-zero |values|:   mark them negative, found = true
>     if not found: return board
>     for each column: write = bottom
>         for i from bottom to top: if board[i][j] > 0: board[write--][j] = board[i][j]
>         fill rows above write with 0
> ```

> [!info] Complexity
> **Time:** `O(m · n) per round` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> candyCrush(vector<vector<int>>& board) {
>         int m = board.size(), n = board[0].size();
>         while (true) {
>             bool found = false;
>             for (int i = 0; i < m; i++)
>                 for (int j = 0; j + 2 < n; j++) {
>                     int v = abs(board[i][j]);  // negative = marked, still counts as its type
>                     if (v && v == abs(board[i][j + 1]) && v == abs(board[i][j + 2])) {
>                         board[i][j] = board[i][j + 1] = board[i][j + 2] = -v;
>                         found = true;
>                     }
>                 }
>             for (int i = 0; i + 2 < m; i++)
>                 for (int j = 0; j < n; j++) {
>                     int v = abs(board[i][j]);
>                     if (v && v == abs(board[i + 1][j]) && v == abs(board[i + 2][j])) {
>                         board[i][j] = board[i + 1][j] = board[i + 2][j] = -v;
>                         found = true;
>                     }
>                 }
>             if (!found) return board;
>             for (int j = 0; j < n; j++) {  // drop: keep positives, packed at the bottom
>                 int write = m - 1;
>                 for (int i = m - 1; i >= 0; i--)
>                     if (board[i][j] > 0) board[write--][j] = board[i][j];
>                 while (write >= 0) board[write--][j] = 0;
>             }
>         }
>     }
> };
> ```

---
[[309-split-array-largest-sum|← Prev]] · [[00-index|All Problems]] · [[311-count-palindromic-subsequences|Next →]]
