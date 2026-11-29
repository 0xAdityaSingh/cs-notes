---
number: 240
title: "Rat in a Maze"
difficulty: Pro
topics: [Recursion & Backtracking]
tags: [dsa, recursion-backtracking]
status: todo
---
# Rat in a Maze

<span class="badge pro">Pro</span> <span class="badge topic">Recursion & Backtracking</span>

> [!abstract] Problem
> A rat starts at the top-left cell `(0, 0)` of an `n x n` maze and wants to reach the bottom-right cell `(n-1, n-1)`. `maze[i][j] = 1` means the cell is open and `0` means it's blocked.
>
> The rat moves one cell at a time: **D**own, **L**eft, **R**ight or **U**p, and can't visit a cell twice on the same path. Return **all** possible paths as direction strings, sorted in **lexicographic order**. If there's no path (including when the start is blocked), return an empty list.

## Examples

> [!example] Example 1
> **Input:** `maze = [[1,0,0,0],[1,1,0,1],[1,1,0,0],[0,1,1,1]]`
> **Output:** `["DDRDRR", "DRDDRR"]`
> **Explanation:** Two routes reach the bottom-right corner.

> [!example] Example 2
> **Input:** `maze = [[1,0],[1,0]]`
> **Output:** `[]`
> **Explanation:** The destination is blocked.

> [!example] Example 3
> **Input:** `maze = [[1,1],[1,1]]`
> **Output:** `["DR", "RD"]`
> **Explanation:** Down-then-right comes before right-then-down.

## Constraints

- `2 <= n <= 5`
- `maze[i][j]` is `0` or `1`

## Hints

> [!tip]- Hint 1
> This is backtracking: from each cell try all four moves into open, unvisited cells, and undo the move when you return.

> [!tip]- Hint 2
> If you try the moves in alphabetical order **D, L, R, U**, the paths come out already sorted, so no final sort is needed.

## Brute Force

> [!note]- Pseudo Code
> ```
> dfs(i, j, path):
>     if (i, j) is the destination: paths.append(path); return
>     mark (i, j) visited
>     for each move in U, R, D, L:              // any order
>         if the next cell is inside, open and unvisited: dfs(next, path + move)
>     unmark (i, j)
> if maze[0][0] == 1: dfs(0, 0, "")
> sort paths
> return paths
> ```

> [!info] Complexity
> **Time:** `O(4^(n²)) worst case, plus sorting the paths` · **Space:** `O(n²) recursion + output`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     void dfs(vector<vector<int>>& m, int i, int j, string& path, vector<vector<bool>>& seen, vector<string>& out) {
>         int n = m.size();
>         if (i == n - 1 && j == n - 1) { out.push_back(path); return; }
>         seen[i][j] = true;
>         int di[] = {-1, 0, 1, 0}, dj[] = {0, 1, 0, -1};
>         const char* dir = "URDL";                       // arbitrary order
>         for (int k = 0; k < 4; k++) {
>             int ni = i + di[k], nj = j + dj[k];
>             if (ni >= 0 && nj >= 0 && ni < n && nj < n && m[ni][nj] == 1 && !seen[ni][nj]) {
>                 path.push_back(dir[k]);
>                 dfs(m, ni, nj, path, seen, out);
>                 path.pop_back();
>             }
>         }
>         seen[i][j] = false;
>     }
> public:
>     vector<string> findPath(vector<vector<int>>& maze) {
>         int n = maze.size();
>         vector<string> out;
>         if (maze[0][0] == 0 || maze[n - 1][n - 1] == 0) return out;
>         vector<vector<bool>> seen(n, vector<bool>(n, false));
>         string path;
>         dfs(maze, 0, 0, path, seen, out);
>         sort(out.begin(), out.end());                   // needed because of the move order
>         return out;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dfs(i, j, path):
>     if (i, j) is the destination: paths.append(path); return
>     mark (i, j) visited
>     for each move in D, L, R, U:              // alphabetical order
>         if the next cell is inside, open and unvisited: dfs(next, path + move)
>     unmark (i, j)
> if start and destination are open: dfs(0, 0, "")
> return paths                                  // already sorted
> ```

> [!info] Complexity
> **Time:** `O(4^(n²)) worst case, no sort` · **Space:** `O(n²) recursion + output`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void dfs(vector<vector<int>>& m, int i, int j, string& path, vector<vector<bool>>& seen, vector<string>& out) {
>         int n = m.size();
>         if (i == n - 1 && j == n - 1) { out.push_back(path); return; }
>         seen[i][j] = true;
>         int di[] = {1, 0, 0, -1}, dj[] = {0, -1, 1, 0};
>         const char* dir = "DLRU";                       // alphabetical: output comes out sorted
>         for (int k = 0; k < 4; k++) {
>             int ni = i + di[k], nj = j + dj[k];
>             if (ni >= 0 && nj >= 0 && ni < n && nj < n && m[ni][nj] == 1 && !seen[ni][nj]) {
>                 path.push_back(dir[k]);
>                 dfs(m, ni, nj, path, seen, out);
>                 path.pop_back();
>             }
>         }
>         seen[i][j] = false;
>     }
> public:
>     vector<string> findPath(vector<vector<int>>& maze) {
>         int n = maze.size();
>         vector<string> out;
>         if (maze[0][0] == 0 || maze[n - 1][n - 1] == 0) return out;
>         vector<vector<bool>> seen(n, vector<bool>(n, false));
>         string path;
>         dfs(maze, 0, 0, path, seen, out);
>         return out;
>     }
> };
> ```

---
[[239-children-sum-property-in-binary-tree|← Prev]] · [[00-index|All Problems]] · [[241-kth-element-of-2-sorted-arrays|Next →]]
