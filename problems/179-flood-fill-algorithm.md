---
number: 179
title: "Flood Fill Algorithm"
difficulty: Core
topics: [Graphs, DFS, BFS]
tags: [dsa, graphs, dfs, bfs]
status: todo
---
# Flood Fill Algorithm

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">DFS</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> An image is an `m x n` grid of integers. Starting from pixel `(sr, sc)`, recolour that pixel and every pixel **connected to it 4-directionally with the same original colour** to `newColor`. Return the modified image.

## Examples

> [!example] Example 1
> **Input:** `image = [[1,1,1],[1,1,0],[1,0,1]]`, `sr = 1`, `sc = 1`, `newColor = 2`
> **Output:** `[[2,2,2],[2,2,0],[2,0,1]]`
> **Explanation:** The bottom-right 1 isn't connected to the start.

> [!example] Example 2
> **Input:** `image = [[0,0,0],[0,0,0]]`, `sr = 0`, `sc = 0`, `newColor = 0`
> **Output:** `[[0,0,0],[0,0,0]]`
> **Explanation:** The new colour equals the old one: nothing changes.

> [!example] Example 3
> **Input:** `image = [[5]]`, `sr = 0`, `sc = 0`, `newColor = 9`
> **Output:** `[[9]]`

## Constraints

- `1 <= m, n <= 50`
- `0 <= image[i][j], newColor < 2^16`

## Hints

> [!tip]- Hint 1
> The region to recolour is the connected component of the start pixel in a grid graph.

> [!tip]- Hint 2
> Run DFS/BFS from `(sr, sc)` over same-coloured neighbours. If `newColor` equals the original colour, return immediately, or the search never terminates.

## Brute Force

> [!note]- Pseudo Code
> ```
> old = image[sr][sc]; if old == newColor: return image
> mark = grid of false; mark[sr][sc] = true
> changed = true
> while changed:                       // grow the region one ring per sweep
>     changed = false
>     for each cell not marked with colour old:
>         if any 4-neighbour is marked: mark it; changed = true
> recolour all marked cells
> ```

> [!info] Complexity
> **Time:** `O((m·n)²)` · **Space:** `O(m·n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<int>> floodFill(vector<vector<int>>& image, int sr, int sc, int newColor) {
>         int m = image.size(), n = image[0].size(), old = image[sr][sc];
>         if (old == newColor) return image;
>         vector<vector<bool>> mark(m, vector<bool>(n, false));
>         mark[sr][sc] = true;
>         int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         bool changed = true;
>         while (changed) {  // full rescans until the region stops growing
>             changed = false;
>             for (int i = 0; i < m; i++)
>                 for (int j = 0; j < n; j++) {
>                     if (mark[i][j] || image[i][j] != old) continue;
>                     for (int d = 0; d < 4; d++) {
>                         int r = i + dr[d], c = j + dc[d];
>                         if (r >= 0 && r < m && c >= 0 && c < n && mark[r][c]) { mark[i][j] = true; changed = true; break; }
>                     }
>                 }
>         }
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++)
>                 if (mark[i][j]) image[i][j] = newColor;
>         return image;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> old = image[sr][sc]; if old == newColor: return image
> dfs(r, c):
>     if out of bounds or image[r][c] != old: return
>     image[r][c] = newColor
>     dfs on the 4 neighbours
> dfs(sr, sc)
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(m·n) recursion worst case`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void dfs(vector<vector<int>>& img, int r, int c, int old, int color) {
>         if (r < 0 || c < 0 || r >= (int)img.size() || c >= (int)img[0].size() || img[r][c] != old) return;
>         img[r][c] = color;  // recolouring doubles as the visited mark
>         dfs(img, r + 1, c, old, color); dfs(img, r - 1, c, old, color);
>         dfs(img, r, c + 1, old, color); dfs(img, r, c - 1, old, color);
>     }
> public:
>     vector<vector<int>> floodFill(vector<vector<int>>& image, int sr, int sc, int newColor) {
>         int old = image[sr][sc];
>         if (old != newColor) dfs(image, sr, sc, old, newColor);
>         return image;
>     }
> };
> ```

---
[[178-longest-subarray-with-sum-k|← Prev]] · [[00-index|All Problems]] · [[180-top-view-of-bt|Next →]]
