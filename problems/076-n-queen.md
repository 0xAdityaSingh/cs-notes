---
number: 76
title: "N-Queens"
difficulty: Pro
topics: [Recursion & Backtracking]
tags: [dsa, recursion-backtracking]
status: todo
---
# N-Queens

<span class="badge pro">Pro</span> <span class="badge topic">Recursion & Backtracking</span>

> [!abstract] Problem
> Place `n` queens on an `n x n` chessboard so that **no two queens attack** each other (no shared row, column or diagonal). Return **all distinct solutions**, each as a list of strings where `'Q'` is a queen and `'.'` is empty. Any order is fine.

## Examples

> [!example] Example 1
> **Input:** `n = 4`
> **Output:** `[[".Q..","...Q","Q...","..Q."], ["..Q.","Q...","...Q",".Q.."]]`
> **Explanation:** Exactly two arrangements work on a 4 x 4 board.

> [!example] Example 2
> **Input:** `n = 1`
> **Output:** `[["Q"]]`

> [!example] Example 3
> **Input:** `n = 3`
> **Output:** `[]`
> **Explanation:** No arrangement works for 2 or 3 queens.

## Constraints

- `1 <= n <= 9`

## Hints

> [!tip]- Hint 1
> Exactly one queen goes in each row. So a solution is just a choice of column per row, i.e. a **permutation** of columns, as long as no two queens share a diagonal.

> [!tip]- Hint 2
> Backtrack row by row. Keep three sets: used columns, used `row - col` diagonals and used `row + col` anti-diagonals. Only place a queen where all three are free, which prunes almost everything.

## Brute Force

> [!note]- Pseudo Code
> ```
> cols = [0, 1, ..., n-1]
> for each permutation of cols:          // queen in row r at column cols[r]
>     if no two rows r1, r2 have |cols[r1] - cols[r2]| == |r1 - r2|:
>         add the board for this permutation
> ```

> [!info] Complexity
> **Time:** `O(n! · n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<string>> solveNQueens(int n) {
>         vector<int> cols(n);
>         iota(cols.begin(), cols.end(), 0);
>         vector<vector<string>> result;
>         do {
>             bool ok = true;   // rows and columns are distinct by construction; check diagonals
>             for (int a = 0; a < n && ok; a++)
>                 for (int b = a + 1; b < n && ok; b++)
>                     if (abs(cols[a] - cols[b]) == b - a) ok = false;
>             if (!ok) continue;
>             vector<string> board(n, string(n, '.'));
>             for (int r = 0; r < n; r++) board[r][cols[r]] = 'Q';
>             result.push_back(board);
>         } while (next_permutation(cols.begin(), cols.end()));
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> place(row):
>     if row == n: save board; return
>     for col from 0 to n-1:
>         if col, row-col and row+col are all unused:
>             mark them, put Q at (row, col)
>             place(row + 1)
>             unmark them, remove Q
> place(0)
> ```

> [!info] Complexity
> **Time:** `O(n!) with heavy pruning` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     vector<vector<string>> result;
>     vector<string> board;
>     vector<bool> col, diag, anti;
>     int n = 0;
>     void place(int row) {
>         if (row == n) { result.push_back(board); return; }
>         for (int c = 0; c < n; c++) {
>             if (col[c] || diag[row - c + n - 1] || anti[row + c]) continue;
>             col[c] = diag[row - c + n - 1] = anti[row + c] = true;
>             board[row][c] = 'Q';
>             place(row + 1);
>             board[row][c] = '.';
>             col[c] = diag[row - c + n - 1] = anti[row + c] = false;
>         }
>     }
> public:
>     vector<vector<string>> solveNQueens(int size) {
>         n = size;
>         result.clear();
>         board.assign(n, string(n, '.'));
>         col.assign(n, false); diag.assign(2 * n - 1, false); anti.assign(2 * n - 1, false);
>         place(0);
>         return result;
>     }
> };
> ```

---
[[075-check-if-a-tree-is-a-bst-or-not|← Prev]] · [[00-index|All Problems]] · [[077-search-in-a-2d-matrix|Next →]]
