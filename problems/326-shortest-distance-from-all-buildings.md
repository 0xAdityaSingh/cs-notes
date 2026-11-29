---
number: 326
title: "Shortest Distance from All Buildings"
difficulty: Pro
topics: [Graphs, BFS]
tags: [dsa, graphs, bfs]
status: todo
---
# Shortest Distance from All Buildings

<span class="badge pro">Pro</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> You're given an `m x n` grid where `0` is empty land, `1` is a building and `2` is an obstacle. You want to build a house on an **empty** cell that minimises the **sum of shortest walking distances** to every building, moving up, down, left or right through empty land only.
>
> Return that minimum total distance, or `-1` if no empty cell can reach all buildings.

## Examples

> [!example] Example 1
> **Input:** `grid = [[1,0,2,0,1],[0,0,0,0,0],[0,0,1,0,0]]`
> **Output:** `7`
> **Explanation:** Cell `(1, 2)` is 3 + 3 + 1 = 7 steps from the three buildings.

> [!example] Example 2
> **Input:** `grid = [[1,0]]`
> **Output:** `1`

> [!example] Example 3
> **Input:** `grid = [[1]]`
> **Output:** `-1`
> **Explanation:** There's no empty land at all.

## Constraints

- `1 <= m, n <= 50`
- `grid[i][j]` is `0`, `1` or `2`
- At least one building exists.

## Hints

> [!tip]- Hint 1
> BFS from every empty cell works but repeats a lot. There are usually far fewer buildings than empty cells, so BFS **from each building** instead.

> [!tip]- Hint 2
> For every empty cell, accumulate `dist[cell]` (sum of distances) and `reach[cell]` (how many buildings reached it). The answer is the smallest `dist` among cells with `reach == number of buildings`.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = infinity
> for each empty cell e:
>     BFS from e over empty cells, recording distances
>     if every building is adjacent-reachable:
>         best = min(best, sum of distances to all buildings)
> return best == infinity ? -1 : best
> ```

> [!info] Complexity
> **Time:** `O((m·n)²)` · **Space:** `O(m·n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int shortestDistance(vector<vector<int>>& grid) {
>         int m = grid.size(), n = grid[0].size(), buildings = 0, best = INT_MAX;
>         for (auto& row : grid) for (int x : row) buildings += x == 1;
>         int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++) {
>                 if (grid[i][j] != 0) continue;
>                 vector<vector<int>> d(m, vector<int>(n, -1));  // fresh BFS per empty cell
>                 queue<pair<int, int>> q; q.push({i, j}); d[i][j] = 0;
>                 int total = 0, reached = 0;
>                 while (!q.empty()) {
>                     auto [r, c] = q.front(); q.pop();
>                     for (int k = 0; k < 4; k++) {
>                         int nr = r + dr[k], nc = c + dc[k];
>                         if (nr < 0 || nc < 0 || nr >= m || nc >= n || d[nr][nc] != -1) continue;
>                         d[nr][nc] = d[r][c] + 1;
>                         if (grid[nr][nc] == 1) { total += d[nr][nc]; reached++; }
>                         else if (grid[nr][nc] == 0) q.push({nr, nc});
>                     }
>                 }
>                 if (reached == buildings) best = min(best, total);
>             }
>         return best == INT_MAX ? -1 : best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dist = m x n zeros, reach = m x n zeros, B = number of buildings
> for each building b:
>     BFS from b through empty cells
>     for each empty cell reached at distance d: dist[cell] += d, reach[cell] += 1
> answer = min dist[cell] over empty cells with reach[cell] == B
> return answer, or -1 if none
> ```

> [!info] Complexity
> **Time:** `O(B·m·n)` · **Space:** `O(m·n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int shortestDistance(vector<vector<int>>& grid) {
>         int m = grid.size(), n = grid[0].size(), buildings = 0;
>         vector<vector<int>> dist(m, vector<int>(n, 0)), reach(m, vector<int>(n, 0));
>         int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++) {
>                 if (grid[i][j] != 1) continue;
>                 buildings++;
>                 vector<vector<int>> d(m, vector<int>(n, -1));  // one BFS per building
>                 queue<pair<int, int>> q; q.push({i, j}); d[i][j] = 0;
>                 while (!q.empty()) {
>                     auto [r, c] = q.front(); q.pop();
>                     for (int k = 0; k < 4; k++) {
>                         int nr = r + dr[k], nc = c + dc[k];
>                         if (nr < 0 || nc < 0 || nr >= m || nc >= n || grid[nr][nc] != 0 || d[nr][nc] != -1) continue;
>                         d[nr][nc] = d[r][c] + 1;
>                         dist[nr][nc] += d[nr][nc];
>                         reach[nr][nc]++;
>                         q.push({nr, nc});
>                     }
>                 }
>             }
>         int best = INT_MAX;
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++)
>                 if (grid[i][j] == 0 && reach[i][j] == buildings) best = min(best, dist[i][j]);
>         return best == INT_MAX ? -1 : best;
>     }
> };
> ```

---
[[325-search-in-2d-matrix-ii|← Prev]] · [[00-index|All Problems]] · [[327-count-good-numbers|Next →]]
