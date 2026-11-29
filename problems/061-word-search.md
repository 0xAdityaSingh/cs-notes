---
number: 61
title: "Word Search"
difficulty: Pro
topics: [Recursion & Backtracking, Matrix]
tags: [dsa, recursion-backtracking, matrix]
status: todo
---
# Word Search

<span class="badge pro">Pro</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Matrix</span>

> [!abstract] Problem
> Given an `m x n` grid of characters `board` and a string `word`, return `true` if `word` can be spelled by a path of **adjacent** cells (up, down, left, right). The same cell can't be used twice in one path.

## Examples

> [!example] Example 1
> **Input:** `board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]`, `word = "ABCCED"`
> **Output:** `true`

> [!example] Example 2
> **Input:** same board, `word = "SEE"`
> **Output:** `true`

> [!example] Example 3
> **Input:** same board, `word = "ABCB"`
> **Output:** `false`
> **Explanation:** The path would have to reuse the `B` cell.

## Constraints

- `1 <= m, n <= 6`
- `1 <= word.length <= 15`
- Board and word contain English letters.

## Hints

> [!tip]- Hint 1
> Start a depth-first search from every cell that matches `word[0]`, trying all four directions for the next letter and undoing your choice when a path fails.

> [!tip]- Hint 2
> Mark cells as used **in place** (overwrite with `#`, then restore) instead of copying a visited grid. Also prune early: if the board doesn't contain enough of some letter, return `false` before searching.

## Brute Force

> [!note]- Pseudo Code
> ```
> for each cell (r, c):
>     if dfs(r, c, 0, fresh visited grid): return true
> return false
>
> dfs(r, c, i, visited):
>     if i == word.length: return true
>     if out of bounds or visited[r][c] or board[r][c] != word[i]: return false
>     copy visited, mark (r, c)                  // copies a grid at every step
>     return dfs on the 4 neighbours with i + 1
> ```

> [!info] Complexity
> **Time:** `O(m·n · 4^L · m·n) with the grid copies` · **Space:** `O(L · m·n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool dfs(vector<vector<char>>& b, const string& w, int r, int c, int i, vector<vector<bool>> seen) {
>         if (i == (int)w.size()) return true;
>         if (r < 0 || c < 0 || r >= (int)b.size() || c >= (int)b[0].size() || seen[r][c] || b[r][c] != w[i]) return false;
>         seen[r][c] = true;  // seen is passed by value: a full copy per call
>         return dfs(b, w, r + 1, c, i + 1, seen) || dfs(b, w, r - 1, c, i + 1, seen) ||
>                dfs(b, w, r, c + 1, i + 1, seen) || dfs(b, w, r, c - 1, i + 1, seen);
>     }
> public:
>     bool exist(vector<vector<char>>& board, string word) {
>         vector<vector<bool>> seen(board.size(), vector<bool>(board[0].size(), false));
>         for (int r = 0; r < (int)board.size(); r++)
>             for (int c = 0; c < (int)board[0].size(); c++)
>                 if (dfs(board, word, r, c, 0, seen)) return true;
>         return false;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if some letter appears in word more often than on the board: return false
> if word's last letter is rarer on the board than its first: reverse word   // fewer starts
> for each cell: if dfs(r, c, 0): return true
> return false
>
> dfs(r, c, i):
>     if i == word.length: return true
>     if out of bounds or board[r][c] != word[i]: return false
>     tmp = board[r][c], board[r][c] = '#'       // mark used in place
>     found = dfs on the 4 neighbours with i + 1
>     board[r][c] = tmp                          // undo
>     return found
> ```

> [!info] Complexity
> **Time:** `O(m·n · 3^L), with pruning in practice` · **Space:** `O(L) recursion`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     bool dfs(vector<vector<char>>& b, const string& w, int r, int c, int i) {
>         if (i == (int)w.size()) return true;
>         if (r < 0 || c < 0 || r >= (int)b.size() || c >= (int)b[0].size() || b[r][c] != w[i]) return false;
>         char tmp = b[r][c];
>         b[r][c] = '#';  // mark used without copying anything
>         bool found = dfs(b, w, r + 1, c, i + 1) || dfs(b, w, r - 1, c, i + 1) ||
>                      dfs(b, w, r, c + 1, i + 1) || dfs(b, w, r, c - 1, i + 1);
>         b[r][c] = tmp;
>         return found;
>     }
> public:
>     bool exist(vector<vector<char>>& board, string word) {
>         unordered_map<char, int> have, need;
>         for (auto& row : board) for (char ch : row) have[ch]++;
>         for (char ch : word) if (++need[ch] > have[ch]) return false;   // impossible: prune
>         if (have[word.back()] < have[word.front()]) reverse(word.begin(), word.end());
>         for (int r = 0; r < (int)board.size(); r++)
>             for (int c = 0; c < (int)board[0].size(); c++)
>                 if (dfs(board, word, r, c, 0)) return true;
>         return false;
>     }
> };
> ```

---
[[060-maximum-profit-in-job-scheduling|← Prev]] · [[00-index|All Problems]] · [[062-find-minimum-in-rotated-sorted-array|Next →]]
