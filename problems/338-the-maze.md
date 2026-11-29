---
number: 338
title: "The Maze"
difficulty: Core
topics: [Graphs, BFS]
tags: [dsa, graphs, bfs]
status: todo
---
# The Maze

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> A ball is in a maze of empty cells (`0`) and walls (`1`). The ball rolls **up, down, left or right**, and once it starts rolling it **keeps going until it hits a wall** (or the border). It can then choose a new direction.
>
> Given the `maze`, the ball's `start` and a `destination`, return `true` if the ball can **stop** at the destination.

## Examples

> [!example] Example 1
> **Input:** `maze = [[0,0,1,0,0], [0,0,0,0,0], [0,0,0,1,0], [1,1,0,1,1], [0,0,0,0,0]]`, `start = [0,4]`, `destination = [4,4]`
> **Output:** `true`
> **Explanation:** left → down → left → down → right.

> [!example] Example 2
> **Input:** same maze, `start = [0,4]`, `destination = [3,2]`
> **Output:** `false`
> **Explanation:** The ball can pass through `[3,2]` but can never stop there.

> [!example] Example 3
> **Input:** `maze = [[0,0], [0,0]]`, `start = [0,0]`, `destination = [1,1]`
> **Output:** `true`
> **Explanation:** Roll right to `[0,1]`, then down to `[1,1]`.

## Constraints

- `1 <= m, n <= 100`
- `maze[i][j]` is `0` or `1`
- `start` and `destination` are empty cells and differ.

## Hints

> [!tip]- Hint 1
> The only places the ball can make a decision are the cells where it **stops**. Treat those stopping cells as graph nodes.

> [!tip]- Hint 2
> From each stopping cell, simulate the four rolls to get its neighbours, and search (DFS or BFS) with a visited set until you reach the destination.

## Brute Force

> [!note]- Pseudo Code
> ```
> dfs(cell):
>     if cell == destination: return true
>     mark cell visited
>     for each direction:
>         roll from cell until the next step would hit a wall → stop
>         if stop not visited and dfs(stop): return true
>     return false
> ```

> [!info] Complexity
> **Time:** `O(m·n·(m+n))` · **Space:** `O(m·n) visited + recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};
>     bool dfs(vector<vector<int>>& g, int r, int c, vector<int>& dst, vector<vector<bool>>& seen) {
>         if (r == dst[0] && c == dst[1]) return true;
>         seen[r][c] = true;
>         int m = g.size(), n = g[0].size();
>         for (int k = 0; k < 4; k++) {
>             int x = r, y = c;
>             while (x + dr[k] >= 0 && x + dr[k] < m && y + dc[k] >= 0 && y + dc[k] < n && !g[x + dr[k]][y + dc[k]]) {
>                 x += dr[k]; y += dc[k];
>             }
>             if (!seen[x][y] && dfs(g, x, y, dst, seen)) return true;
>         }
>         return false;
>     }
> public:
>     bool hasPath(vector<vector<int>>& maze, vector<int>& start, vector<int>& destination) {
>         vector<vector<bool>> seen(maze.size(), vector<bool>(maze[0].size(), false));
>         return dfs(maze, start[0], start[1], destination, seen);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> queue = [start], visited = {start}
> while queue not empty:
>     cell = queue.pop_front()
>     if cell == destination: return true
>     for each direction:
>         roll until hitting a wall → stop
>         if stop not visited: visited.add(stop), queue.push(stop)
> return false
> ```

> [!info] Complexity
> **Time:** `O(m·n·(m+n))` · **Space:** `O(m·n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool hasPath(vector<vector<int>>& maze, vector<int>& start, vector<int>& destination) {
>         int m = maze.size(), n = maze[0].size();
>         int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};
>         vector<vector<bool>> seen(m, vector<bool>(n, false));
>         queue<pair<int, int>> q;
>         q.push({start[0], start[1]});
>         seen[start[0]][start[1]] = true;
>         while (!q.empty()) {
>             auto [r, c] = q.front(); q.pop();
>             if (r == destination[0] && c == destination[1]) return true;
>             for (int k = 0; k < 4; k++) {
>                 int x = r, y = c;
>                 while (x + dr[k] >= 0 && x + dr[k] < m && y + dc[k] >= 0 && y + dc[k] < n && !maze[x + dr[k]][y + dc[k]]) {
>                     x += dr[k]; y += dc[k];  // keep rolling
>                 }
>                 if (!seen[x][y]) { seen[x][y] = true; q.push({x, y}); }
>             }
>         }
>         return false;
>     }
> };
> ```

---
[[337-robot-room-cleaner|← Prev]] · [[00-index|All Problems]] · [[339-analyze-user-website-visit-pattern|Next →]]
