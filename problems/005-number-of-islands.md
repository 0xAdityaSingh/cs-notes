---
number: 5
title: "Number of Islands"
difficulty: Core
topics: [Graphs, BFS, DFS]
tags: [dsa, graphs, bfs, dfs]
status: todo
---
# Number of Islands

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span> <span class="badge topic">DFS</span>

> [!abstract] Problem
> Given an `m x n` grid of `'1'` (land) and `'0'` (water), return the **number of islands**.
> - An island is a group of land cells connected **horizontally or vertically**.
> - Everything outside the grid is water.

## Examples

> [!example] Example 1
> **Input:** `grid = [['1','1','0','0'], ['1','1','0','0'], ['0','0','1','0'], ['0','0','0','1']]`
> **Output:** `3`
> **Explanation:** The top-left block, the middle cell and the bottom-right cell are three separate islands.

> [!example] Example 2
> **Input:** `grid = [['1','1','1'], ['0','1','0'], ['1','1','1']]`
> **Output:** `1`
> **Explanation:** All land cells connect through the middle column.

> [!example] Example 3
> **Input:** `grid = [['0','0'], ['0','0']]`
> **Output:** `0`
> **Explanation:** No land at all.

## Constraints

- `1 <= m, n <= 300`
- `grid[i][j]` is `'0'` or `'1'`

## Hints

> [!tip]- Hint 1
> Each island is a connected component in a graph where cells are nodes and neighbours share an edge. How do you count connected components?

> [!tip]- Hint 2
> Scan the grid. Every time you hit unvisited land, that's a new island: run **BFS/DFS** from it to mark the whole island visited.

## Brute Force

> [!note]- Pseudo Code
> ```
> visited = m x n grid of false
> count = 0
> for each cell (i, j):
>     if grid[i][j] == '1' and not visited[i][j]:
>         count += 1
>         bfs from (i, j) using a queue, marking visited land
> return count
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(m·n) visited grid + queue`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int numIslands(vector<vector<char>>& grid) {
>         int m = grid.size(), n = grid[0].size(), count = 0;
>         vector<vector<bool>> visited(m, vector<bool>(n, false));
>         int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++) {
>                 if (grid[i][j] != '1' || visited[i][j]) continue;
>                 count++;
>                 queue<pair<int, int>> q;
>                 q.push({i, j});
>                 visited[i][j] = true;
>                 while (!q.empty()) {
>                     auto [r, c] = q.front(); q.pop();
>                     for (int k = 0; k < 4; k++) {
>                         int nr = r + dr[k], nc = c + dc[k];
>                         if (nr >= 0 && nr < m && nc >= 0 && nc < n &&
>                             grid[nr][nc] == '1' && !visited[nr][nc]) {
>                             visited[nr][nc] = true;
>                             q.push({nr, nc});
>                         }
>                     }
>                 }
>             }
>         return count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> count = 0
> for each cell (i, j):
>     if grid[i][j] == '1':
>         count += 1
>         sink(i, j)
> return count
>
> sink(i, j):
>     if out of bounds or grid[i][j] != '1': return
>     grid[i][j] = '0'          // mark visited in place
>     sink on all 4 neighbours
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(m·n) recursion in the worst case, no visited grid`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void sink(vector<vector<char>>& grid, int i, int j) {
>         if (i < 0 || j < 0 || i >= (int)grid.size() || j >= (int)grid[0].size() || grid[i][j] != '1') return;
>         grid[i][j] = '0';  // reuse the grid as the visited marker
>         sink(grid, i + 1, j); sink(grid, i - 1, j);
>         sink(grid, i, j + 1); sink(grid, i, j - 1);
>     }
> public:
>     int numIslands(vector<vector<char>>& grid) {
>         int count = 0;
>         for (int i = 0; i < (int)grid.size(); i++)
>             for (int j = 0; j < (int)grid[0].size(); j++)
>                 if (grid[i][j] == '1') { count++; sink(grid, i, j); }
>         return count;
>     }
> };
> ```

---
[[004-level-order-traversal|← Prev]] · [[00-index|All Problems]] · [[006-subsets-i|Next →]]
