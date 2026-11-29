---
number: 304
title: "Shortest Distance in a Binary Maze"
difficulty: Core
topics: [Graphs, BFS]
tags: [dsa, graphs, bfs]
status: todo
---
# Shortest Distance in a Binary Maze

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> Given an `n x m` grid where `1` is an open cell and `0` is a wall, a `source` cell and a `destination` cell, return the length of the **shortest path** from source to destination moving **up, down, left or right** through open cells. Return `-1` if the destination can't be reached (or if either cell is a wall).

## Examples

> [!example] Example 1
> **Input:** `grid = [[1,1,1,1],[1,1,0,1],[1,1,1,1],[1,1,0,0],[1,0,0,1]]`, `source = (0,1)`, `destination = (2,2)`
> **Output:** `3`
> **Explanation:** `(0,1) → (1,1) → (2,1) → (2,2)`.

> [!example] Example 2
> **Input:** `grid = [[1,1,1,1,1],[1,1,1,1,1],[1,1,1,1,0],[1,0,1,0,1]]`, `source = (0,0)`, `destination = (3,4)`
> **Output:** `-1`
> **Explanation:** Both neighbours of `(3,4)` are walls.

> [!example] Example 3
> **Input:** `grid = [[1]]`, `source = (0,0)`, `destination = (0,0)`
> **Output:** `0`
> **Explanation:** Already there.

## Constraints

- `1 <= n, m <= 500`
- `grid[i][j]` is 0 or 1
- `source` and `destination` are inside the grid.

## Hints

> [!tip]- Hint 1
> Trying every path with DFS and keeping the shortest works on tiny grids but explodes combinatorially.

> [!tip]- Hint 2
> All moves cost 1, so **BFS** from the source visits cells in order of distance. The first time you reach the destination, that distance is the answer.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = infinity
> dfs(r, c, steps):
>     if steps >= best: return                     // prune
>     if (r, c) == destination: best = steps; return
>     mark (r, c) visited
>     for each open, unvisited neighbour: dfs(neighbour, steps + 1)
>     unmark (r, c)
> dfs(source, 0)
> return best == infinity ? -1 : best
> ```

> [!info] Complexity
> **Time:** `Exponential` · **Space:** `O(n·m)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int best, n, m;
>     pair<int, int> dst;
>     void dfs(vector<vector<int>>& g, int r, int c, int steps) {
>         if (steps >= best) return;
>         if (r == dst.first && c == dst.second) { best = steps; return; }
>         g[r][c] = 0;  // mark visited on the current path
>         int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         for (int k = 0; k < 4; k++) {
>             int nr = r + dr[k], nc = c + dc[k];
>             if (nr >= 0 && nr < n && nc >= 0 && nc < m && g[nr][nc] == 1) dfs(g, nr, nc, steps + 1);
>         }
>         g[r][c] = 1;  // backtrack
>     }
> public:
>     int shortestPath(vector<vector<int>>& grid, pair<int, int> source, pair<int, int> destination) {
>         n = grid.size(); m = grid[0].size(); dst = destination; best = INT_MAX;
>         if (!grid[source.first][source.second] || !grid[dst.first][dst.second]) return -1;
>         dfs(grid, source.first, source.second, 0);
>         return best == INT_MAX ? -1 : best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if source or destination is a wall: return -1
> dist = n x m grid of -1; dist[source] = 0
> queue = [source]
> while queue not empty:
>     (r, c) = queue.pop_front()
>     if (r, c) == destination: return dist[r][c]
>     for each open neighbour with dist == -1:
>         dist[neighbour] = dist[r][c] + 1; queue.push(neighbour)
> return -1
> ```

> [!info] Complexity
> **Time:** `O(n·m)` · **Space:** `O(n·m)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int shortestPath(vector<vector<int>>& grid, pair<int, int> source, pair<int, int> destination) {
>         int n = grid.size(), m = grid[0].size();
>         if (!grid[source.first][source.second] || !grid[destination.first][destination.second]) return -1;
>         vector<vector<int>> dist(n, vector<int>(m, -1));
>         queue<pair<int, int>> q;
>         q.push(source);
>         dist[source.first][source.second] = 0;
>         int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         while (!q.empty()) {
>             auto [r, c] = q.front(); q.pop();
>             if (r == destination.first && c == destination.second) return dist[r][c];  // first visit = shortest
>             for (int k = 0; k < 4; k++) {
>                 int nr = r + dr[k], nc = c + dc[k];
>                 if (nr >= 0 && nr < n && nc >= 0 && nc < m && grid[nr][nc] == 1 && dist[nr][nc] == -1) {
>                     dist[nr][nc] = dist[r][c] + 1;
>                     q.push({nr, nc});
>                 }
>             }
>         }
>         return -1;
>     }
> };
> ```

---
[[303-sort-characters-by-frequency|← Prev]] · [[00-index|All Problems]] · [[305-maximum-points-you-can-obtain-from-cards|Next →]]
