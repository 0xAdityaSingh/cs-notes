---
number: 232
title: "Surrounded Regions"
difficulty: Core
topics: [Graphs, DFS]
tags: [dsa, graphs, dfs]
status: todo
---
# Surrounded Regions

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">DFS</span>

> [!abstract] Problem
> Given an `m x n` board of `'X'` and `'O'`, **capture** every region of `'O'` that is completely surrounded by `'X'`: flip all its cells to `'X'`.
> - A region is a group of `'O'` cells connected horizontally or vertically.
> - A region that touches the border of the board is **not** surrounded and stays as it is.
> - Modify the board in place.

## Examples

> [!example] Example 1
> **Input:** `board = [[X,X,X,X],[X,O,O,X],[X,X,O,X],[X,O,X,X]]`
> **Output:** `[[X,X,X,X],[X,X,X,X],[X,X,X,X],[X,O,X,X]]`
> **Explanation:** The middle region is enclosed and flips; the `O` in the bottom row touches the border and stays.

> [!example] Example 2
> **Input:** `board = [[X]]`
> **Output:** `[[X]]`
> **Explanation:** Nothing to capture.

> [!example] Example 3
> **Input:** `board = [[O,O],[O,O]]`
> **Output:** `[[O,O],[O,O]]`
> **Explanation:** Every cell is on the border, so nothing is surrounded.

## Constraints

- `1 <= m, n <= 200`
- `board[i][j]` is `'X'` or `'O'`

## Hints

> [!tip]- Hint 1
> Flip the question: instead of finding regions that are surrounded, find the ones that are **not**. Which `'O'` cells can never be captured?

> [!tip]- Hint 2
> Run DFS/BFS from every `'O'` on the border and mark everything it reaches as safe. Afterwards, every unmarked `'O'` is surrounded.

## Brute Force

> [!note]- Pseudo Code
> ```
> for each cell (i, j) with board[i][j] == 'O':
>     BFS from (i, j) over 'O' cells (fresh visited set)
>     if the BFS never reaches a border cell: remember (i, j) as surrounded
> flip every remembered cell to 'X'
> ```

> [!info] Complexity
> **Time:** `O((m·n)²)` · **Space:** `O(m·n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool reachesBorder(vector<vector<char>>& b, int si, int sj) {
>         int m = b.size(), n = b[0].size();
>         vector<vector<bool>> seen(m, vector<bool>(n, false));
>         queue<pair<int, int>> q; q.push({si, sj}); seen[si][sj] = true;
>         int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
>         while (!q.empty()) {
>             auto [r, c] = q.front(); q.pop();
>             if (r == 0 || c == 0 || r == m - 1 || c == n - 1) return true;
>             for (int k = 0; k < 4; k++) {
>                 int nr = r + dr[k], nc = c + dc[k];
>                 if (b[nr][nc] == 'O' && !seen[nr][nc]) { seen[nr][nc] = true; q.push({nr, nc}); }
>             }
>         }
>         return false;
>     }
> public:
>     void solve(vector<vector<char>>& board) {
>         vector<pair<int, int>> flip;
>         for (int i = 0; i < (int)board.size(); i++)
>             for (int j = 0; j < (int)board[0].size(); j++)
>                 if (board[i][j] == 'O' && !reachesBorder(board, i, j))  // fresh search per cell
>                     flip.push_back({i, j});
>         for (auto [i, j] : flip) board[i][j] = 'X';
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> for each border cell holding 'O':
>     dfs(cell): mark it '#' and recurse into neighbouring 'O' cells
> for every cell:
>     'O' -> 'X'     (never reached from the border, so surrounded)
>     '#' -> 'O'     (connected to the border, restore it)
> ```

> [!info] Complexity
> **Time:** `O(m·n)` · **Space:** `O(m·n) recursion in the worst case`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void mark(vector<vector<char>>& b, int i, int j) {
>         if (i < 0 || j < 0 || i >= (int)b.size() || j >= (int)b[0].size() || b[i][j] != 'O') return;
>         b[i][j] = '#';  // safe: connected to the border
>         mark(b, i + 1, j); mark(b, i - 1, j); mark(b, i, j + 1); mark(b, i, j - 1);
>     }
> public:
>     void solve(vector<vector<char>>& board) {
>         int m = board.size(), n = board[0].size();
>         for (int i = 0; i < m; i++) { mark(board, i, 0); mark(board, i, n - 1); }
>         for (int j = 0; j < n; j++) { mark(board, 0, j); mark(board, m - 1, j); }
>         for (auto& row : board)
>             for (char& c : row) c = (c == '#') ? 'O' : 'X';
>     }
> };
> ```

---
[[231-find-median-in-a-stream|← Prev]] · [[00-index|All Problems]] · [[233-set-difference-of-two-arrays|Next →]]
