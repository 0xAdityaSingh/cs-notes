---
number: 298
title: "Design Tic-Tac-Toe"
difficulty: Core
topics: [Arrays, Design]
tags: [dsa, arrays, design]
status: todo
---
# Design Tic-Tac-Toe

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Design a Tic-Tac-Toe game on an `n x n` board for two players:
> - `TicTacToe(n)`: create an empty board.
> - `move(row, col, player)`: `player` (1 or 2) places a mark on the empty cell `(row, col)`. Return `player` if this move wins (a full row, column or diagonal of their marks), otherwise `0`.
>
> Moves are always valid and no move happens after someone has won.

## Examples

> [!example] Example 1
> **Input:** `n = 3`; moves `(0,0,1)`, `(0,2,2)`, `(2,2,1)`, `(1,1,2)`, `(2,0,1)`, `(1,0,2)`, `(2,1,1)`
> **Output:** `0, 0, 0, 0, 0, 0, 1`
> **Explanation:** Player 1 completes the bottom row.

> [!example] Example 2
> **Input:** `n = 2`; moves `(0,0,2)`, `(1,0,1)`, `(1,1,2)`
> **Output:** `0, 0, 2`
> **Explanation:** Player 2 completes the main diagonal.

> [!example] Example 3
> **Input:** `n = 1`; move `(0,0,1)`
> **Output:** `1`
> **Explanation:** On a 1x1 board the first move wins.

## Constraints

- `1 <= n <= 100`
- `player` is 1 or 2
- At most `n²` calls to `move`.

## Hints

> [!tip]- Hint 1
> Storing the board and re-checking the move's row, column and both diagonals takes O(n) per move. Re-checking the whole board takes O(n²).

> [!tip]- Hint 2
> Give player 1 a `+1` and player 2 a `−1`, and keep a running sum for each row, each column and the two diagonals. A sum reaching `±n` is a win, in O(1).

## Brute Force

> [!note]- Pseudo Code
> ```
> board = n x n grid of 0
> move(r, c, player):
>     board[r][c] = player
>     for every row, column and both diagonals:
>         if all n cells equal player: return player
>     return 0
> ```

> [!info] Complexity
> **Time:** `O(n²) per move` · **Space:** `O(n²)`

> [!warning]- C++ Code
> ```cpp
> class TicTacToe {
>     int n;
>     vector<vector<int>> board;
>     bool full(int player, int r0, int c0, int dr, int dc) {
>         for (int k = 0; k < n; k++)
>             if (board[r0 + k * dr][c0 + k * dc] != player) return false;
>         return true;
>     }
> public:
>     TicTacToe(int n) : n(n), board(n, vector<int>(n, 0)) {}
>     int move(int row, int col, int player) {
>         board[row][col] = player;
>         for (int i = 0; i < n; i++)  // every row and column
>             if (full(player, i, 0, 0, 1) || full(player, 0, i, 1, 0)) return player;
>         if (full(player, 0, 0, 1, 1) || full(player, 0, n - 1, 1, -1)) return player;
>         return 0;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> rows[n], cols[n], diag, anti = 0
> move(r, c, player):
>     v = (player == 1) ? +1 : -1
>     rows[r] += v; cols[c] += v
>     if r == c: diag += v
>     if r + c == n - 1: anti += v
>     if any of rows[r], cols[c], diag, anti has absolute value n: return player
>     return 0
> ```

> [!info] Complexity
> **Time:** `O(1) per move` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class TicTacToe {
>     int n, diag = 0, anti = 0;
>     vector<int> rows, cols;
> public:
>     TicTacToe(int n) : n(n), rows(n, 0), cols(n, 0) {}
>     int move(int row, int col, int player) {
>         int v = player == 1 ? 1 : -1;  // the two players cancel out
>         rows[row] += v; cols[col] += v;
>         if (row == col) diag += v;
>         if (row + col == n - 1) anti += v;
>         if (abs(rows[row]) == n || abs(cols[col]) == n || abs(diag) == n || abs(anti) == n) return player;
>         return 0;
>     }
> };
> ```

---
[[297-capacity-to-ship-packages-within-d-days|← Prev]] · [[00-index|All Problems]] · [[299-fibonacci-number|Next →]]
