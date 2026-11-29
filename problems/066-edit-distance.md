---
number: 66
title: "Edit Distance"
difficulty: Pro
topics: [Dynamic Programming, Strings]
tags: [dsa, dynamic-programming, strings]
status: todo
---
# Edit Distance

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given two strings `word1` and `word2`, return the **minimum number of operations** needed to convert `word1` into `word2`. Each operation is one of:
> - **Insert** a character
> - **Delete** a character
> - **Replace** a character

## Examples

> [!example] Example 1
> **Input:** `word1 = "horse"`, `word2 = "ros"`
> **Output:** `3`
> **Explanation:** horse → rorse (replace h) → rose (delete r) → ros (delete e).

> [!example] Example 2
> **Input:** `word1 = "intention"`, `word2 = "execution"`
> **Output:** `5`

> [!example] Example 3
> **Input:** `word1 = ""`, `word2 = "abc"`
> **Output:** `3`
> **Explanation:** Insert all three characters.

## Constraints

- `0 <= word1.length, word2.length <= 500`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> Look at the last characters. If they match, no operation is needed for them. If not, try insert, delete and replace, and take the best.

> [!tip]- Hint 2
> Let `dp[i][j]` be the answer for the first `i` chars of `word1` and first `j` chars of `word2`. Each cell depends on its left, upper and upper-left neighbours, so one row (plus a saved diagonal) is enough.

## Brute Force

> [!note]- Pseudo Code
> ```
> solve(i, j):          // first i chars of word1 -> first j chars of word2
>     if i == 0: return j
>     if j == 0: return i
>     if word1[i-1] == word2[j-1]: return solve(i-1, j-1)
>     return 1 + min(solve(i, j-1),      // insert
>                    solve(i-1, j),      // delete
>                    solve(i-1, j-1))    // replace
> ```

> [!info] Complexity
> **Time:** `O(3^(n+m))` · **Space:** `O(n + m) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int solve(const string& a, const string& b, int i, int j) {
>         if (i == 0) return j;
>         if (j == 0) return i;
>         if (a[i - 1] == b[j - 1]) return solve(a, b, i - 1, j - 1);
>         return 1 + min({solve(a, b, i, j - 1), solve(a, b, i - 1, j), solve(a, b, i - 1, j - 1)});
>     }
> public:
>     int minDistance(string word1, string word2) {
>         return solve(word1, word2, word1.size(), word2.size());
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> prev[j] = j for j in 0..m          // word1 empty
> for i from 1 to n:
>     cur[0] = i
>     for j from 1 to m:
>         if word1[i-1] == word2[j-1]: cur[j] = prev[j-1]
>         else: cur[j] = 1 + min(cur[j-1], prev[j], prev[j-1])
>     prev = cur
> return prev[m]
> ```

> [!info] Complexity
> **Time:** `O(n·m)` · **Space:** `O(m)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minDistance(string word1, string word2) {
>         int n = word1.size(), m = word2.size();
>         vector<int> prev(m + 1), cur(m + 1);
>         for (int j = 0; j <= m; j++) prev[j] = j;
>         for (int i = 1; i <= n; i++) {
>             cur[0] = i;
>             for (int j = 1; j <= m; j++)
>                 cur[j] = word1[i - 1] == word2[j - 1] ? prev[j - 1]
>                                                       : 1 + min({cur[j - 1], prev[j], prev[j - 1]});
>             swap(prev, cur);
>         }
>         return prev[m];
>     }
> };
> ```

---
[[065-merge-two-sorted-lists|← Prev]] · [[00-index|All Problems]] · [[067-minimum-window-substring|Next →]]
