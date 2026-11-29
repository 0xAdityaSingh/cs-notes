---
number: 92
title: "Sudoku Solver"
difficulty: Pro
topics: [Recursion & Backtracking]
tags: [dsa, recursion-backtracking]
status: todo
---
# Sudoku Solver

<span class="badge pro">Pro</span> <span class="badge topic">Recursion & Backtracking</span>

> [!abstract] Problem
> Fill a partially filled 9 × 9 Sudoku `board` **in place** so that every row, every column and every 3 × 3 box contains the digits `1`–`9` exactly once. Empty cells are `'.'`. The puzzle has exactly one solution.

## Examples

> [!example] Example 1
> **Input:** `board` =
> `53..7....`
> `6..195...`
> `.98....6.`
> `8...6...3`
> `4..8.3..1`
> `7...2...6`
> `.6....28.`
> `...419..5`
> `....8..79`
> **Output:** 
> `534678912`
> `672195348`
> `198342567`
> `859761423`
> `426853791`
> `713924856`
> `961537284`
> `287419635`
> `345286179`
> **Explanation:** The classic puzzle: 51 empty cells filled.

> [!example] Example 2
> **Input:** the solved board with cell `(0, 0)` erased
> **Output:** `5` is written back into `(0, 0)`
> **Explanation:** Only `5` is missing from row 0.

> [!example] Example 3
> **Input:** the solved board with the whole last row erased
> **Output:** last row becomes `345286179`
> **Explanation:** Each column has exactly one digit missing.

## Constraints

- `board` is 9 × 9.
- Cells are digits `'1'`–`'9'` or `'.'`.
- The puzzle has exactly one solution.

## Hints

> [!tip]- Hint 1
> Backtracking: find an empty cell, try each digit that doesn't clash with its row, column or box, recurse, and undo on failure.

> [!tip]- Hint 2
> Speed it up with **bitmasks** for each row, column and box (O(1) clash checks), and always fill the empty cell with the **fewest** candidates first.

## Brute Force

> [!note]- Pseudo Code
> ```
> solve():
>     for each cell (r, c):
>         if board[r][c] == '.':
>             for d in '1'..'9':
>                 if valid(r, c, d):            // scan row, column and box
>                     board[r][c] = d
>                     if solve(): return true
>                     board[r][c] = '.'
>             return false
>     return true
> ```

> [!info] Complexity
> **Time:** `O(9^m), m = empty cells` · **Space:** `O(m) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool valid(vector<vector<char>>& b, int r, int c, char d) {
>         for (int i = 0; i < 9; i++) {
>             if (b[r][i] == d || b[i][c] == d) return false;
>             if (b[3 * (r / 3) + i / 3][3 * (c / 3) + i % 3] == d) return false;  // box
>         }
>         return true;
>     }
>     bool solve(vector<vector<char>>& b) {
>         for (int r = 0; r < 9; r++)
>             for (int c = 0; c < 9; c++)
>                 if (b[r][c] == '.') {
>                     for (char d = '1'; d <= '9'; d++)
>                         if (valid(b, r, c, d)) {
>                             b[r][c] = d;
>                             if (solve(b)) return true;
>                             b[r][c] = '.';  // undo
>                         }
>                     return false;
>                 }
>         return true;
>     }
> public:
>     void solveSudoku(vector<vector<char>>& board) { solve(board); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> rows[r], cols[c], boxes[b] = bitmasks of used digits
> solve():
>     pick the empty cell with the fewest candidates (most constrained)
>     if none: return true
>     for each candidate digit d (free in its row, column and box masks):
>         place d and set the bits
>         if solve(): return true
>         remove d and clear the bits
>     return false
> ```

> [!info] Complexity
> **Time:** `O(9^m) worst case, far fewer branches in practice` · **Space:** `O(m) recursion`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     int rows[9] = {}, cols[9] = {}, boxes[9] = {};
>     static int box(int r, int c) { return (r / 3) * 3 + c / 3; }
>     bool solve(vector<vector<char>>& b) {
>         int br = -1, bc = -1, bestMask = 0, bestCount = 10;
>         for (int r = 0; r < 9; r++)
>             for (int c = 0; c < 9; c++)
>                 if (b[r][c] == '.') {
>                     int mask = ~(rows[r] | cols[c] | boxes[box(r, c)]) & 0x1FF;  // free digits
>                     int cnt = __builtin_popcount(mask);
>                     if (cnt < bestCount) { bestCount = cnt; br = r; bc = c; bestMask = mask; }
>                 }
>         if (br == -1) return true;  // board full
>         for (int m = bestMask; m; m &= m - 1) {
>             int bit = m & -m, d = __builtin_ctz(m);
>             b[br][bc] = '1' + d;
>             rows[br] |= bit; cols[bc] |= bit; boxes[box(br, bc)] |= bit;
>             if (solve(b)) return true;
>             rows[br] ^= bit; cols[bc] ^= bit; boxes[box(br, bc)] ^= bit;
>             b[br][bc] = '.';
>         }
>         return false;
>     }
> public:
>     void solveSudoku(vector<vector<char>>& board) {
>         for (int r = 0; r < 9; r++)
>             for (int c = 0; c < 9; c++)
>                 if (board[r][c] != '.') {
>                     int bit = 1 << (board[r][c] - '1');
>                     rows[r] |= bit; cols[c] |= bit; boxes[box(r, c)] |= bit;
>                 }
>         solve(board);
>     }
> };
> ```

---
[[091-koko-eating-bananas|← Prev]] · [[00-index|All Problems]] · [[093-add-two-numbers-in-linked-list|Next →]]
