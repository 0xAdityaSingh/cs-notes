---
number: 253
title: "Minimum Knight Moves"
difficulty: Core
topics: [Graphs, BFS]
tags: [dsa, graphs, bfs]
status: todo
---
# Minimum Knight Moves

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> On an **infinite** chessboard, a knight starts at `(0, 0)`. A knight moves two squares in one direction and one square perpendicular (8 possible moves).
>
> Return the **minimum number of moves** to reach `(x, y)`. It's always possible.

## Examples

> [!example] Example 1
> **Input:** `x = 2`, `y = 1`
> **Output:** `1`
> **Explanation:** One move: `(0,0) → (2,1)`.

> [!example] Example 2
> **Input:** `x = 5`, `y = 5`
> **Output:** `4`
> **Explanation:** `(0,0) → (2,1) → (4,2) → (3,4) → (5,5)`.

> [!example] Example 3
> **Input:** `x = 1`, `y = 1`
> **Output:** `2`
> **Explanation:** A diagonal neighbour takes two moves, e.g. `(0,0) → (2,−1) → (1,1)`.

## Constraints

- `-300 <= x, y <= 300`
- `0 <= |x| + |y| <= 300`

## Hints

> [!tip]- Hint 1
> Each move costs 1, so this is a shortest path in an unweighted graph: BFS from `(0, 0)` over a large enough board.

> [!tip]- Hint 2
> The board is symmetric, so solve for `(|x|, |y|)` and only explore cells with coordinates `≥ −2` (a few steps into the negative side are sometimes needed, as with `(1, 1)`). That cuts the search to roughly a quarter.

## Brute Force

> [!note]- Pseudo Code
> ```
> BFS from (0,0) over the square board [-305, 305] x [-305, 305]
> using the 8 knight moves, until (x, y) is dequeued
> return its distance
> ```

> [!info] Complexity
> **Time:** `O(B²) for board side B ≈ 610` · **Space:** `O(B²)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minKnightMoves(int x, int y) {
>         const int OFF = 305, SIDE = 2 * OFF + 1;
>         vector<vector<int>> dist(SIDE, vector<int>(SIDE, -1));
>         int dx[] = {1, 2, 2, 1, -1, -2, -2, -1}, dy[] = {2, 1, -1, -2, -2, -1, 1, 2};
>         queue<pair<int, int>> q; q.push({0, 0}); dist[OFF][OFF] = 0;
>         while (!q.empty()) {
>             auto [cx, cy] = q.front(); q.pop();
>             if (cx == x && cy == y) return dist[cx + OFF][cy + OFF];
>             for (int k = 0; k < 8; k++) {
>                 int nx = cx + dx[k], ny = cy + dy[k];
>                 if (abs(nx) > OFF || abs(ny) > OFF || dist[nx + OFF][ny + OFF] != -1) continue;
>                 dist[nx + OFF][ny + OFF] = dist[cx + OFF][cy + OFF] + 1;  // explores the whole board
>                 q.push({nx, ny});
>             }
>         }
>         return -1;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> x, y = |x|, |y|          // symmetry
> BFS from (0,0), but skip any cell with a coordinate < -2
>     (and > max(x, y) + 2)
> return the distance when (x, y) is dequeued
> ```

> [!info] Complexity
> **Time:** `O(x · y)` · **Space:** `O(x · y)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minKnightMoves(int x, int y) {
>         x = abs(x); y = abs(y);                       // all quadrants are mirror images
>         int lim = max(x, y) + 2, OFF = 2, SIDE = lim + OFF + 1;
>         vector<vector<int>> dist(SIDE, vector<int>(SIDE, -1));
>         int dx[] = {1, 2, 2, 1, -1, -2, -2, -1}, dy[] = {2, 1, -1, -2, -2, -1, 1, 2};
>         queue<pair<int, int>> q; q.push({0, 0}); dist[OFF][OFF] = 0;
>         while (!q.empty()) {
>             auto [cx, cy] = q.front(); q.pop();
>             if (cx == x && cy == y) return dist[cx + OFF][cy + OFF];
>             for (int k = 0; k < 8; k++) {
>                 int nx = cx + dx[k], ny = cy + dy[k];
>                 if (nx < -2 || ny < -2 || nx > lim || ny > lim || dist[nx + OFF][ny + OFF] != -1) continue;
>                 dist[nx + OFF][ny + OFF] = dist[cx + OFF][cy + OFF] + 1;
>                 q.push({nx, ny});
>             }
>         }
>         return -1;
>     }
> };
> ```

---
[[252-isomorphic-strings|← Prev]] · [[00-index|All Problems]] · [[254-binary-tree-to-doubly-linked-list|Next →]]
