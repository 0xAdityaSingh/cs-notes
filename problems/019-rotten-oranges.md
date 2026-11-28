---
number: 19
title: "Rotten Oranges"
difficulty: Core
topics: [Graphs, BFS]
tags: [dsa, graphs, bfs]
status: todo
---
# Rotten Oranges

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> In an `m x n` grid each cell is `0` (empty), `1` (fresh orange) or `2` (rotten orange). Every minute, each fresh orange next to a rotten one (up, down, left, right) becomes rotten.
> - Return the **minimum minutes** until no fresh orange is left.
> - If some fresh orange can never rot, return `-1`.

## Examples

> [!example] Example 1
> **Input:** `grid = [[2,1,1], [1,1,0], [0,1,1]]`
> **Output:** `4`
> **Explanation:** The rot spreads one step per minute to the bottom-right corner.

> [!example] Example 2
> **Input:** `grid = [[2,1,1], [0,1,1], [1,0,1]]`
> **Output:** `-1`
> **Explanation:** The bottom-left orange is cut off.

> [!example] Example 3
> **Input:** `grid = [[0,2]]`
> **Output:** `0`
> **Explanation:** No fresh oranges to begin with.

## Constraints

- `1 <= m, n <= 10`
- `grid[i][j]` is `0`, `1` or `2`

## Hints

> [!tip]- Hint 1
> Simulating minute by minute works, but rescans the whole grid every minute.

> [!tip]- Hint 2
> Push **all rotten oranges** into a queue at time 0 and run one **multi-source BFS**. Each BFS layer is one minute. Count fresh oranges to detect the `-1` case.

## Brute Force

> [!note]- Pseudo Code
> ```
> minutes = 0
> loop:
>     toRot = every fresh cell with a rotten neighbour
>     if toRot is empty: break
>     mark all toRot cells rotten
>     minutes += 1
> if any fresh cell remains: return -1
> return minutes
> ```

> [!info] Complexity
> **Time:** `O((m·n)²)` · **Space:** `O(m·n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int orangesRotting(vector<vector<int>>& grid) {
>         int m = grid.size(), n = grid[0].size(), minutes = 0;
>         int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         while (true) {
>             vector<pair<int, int>> toRot;
>             for (int i = 0; i < m; i++)
>                 for (int j = 0; j < n; j++) {
>                     if (grid[i][j] != 1) continue;
>                     for (int k = 0; k < 4; k++) {
>                         int r = i + dr[k], c = j + dc[k];
>                         if (r >= 0 && r < m && c >= 0 && c < n && grid[r][c] == 2) {
>                             toRot.push_back({i, j});
>                             break;
>                         }
>                     }
>                 }
>             if (toRot.empty()) break;
>             for (auto [i, j] : toRot) grid[i][j] = 2;  // rot together, after the scan
>             minutes++;
>         }
>         for (auto& row : grid)
>             for (int cell : row)
>                 if (cell == 1) return -1;
>         return minutes;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> queue = all rotten cells, fresh = count of fresh cells
> minutes = 0
> while queue not empty and fresh > 0:
>     repeat queue.size times:
>         (r, c) = queue.pop_front()
>         for each fresh neighbour:
>             make it rotten, fresh -= 1, push it
>     minutes += 1
> return fresh == 0 ? minutes : -1
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(m·n) queue`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int orangesRotting(vector<vector<int>>& grid) {
>         int m = grid.size(), n = grid[0].size(), fresh = 0, minutes = 0;
>         queue<pair<int, int>> q;
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++) {
>                 if (grid[i][j] == 2) q.push({i, j});
>                 else if (grid[i][j] == 1) fresh++;
>             }
>         int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         while (!q.empty() && fresh > 0) {
>             for (int s = q.size(); s > 0; s--) {  // one BFS layer = one minute
>                 auto [r, c] = q.front(); q.pop();
>                 for (int k = 0; k < 4; k++) {
>                     int nr = r + dr[k], nc = c + dc[k];
>                     if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] == 1) {
>                         grid[nr][nc] = 2;
>                         fresh--;
>                         q.push({nr, nc});
>                     }
>                 }
>             }
>             minutes++;
>         }
>         return fresh == 0 ? minutes : -1;
>     }
> };
> ```

---
[[018-maximum-depth-in-bt|← Prev]] · [[00-index|All Problems]] · [[020-maximum-path-sum|Next →]]
