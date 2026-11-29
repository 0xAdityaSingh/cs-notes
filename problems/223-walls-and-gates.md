---
number: 223
title: "Walls and Gates"
difficulty: Core
topics: [Graphs, BFS]
tags: [dsa, graphs, bfs]
status: todo
---
# Walls and Gates

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> You're given an `m x n` grid `rooms` where:
> - `-1` is a **wall**,
> - `0` is a **gate**,
> - `2147483647` (`INF`) is an **empty room**.
>
> Fill each empty room **in place** with the distance (number of steps up, down, left or right) to its **nearest gate**. If a room can't reach any gate, leave it as `INF`.

## Examples

> [!example] Example 1
> **Input:** `rooms = [[INF,-1,0,INF], [INF,INF,INF,-1], [INF,-1,INF,-1], [0,-1,INF,INF]]`
> **Output:** `[[3,-1,0,1], [2,2,1,-1], [1,-1,2,-1], [0,-1,3,4]]`

> [!example] Example 2
> **Input:** `rooms = [[-1]]`
> **Output:** `[[-1]]`
> **Explanation:** Only a wall.

> [!example] Example 3
> **Input:** `rooms = [[INF]]`
> **Output:** `[[INF]]`
> **Explanation:** No gate anywhere, so the room stays `INF`.

## Constraints

- `1 <= m, n <= 250`
- `rooms[i][j]` is `-1`, `0` or `2147483647`

## Hints

> [!tip]- Hint 1
> Running a BFS from each gate separately and keeping the minimum works, but repeats a lot of work when there are many gates.

> [!tip]- Hint 2
> Put **all gates** in the queue at distance 0 and run one **multi-source BFS**. The first time a room is reached, that distance is already the shortest.

## Brute Force

> [!note]- Pseudo Code
> ```
> for each gate g:
>     BFS from g with distance d
>     for each reached empty room r: rooms[r] = min(rooms[r], d)
>     (only continue through a room if this BFS improved it)
> ```

> [!info] Complexity
> **Time:** `O(G · m · n) for G gates` · **Space:** `O(m · n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     void wallsAndGates(vector<vector<int>>& rooms) {
>         int m = rooms.size(), n = rooms[0].size();
>         int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         for (int gi = 0; gi < m; gi++)
>             for (int gj = 0; gj < n; gj++) {
>                 if (rooms[gi][gj] != 0) continue;
>                 queue<pair<int, int>> q;  // one BFS per gate
>                 q.push({gi, gj});
>                 while (!q.empty()) {
>                     auto [r, c] = q.front(); q.pop();
>                     for (int k = 0; k < 4; k++) {
>                         int nr = r + dr[k], nc = c + dc[k];
>                         if (nr < 0 || nc < 0 || nr >= m || nc >= n || rooms[nr][nc] <= 0) continue;
>                         if (rooms[nr][nc] > rooms[r][c] + 1) {  // only spread where we improve
>                             rooms[nr][nc] = rooms[r][c] + 1;
>                             q.push({nr, nc});
>                         }
>                     }
>                 }
>             }
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> queue = all gates
> while queue not empty:
>     (r, c) = queue.pop_front()
>     for each neighbour (nr, nc) that is an empty room still at INF:
>         rooms[nr][nc] = rooms[r][c] + 1
>         queue.push((nr, nc))
> ```

> [!info] Complexity
> **Time:** `O(m · n)` · **Space:** `O(m · n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     void wallsAndGates(vector<vector<int>>& rooms) {
>         const int INF = 2147483647;
>         int m = rooms.size(), n = rooms[0].size();
>         queue<pair<int, int>> q;
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++)
>                 if (rooms[i][j] == 0) q.push({i, j});  // every gate starts at distance 0
>         int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         while (!q.empty()) {
>             auto [r, c] = q.front(); q.pop();
>             for (int k = 0; k < 4; k++) {
>                 int nr = r + dr[k], nc = c + dc[k];
>                 if (nr < 0 || nc < 0 || nr >= m || nc >= n || rooms[nr][nc] != INF) continue;
>                 rooms[nr][nc] = rooms[r][c] + 1;  // first visit = nearest gate
>                 q.push({nr, nc});
>             }
>         }
>     }
> };
> ```

---
[[222-permutations-of-a-string|← Prev]] · [[00-index|All Problems]] · [[224-single-element-in-sorted-array|Next →]]
