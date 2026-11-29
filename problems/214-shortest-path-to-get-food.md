---
number: 214
title: "Shortest Path to Get Food"
difficulty: Core
topics: [Graphs, BFS]
tags: [dsa, graphs, bfs]
status: todo
---
# Shortest Path to Get Food

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> You're given an `m x n` grid of characters:
> - `'*'`: your location (exactly one),
> - `'#'`: a food cell (zero or more),
> - `'O'`: free space,
> - `'X'`: an obstacle.
>
> You can move up, down, left or right onto any non-obstacle cell. Return the length of the **shortest path** to **any** food cell, or `-1` if no food is reachable.

## Examples

> [!example] Example 1
> **Input:** `grid = ["XXXXXX", "X*OOOX", "XOO#OX", "XXXXXX"]`
> **Output:** `3`
> **Explanation:** Right, down, right (or down, right, right).

> [!example] Example 2
> **Input:** `grid = ["XXXXX", "X*XOX", "XOX#X", "XXXXX"]`
> **Output:** `-1`
> **Explanation:** The food is walled off.

> [!example] Example 3
> **Input:** `grid = ["*#"]`
> **Output:** `1`
> **Explanation:** Food is right next to you.

## Constraints

- `1 <= m, n <= 200`
- `grid[i][j]` is `'*'`, `'#'`, `'O'` or `'X'`
- Exactly one `'*'`.

## Hints

> [!tip]- Hint 1
> Trying every path with DFS and backtracking finds the answer, but the number of paths explodes.

> [!tip]- Hint 2
> All moves cost 1, so **BFS** from your location reaches cells in order of distance. The first food cell dequeued gives the shortest path.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = infinity
> dfs(r, c, steps):              // explores every simple path
>     if grid[r][c] == '#': best = min(best, steps); return
>     mark (r, c) visited
>     for each open, unvisited neighbour: dfs(neighbour, steps + 1)
>     unmark (r, c)
> dfs(start, 0)
> return best == infinity ? -1 : best
> ```

> [!info] Complexity
> **Time:** `Exponential in the number of free cells` · **Space:** `O(m·n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int best = INT_MAX;
>     void dfs(vector<string>& g, vector<vector<bool>>& seen, int r, int c, int steps) {
>         if (steps >= best) return;
>         if (g[r][c] == '#') { best = steps; return; }
>         seen[r][c] = true;
>         int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         for (int k = 0; k < 4; k++) {
>             int nr = r + dr[k], nc = c + dc[k];
>             if (nr >= 0 && nr < (int)g.size() && nc >= 0 && nc < (int)g[0].size() && g[nr][nc] != 'X' && !seen[nr][nc])
>                 dfs(g, seen, nr, nc, steps + 1);
>         }
>         seen[r][c] = false;  // backtrack: other paths may pass here
>     }
> public:
>     int getFood(vector<string>& grid) {
>         best = INT_MAX;  // fresh answer for every call
>         vector<vector<bool>> seen(grid.size(), vector<bool>(grid[0].size(), false));
>         for (int r = 0; r < (int)grid.size(); r++)
>             for (int c = 0; c < (int)grid[0].size(); c++)
>                 if (grid[r][c] == '*') dfs(grid, seen, r, c, 0);
>         return best == INT_MAX ? -1 : best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> queue = [(start, 0)], mark start visited
> while queue not empty:
>     (r, c, d) = queue.pop_front()
>     if grid[r][c] == '#': return d
>     for each neighbour not 'X' and not visited:
>         mark visited, queue.push((neighbour, d + 1))
> return -1
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(m·n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int getFood(vector<string>& grid) {
>         int m = grid.size(), n = grid[0].size();
>         vector<vector<bool>> seen(m, vector<bool>(n, false));
>         queue<array<int, 3>> q;
>         for (int r = 0; r < m; r++)
>             for (int c = 0; c < n; c++)
>                 if (grid[r][c] == '*') { q.push({r, c, 0}); seen[r][c] = true; }
>         int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         while (!q.empty()) {
>             auto [r, c, d] = q.front(); q.pop();
>             if (grid[r][c] == '#') return d;  // first food reached is the closest
>             for (int k = 0; k < 4; k++) {
>                 int nr = r + dr[k], nc = c + dc[k];
>                 if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] != 'X' && !seen[nr][nc]) {
>                     seen[nr][nc] = true;
>                     q.push({nr, nc, d + 1});
>                 }
>             }
>         }
>         return -1;
>     }
> };
> ```

---
[[213-maximum-consecutive-ones|← Prev]] · [[00-index|All Problems]] · [[215-maximum-points-on-a-line|Next →]]
