---
number: 317
title: "Distance of Nearest Cell Having One"
difficulty: Core
topics: [Graphs, BFS, Matrix]
tags: [dsa, graphs, bfs, matrix]
status: todo
---
# Distance of Nearest Cell Having One

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span> <span class="badge topic">Matrix</span>

> [!abstract] Problem
> Given a binary `grid` with at least one `1`, return a grid of the same size where each cell holds the distance to the **nearest cell containing `1`**. Distance is `|r1 - r2| + |c1 - c2|` (moves up, down, left, right).

## Examples

> [!example] Example 1
> **Input:** `grid = [[0,1,1,0], [1,1,0,0], [0,0,1,1]]`
> **Output:** `[[1,0,0,1], [0,0,1,1], [1,1,0,0]]`

> [!example] Example 2
> **Input:** `grid = [[1,0,1], [1,1,0], [1,0,0]]`
> **Output:** `[[0,1,0], [0,0,1], [0,1,2]]`
> **Explanation:** The bottom-right cell is two steps from the nearest 1.

> [!example] Example 3
> **Input:** `grid = [[1]]`
> **Output:** `[[0]]`

## Constraints

- `1 <= m, n <= 500`
- `grid[i][j]` is `0` or `1`
- At least one cell is `1`.

## Hints

> [!tip]- Hint 1
> Checking every `1` from every cell is O((m·n)²). Think of the 1s as all being sources at distance 0.

> [!tip]- Hint 2
> Push **every** `1` into a queue first and run one **multi-source BFS**; the first time BFS reaches a cell, that's its nearest-1 distance.

## Brute Force

> [!note]- Pseudo Code
> ```
> ones = all cells with value 1
> for every cell (i, j):
>     ans[i][j] = min over (r, c) in ones of |r - i| + |c - j|
> return ans
> ```

> [!info] Complexity
> **Time:** `O((m·n) · k), k = number of ones` · **Space:** `O(k)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> nearest(vector<vector<int>>& grid) {
>         int m = grid.size(), n = grid[0].size();
>         vector<pair<int, int>> ones;
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++)
>                 if (grid[i][j]) ones.push_back({i, j});
>         vector<vector<int>> ans(m, vector<int>(n, INT_MAX));
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++)
>                 for (auto [r, c] : ones)  // compare against every 1
>                     ans[i][j] = min(ans[i][j], abs(r - i) + abs(c - j));
>         return ans;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dist = grid of -1; queue = every cell with value 1 (dist 0)
> while queue not empty:
>     (r, c) = pop
>     for each neighbour (nr, nc) with dist -1:
>         dist[nr][nc] = dist[r][c] + 1; push it
> return dist
> ```

> [!info] Complexity
> **Time:** `O(m · n)` · **Space:** `O(m · n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> nearest(vector<vector<int>>& grid) {
>         int m = grid.size(), n = grid[0].size();
>         vector<vector<int>> dist(m, vector<int>(n, -1));
>         queue<pair<int, int>> q;
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++)
>                 if (grid[i][j]) { dist[i][j] = 0; q.push({i, j}); }  // all sources at once
>         int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         while (!q.empty()) {
>             auto [r, c] = q.front(); q.pop();
>             for (int k = 0; k < 4; k++) {
>                 int nr = r + dr[k], nc = c + dc[k];
>                 if (nr >= 0 && nr < m && nc >= 0 && nc < n && dist[nr][nc] < 0) {
>                     dist[nr][nc] = dist[r][c] + 1;
>                     q.push({nr, nc});
>                 }
>             }
>         }
>         return dist;
>     }
> };
> ```

---
[[316-tree-diameter|← Prev]] · [[00-index|All Problems]] · [[318-lowest-common-ancestor-of-a-binary-tree-iii|Next →]]
