---
number: 284
title: "Making a Large Island"
difficulty: Pro
topics: [Graphs, DFS, Union Find]
tags: [dsa, graphs, dfs, union-find]
status: todo
---
# Making a Large Island

<span class="badge pro">Pro</span> <span class="badge topic">Graphs</span> <span class="badge topic">DFS</span> <span class="badge topic">Union Find</span>

> [!abstract] Problem
> You're given an `n x n` binary grid. You may change **at most one** `0` into a `1`. Return the size of the **largest island** possible afterwards. An island is a group of `1`s connected up, down, left or right.

## Examples

> [!example] Example 1
> **Input:** `grid = [[1, 0], [0, 1]]`
> **Output:** `3`
> **Explanation:** Flip either 0; it connects both 1s into an island of 3.

> [!example] Example 2
> **Input:** `grid = [[1, 1], [1, 0]]`
> **Output:** `4`
> **Explanation:** Flipping the last 0 makes the whole grid one island.

> [!example] Example 3
> **Input:** `grid = [[1, 1], [1, 1]]`
> **Output:** `4`
> **Explanation:** No 0 to flip; the grid is already one island.

## Constraints

- `1 <= n <= 500`
- `grid[i][j]` is `0` or `1`

## Hints

> [!tip]- Hint 1
> Try flipping each 0 and measure the island it creates with a BFS. That's correct but redoes the whole search for every 0.

> [!tip]- Hint 2
> Label every island once with an id and record its size. A flipped 0 then creates an island of `1 + sum of sizes of the distinct island ids among its 4 neighbours`.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = size of the largest existing island
> for each cell with 0:
>     set it to 1
>     best = max(best, BFS island size from that cell)
>     set it back to 0
> return best
> ```

> [!info] Complexity
> **Time:** `O(n⁴)` · **Space:** `O(n²)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int bfs(vector<vector<int>>& g, int sr, int sc) {
>         int n = g.size(), size = 0;
>         vector<vector<bool>> seen(n, vector<bool>(n, false));
>         queue<pair<int, int>> q; q.push({sr, sc}); seen[sr][sc] = true;
>         int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
>         while (!q.empty()) {
>             auto [r, c] = q.front(); q.pop(); size++;
>             for (int k = 0; k < 4; k++) {
>                 int nr = r + dr[k], nc = c + dc[k];
>                 if (nr >= 0 && nr < n && nc >= 0 && nc < n && g[nr][nc] == 1 && !seen[nr][nc]) {
>                     seen[nr][nc] = true; q.push({nr, nc});
>                 }
>             }
>         }
>         return size;
>     }
> public:
>     int largestIsland(vector<vector<int>>& grid) {
>         int n = grid.size(), best = 0;
>         for (int r = 0; r < n; r++)
>             for (int c = 0; c < n; c++)
>                 if (grid[r][c] == 1) best = max(best, bfs(grid, r, c));
>         for (int r = 0; r < n; r++)
>             for (int c = 0; c < n; c++)
>                 if (grid[r][c] == 0) {
>                     grid[r][c] = 1;                       // try flipping this cell
>                     best = max(best, bfs(grid, r, c));
>                     grid[r][c] = 0;
>                 }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> id = 2
> for each cell with 1 not yet labelled:
>     size[id] = DFS that writes id into every cell of the island
>     id += 1
> best = max(size) (or 0)
> for each cell with 0:
>     ids = distinct labels among its 4 neighbours
>     best = max(best, 1 + sum of size[i] for i in ids)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n²)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int largestIsland(vector<vector<int>>& grid) {
>         int n = grid.size();
>         int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
>         unordered_map<int, int> size;  // island id -> size
>         int id = 2, best = 0;
>         for (int r = 0; r < n; r++)
>             for (int c = 0; c < n; c++) {
>                 if (grid[r][c] != 1) continue;
>                 int cnt = 0;
>                 stack<pair<int, int>> st; st.push({r, c}); grid[r][c] = id;
>                 while (!st.empty()) {
>                     auto [x, y] = st.top(); st.pop(); cnt++;
>                     for (int k = 0; k < 4; k++) {
>                         int nx = x + dr[k], ny = y + dc[k];
>                         if (nx >= 0 && nx < n && ny >= 0 && ny < n && grid[nx][ny] == 1) {
>                             grid[nx][ny] = id; st.push({nx, ny});
>                         }
>                     }
>                 }
>                 size[id++] = cnt;
>                 best = max(best, cnt);
>             }
>         for (int r = 0; r < n; r++)
>             for (int c = 0; c < n; c++) {
>                 if (grid[r][c] != 0) continue;
>                 set<int> seen;  // an island touching two sides counts once
>                 int total = 1;
>                 for (int k = 0; k < 4; k++) {
>                     int nr = r + dr[k], nc = c + dc[k];
>                     if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] > 1 && seen.insert(grid[nr][nc]).second)
>                         total += size[grid[nr][nc]];
>                 }
>                 best = max(best, total);
>             }
>         return best;
>     }
> };
> ```

---
[[283-finding-equilibrium-index-in-an-array|← Prev]] · [[00-index|All Problems]] · [[285-maximum-product-of-three-numbers|Next →]]
