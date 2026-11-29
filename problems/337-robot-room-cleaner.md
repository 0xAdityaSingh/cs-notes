---
number: 337
title: "Robot Room Cleaner"
difficulty: Pro
topics: [Recursion & Backtracking, DFS]
tags: [dsa, recursion-backtracking, dfs]
status: todo
---
# Robot Room Cleaner

<span class="badge pro">Pro</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">DFS</span>

> [!abstract] Problem
> A robot sits in an unknown room modelled as a grid of open cells and walls. You **can't see the grid or the robot's position**; you can only control it through this API:
> - `move()`: move one cell forward. Returns `true` if it moved, `false` if the cell ahead is a wall (the robot stays put).
> - `turnLeft()` / `turnRight()`: rotate 90 degrees.
> - `clean()`: clean the current cell.
>
> The robot starts on an open cell facing up. Write `cleanRoom(robot)` so that **every reachable open cell** gets cleaned.

## Examples

> [!example] Example 1
> **Input:** `room = [[1,1,1,1,1,0,1,1], [1,1,1,1,1,0,1,1], [1,0,1,1,1,1,1,1], [0,0,0,1,0,0,0,0], [1,1,1,1,1,1,1,1]]`, start at row 1, col 3
> **Output:** All 30 open cells cleaned
> **Explanation:** `1` = open, `0` = wall. Every open cell is connected, so all of them must be cleaned.

> [!example] Example 2
> **Input:** `room = [[1]]`, start at row 0, col 0
> **Output:** 1 cell cleaned
> **Explanation:** The robot is boxed in; it cleans its own cell and stops.

> [!example] Example 3
> **Input:** `room = [[1,0,1], [1,0,1], [1,1,1]]`, start at row 0, col 0
> **Output:** All 7 open cells cleaned
> **Explanation:** The robot has to go down and around the wall column.

## Constraints

- `1 <= rows, cols <= 100`
- The starting cell is open.
- The grid is surrounded by walls; the robot never leaves it.

## Hints

> [!tip]- Hint 1
> Treat the start as `(0, 0)` facing up and track coordinates yourself. Then it's a DFS over cells, with a `visited` set so you never clean a cell twice.

> [!tip]- Hint 2
> After exploring a neighbour you must **physically return**: turn around, `move()`, turn around again. Try the four directions by turning right after each attempt, so you end facing the way you started.

## Brute Force

> [!note]- Pseudo Code
> ```
> dfs(x, y, dir):
>     mark (x, y) visited, clean
>     repeat 4 times:
>         if robot.move():                 // always step, even into visited cells
>             if new cell not visited: dfs(new cell, dir)
>             go back (turn 180, move, turn 180)
>         turn right, dir = (dir + 1) % 4
> dfs(0, 0, up)
> ```

> [!info] Complexity
> **Time:** `O(4 · cells) moves, many of them wasted` · **Space:** `O(cells)`

> [!warning]- C++ Code
> ```cpp
> // Interface provided by the judge
> class Robot {
> public:
>     virtual bool move() = 0;       // moves one cell forward if it's open; returns false at a wall
>     virtual void turnLeft() = 0;   // 90 degrees
>     virtual void turnRight() = 0;  // 90 degrees
>     virtual void clean() = 0;      // cleans the current cell
>     virtual ~Robot() {}
> };
>
> class Solution {
>     set<pair<int, int>> seen;
>     int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};  // up, right, down, left
>     void goBack(Robot& r) { r.turnRight(); r.turnRight(); r.move(); r.turnRight(); r.turnRight(); }
>     void dfs(Robot& r, int x, int y, int d) {
>         seen.insert({x, y});
>         r.clean();
>         for (int k = 0; k < 4; k++) {
>             int nd = (d + k) % 4, nx = x + dr[nd], ny = y + dc[nd];
>             if (r.move()) {  // steps in even if the cell is already done
>                 if (!seen.count({nx, ny})) dfs(r, nx, ny, nd);
>                 goBack(r);
>             }
>             r.turnRight();
>         }
>     }
> public:
>     void cleanRoom(Robot& robot) { dfs(robot, 0, 0, 0); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dfs(x, y, dir):
>     mark (x, y) visited, clean
>     repeat 4 times:
>         (nx, ny) = cell in direction dir
>         if (nx, ny) not visited and robot.move():
>             dfs(nx, ny, dir)
>             go back (turn 180, move, turn 180)
>         turn right, dir = (dir + 1) % 4
> dfs(0, 0, up)
> ```

> [!info] Complexity
> **Time:** `O(cells) moves (each edge walked at most twice)` · **Space:** `O(cells)`

> [!success]- C++ Code
> ```cpp
> // Interface provided by the judge
> class Robot {
> public:
>     virtual bool move() = 0;       // moves one cell forward if it's open; returns false at a wall
>     virtual void turnLeft() = 0;   // 90 degrees
>     virtual void turnRight() = 0;  // 90 degrees
>     virtual void clean() = 0;      // cleans the current cell
>     virtual ~Robot() {}
> };
>
> class Solution {
>     set<pair<int, int>> seen;
>     int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};  // up, right, down, left
>     void goBack(Robot& r) { r.turnRight(); r.turnRight(); r.move(); r.turnRight(); r.turnRight(); }
>     void dfs(Robot& r, int x, int y, int d) {
>         seen.insert({x, y});
>         r.clean();
>         for (int k = 0; k < 4; k++) {
>             int nd = (d + k) % 4, nx = x + dr[nd], ny = y + dc[nd];
>             if (!seen.count({nx, ny}) && r.move()) {  // skip known cells without moving
>                 dfs(r, nx, ny, nd);
>                 goBack(r);
>             }
>             r.turnRight();  // after 4 turns we face direction d again
>         }
>     }
> public:
>     void cleanRoom(Robot& robot) { dfs(robot, 0, 0, 0); }
> };
> ```

---
[[336-shortest-palindrome|← Prev]] · [[00-index|All Problems]] · [[338-the-maze|Next →]]
