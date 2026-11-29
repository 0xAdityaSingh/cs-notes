---
number: 347
title: "Number of Distinct Islands"
difficulty: Core
topics: [Graphs, DFS, Hashing]
tags: [dsa, graphs, dfs, hashing]
status: todo
---
# Number of Distinct Islands

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">DFS</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Given an `m x n` binary grid (`1` = land, `0` = water), an island is a group of land cells connected **horizontally or vertically**.
>
> Two islands are the **same** if one can be **translated** (moved without rotating or reflecting) to match the other. Return the number of **distinct** islands.

## Examples

> [!example] Example 1
> **Input:** `grid = [[1,1,0,0,0], [1,1,0,0,0], [0,0,0,1,1], [0,0,0,1,1]]`
> **Output:** `1`
> **Explanation:** Both islands are 2×2 squares.

> [!example] Example 2
> **Input:** `grid = [[1,1,0,1,1], [1,0,0,0,0], [0,0,0,0,1], [1,1,0,1,1]]`
> **Output:** `3`
> **Explanation:** The top-left and bottom-right islands are both L-shapes, but one is the other rotated 180 degrees, and rotation does not count. The top-right and bottom-left islands are both horizontal pairs.

> [!example] Example 3
> **Input:** `grid = [[0,0], [0,0]]`
> **Output:** `0`
> **Explanation:** No land.

## Constraints

- `1 <= m, n <= 50`
- `grid[i][j]` is `0` or `1`

## Hints

> [!tip]- Hint 1
> Describe each island's **shape** independently of its position: store every cell's coordinates **relative to** the first cell you reach in a row-major scan.

> [!tip]- Hint 2
> Put each island's sorted list of relative coordinates into a **set**; the answer is the set's size.

## Brute Force

> [!note]- Pseudo Code
> ```
> shapes = []                              // list of normalised islands
> for each unvisited land cell (r0, c0) in row-major order:
>     cells = all cells of its island (DFS), stored as (r - r0, c - c0)
>     sort cells
>     if cells is not equal to any shape already in shapes: shapes.append(cells)
> return len(shapes)
> ```

> [!info] Complexity
> **Time:** `O(I² · S) comparisons (I islands, S cells each), plus O(m·n) DFS` · **Space:** `O(m·n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     void dfs(vector<vector<int>>& g, int r, int c, int r0, int c0, vector<pair<int, int>>& cells) {
>         if (r < 0 || c < 0 || r >= (int)g.size() || c >= (int)g[0].size() || g[r][c] != 1) return;
>         g[r][c] = 2;  // visited
>         cells.push_back({r - r0, c - c0});
>         dfs(g, r + 1, c, r0, c0, cells); dfs(g, r - 1, c, r0, c0, cells);
>         dfs(g, r, c + 1, r0, c0, cells); dfs(g, r, c - 1, r0, c0, cells);
>     }
> public:
>     int numDistinctIslands(vector<vector<int>>& grid) {
>         vector<vector<pair<int, int>>> shapes;
>         for (int r = 0; r < (int)grid.size(); r++)
>             for (int c = 0; c < (int)grid[0].size(); c++) {
>                 if (grid[r][c] != 1) continue;
>                 vector<pair<int, int>> cells;
>                 dfs(grid, r, c, r, c, cells);
>                 sort(cells.begin(), cells.end());
>                 bool seen = false;
>                 for (auto& s : shapes) if (s == cells) { seen = true; break; }  // linear scan of all shapes
>                 if (!seen) shapes.push_back(cells);
>             }
>         return shapes.size();
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> shapes = empty set
> for each unvisited land cell (r0, c0) in row-major order:
>     cells = all cells of its island (DFS), stored as (r - r0, c - c0)
>     sort cells, insert into shapes
> return size of shapes
> ```

> [!info] Complexity
> **Time:** `O(m·n · log(m·n))` · **Space:** `O(m·n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void dfs(vector<vector<int>>& g, int r, int c, int r0, int c0, vector<pair<int, int>>& cells) {
>         if (r < 0 || c < 0 || r >= (int)g.size() || c >= (int)g[0].size() || g[r][c] != 1) return;
>         g[r][c] = 2;
>         cells.push_back({r - r0, c - c0});  // position relative to the island's first cell
>         dfs(g, r + 1, c, r0, c0, cells); dfs(g, r - 1, c, r0, c0, cells);
>         dfs(g, r, c + 1, r0, c0, cells); dfs(g, r, c - 1, r0, c0, cells);
>     }
> public:
>     int numDistinctIslands(vector<vector<int>>& grid) {
>         set<vector<pair<int, int>>> shapes;
>         for (int r = 0; r < (int)grid.size(); r++)
>             for (int c = 0; c < (int)grid[0].size(); c++) {
>                 if (grid[r][c] != 1) continue;
>                 vector<pair<int, int>> cells;
>                 dfs(grid, r, c, r, c, cells);
>                 sort(cells.begin(), cells.end());
>                 shapes.insert(cells);  // duplicates collapse automatically
>             }
>         return shapes.size();
>     }
> };
> ```

---
[[346-single-number-iii|← Prev]] · [[00-index|All Problems]] · [[348-maximum-size-subarray-sum-equals-k|Next →]]
