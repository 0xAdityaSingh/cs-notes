---
number: 308
title: "Best Meeting Point"
difficulty: Pro
topics: [Mathematics, Sorting]
tags: [dsa, mathematics, sorting]
status: todo
---
# Best Meeting Point

<span class="badge pro">Pro</span> <span class="badge topic">Mathematics</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> A group of friends live in an `m x n` grid where `grid[i][j] = 1` marks a home. They want to meet at one cell so that the **total travel distance** is minimal, where distance is the **Manhattan distance** `|r1 - r2| + |c1 - c2|`.
>
> Return that minimal total distance. The meeting cell can be any cell, including a home.

## Examples

> [!example] Example 1
> **Input:** `grid = [[1,0,0,0,1], [0,0,0,0,0], [0,0,1,0,0]]`
> **Output:** `6`
> **Explanation:** Meeting at `(0, 2)`: distances 2 + 2 + 2 = 6.

> [!example] Example 2
> **Input:** `grid = [[1,1]]`
> **Output:** `1`
> **Explanation:** Meet at either home; the other walks 1 step.

> [!example] Example 3
> **Input:** `grid = [[1,0], [0,1]]`
> **Output:** `2`
> **Explanation:** Any cell on a shortest path between the two homes gives 2.

## Constraints

- `1 <= m, n <= 200`
- `grid[i][j]` is `0` or `1`
- There are at least two homes.

## Hints

> [!tip]- Hint 1
> Manhattan distance splits into a row part and a column part, and you can minimise each **independently**.

> [!tip]- Hint 2
> In one dimension the sum of `|x - p|` is minimised at the **median** of the positions. Collect rows in order and columns in order (scan column by column), so no sort is needed.

## Brute Force

> [!note]- Pseudo Code
> ```
> homes = list of all (r, c) with grid[r][c] == 1
> best = infinity
> for every cell (i, j):
>     total = sum over homes of |r - i| + |c - j|
>     best = min(best, total)
> return best
> ```

> [!info] Complexity
> **Time:** `O(m · n · h), h = number of homes` · **Space:** `O(h)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minTotalDistance(vector<vector<int>>& grid) {
>         int m = grid.size(), n = grid[0].size();
>         vector<pair<int, int>> homes;
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++)
>                 if (grid[i][j]) homes.push_back({i, j});
>         int best = INT_MAX;
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++) {  // try every meeting cell
>                 int total = 0;
>                 for (auto [r, c] : homes) total += abs(r - i) + abs(c - j);
>                 best = min(best, total);
>             }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> rows = row index of each home, scanning row by row    (already sorted)
> cols = column index of each home, scanning column by column (already sorted)
> mr = rows[len/2], mc = cols[len/2]                     // medians
> return sum |r - mr| + sum |c - mc|
> ```

> [!info] Complexity
> **Time:** `O(m · n)` · **Space:** `O(h)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     int cost(const vector<int>& pos) {
>         int med = pos[pos.size() / 2], total = 0;  // median minimises sum of |x - p|
>         for (int p : pos) total += abs(p - med);
>         return total;
>     }
> public:
>     int minTotalDistance(vector<vector<int>>& grid) {
>         int m = grid.size(), n = grid[0].size();
>         vector<int> rows, cols;
>         for (int i = 0; i < m; i++)
>             for (int j = 0; j < n; j++)
>                 if (grid[i][j]) rows.push_back(i);  // row-major scan: rows sorted
>         for (int j = 0; j < n; j++)
>             for (int i = 0; i < m; i++)
>                 if (grid[i][j]) cols.push_back(j);  // column-major scan: cols sorted
>         return cost(rows) + cost(cols);
>     }
> };
> ```

---
[[307-count-of-subarrays-with-sum-divisible-by-k|← Prev]] · [[00-index|All Problems]] · [[309-split-array-largest-sum|Next →]]
