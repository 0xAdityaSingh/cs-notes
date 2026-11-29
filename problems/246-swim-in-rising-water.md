---
number: 246
title: "Swim in Rising Water"
difficulty: Pro
topics: [Graphs, Heaps]
tags: [dsa, graphs, heaps]
status: todo
---
# Swim in Rising Water

<span class="badge pro">Pro</span> <span class="badge topic">Graphs</span> <span class="badge topic">Heaps</span>

> [!abstract] Problem
> You're given an `n x n` grid where `grid[i][j]` is the elevation of that cell; all values are distinct and in `[0, n² − 1]`. At time `t` the water level is `t`, and you can swim between 4-directionally adjacent cells only if **both** elevations are `≤ t`. Swimming itself takes no time.
>
> Return the **least time** at which you can swim from the top-left cell `(0, 0)` to the bottom-right cell `(n−1, n−1)`.

## Examples

> [!example] Example 1
> **Input:** `grid = [[0,2],[1,3]]`
> **Output:** `3`
> **Explanation:** You need water level 3 just to stand on the target cell.

> [!example] Example 2
> **Input:** `grid = [[0,1,2,3,4],[24,23,22,21,5],[12,13,14,15,16],[11,17,18,19,20],[10,9,8,7,6]]`
> **Output:** `16`
> **Explanation:** The best path follows the outer ring and must cross the cell of height 16.

> [!example] Example 3
> **Input:** `grid = [[0]]`
> **Output:** `0`
> **Explanation:** Start and target are the same cell.

## Constraints

- `1 <= n <= 50`
- `0 <= grid[i][j] < n²`
- All values are distinct.

## Hints

> [!tip]- Hint 1
> For a fixed time `t`, you can check reachability with a BFS that only steps on cells `≤ t`. The answer is the smallest `t` that works.

> [!tip]- Hint 2
> Think of the answer as the path whose **maximum** cell is smallest. Dijkstra with `cost = max(cost so far, next cell)` (a min-heap on that max) finds it directly.

## Brute Force

> [!note]- Pseudo Code
> ```
> for t from grid[0][0] upward:
>     BFS from (0,0) visiting only cells with height <= t
>     if (n-1, n-1) is reached: return t
> ```

> [!info] Complexity
> **Time:** `O(n⁴): up to n² values of t, each with an O(n²) BFS` · **Space:** `O(n²)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool canReach(vector<vector<int>>& g, int t) {
>         int n = g.size();
>         if (g[0][0] > t) return false;
>         vector<vector<bool>> seen(n, vector<bool>(n, false));
>         queue<pair<int, int>> q; q.push({0, 0}); seen[0][0] = true;
>         int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
>         while (!q.empty()) {
>             auto [r, c] = q.front(); q.pop();
>             if (r == n - 1 && c == n - 1) return true;
>             for (int k = 0; k < 4; k++) {
>                 int nr = r + dr[k], nc = c + dc[k];
>                 if (nr >= 0 && nc >= 0 && nr < n && nc < n && !seen[nr][nc] && g[nr][nc] <= t) {
>                     seen[nr][nc] = true; q.push({nr, nc});
>                 }
>             }
>         }
>         return false;
>     }
> public:
>     int swimInWater(vector<vector<int>>& grid) {
>         for (int t = grid[0][0]; ; t++)  // try every water level in turn
>             if (canReach(grid, t)) return t;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> best = min-heap of (time, r, c), push (grid[0][0], 0, 0)
> seen = n x n false
> while heap not empty:
>     (t, r, c) = pop smallest
>     if (r, c) is the target: return t
>     if seen[r][c]: continue; seen[r][c] = true
>     for each neighbour (nr, nc) not seen:
>         push (max(t, grid[nr][nc]), nr, nc)
> ```

> [!info] Complexity
> **Time:** `O(n² log n)` · **Space:** `O(n²)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int swimInWater(vector<vector<int>>& grid) {
>         int n = grid.size();
>         priority_queue<array<int, 3>, vector<array<int, 3>>, greater<>> pq;  // {time, r, c}
>         vector<vector<bool>> seen(n, vector<bool>(n, false));
>         pq.push({grid[0][0], 0, 0});
>         int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
>         while (!pq.empty()) {
>             auto [t, r, c] = pq.top(); pq.pop();
>             if (r == n - 1 && c == n - 1) return t;
>             if (seen[r][c]) continue;
>             seen[r][c] = true;
>             for (int k = 0; k < 4; k++) {
>                 int nr = r + dr[k], nc = c + dc[k];
>                 if (nr >= 0 && nc >= 0 && nr < n && nc < n && !seen[nr][nc])
>                     pq.push({max(t, grid[nr][nc]), nr, nc});  // path cost = highest cell on it
>             }
>         }
>         return -1;
>     }
> };
> ```

---
[[245-lfu-cache|← Prev]] · [[00-index|All Problems]] · [[247-populating-next-right-pointers-in-each-node|Next →]]
