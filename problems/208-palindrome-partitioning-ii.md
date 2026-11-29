---
number: 208
title: "Palindrome Partitioning II"
difficulty: Pro
topics: [Dynamic Programming, Strings]
tags: [dsa, dynamic-programming, strings]
status: todo
---
# Palindrome Partitioning II

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s`, partition it so that **every piece is a palindrome**. Return the **minimum number of cuts** needed.

## Examples

> [!example] Example 1
> **Input:** `s = "aab"`
> **Output:** `1`
> **Explanation:** `"aa" | "b"`.

> [!example] Example 2
> **Input:** `s = "ababbbabbababa"`
> **Output:** `3`
> **Explanation:** `"a" | "babbbab" | "b" | "ababa"`.

> [!example] Example 3
> **Input:** `s = "a"`
> **Output:** `0`
> **Explanation:** Already a palindrome.

## Constraints

- `1 <= s.length <= 2000`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> Try every first piece `s[i..j]` that is a palindrome and recurse on the rest; the answer is `1 + ` the best of those. Plain recursion repeats a lot of work.

> [!tip]- Hint 2
> Precompute `pal[i][j]` (is `s[i..j]` a palindrome) in O(n²). Then `cuts[j]` = minimum cuts for the prefix `s[0..j]`: `0` if the whole prefix is a palindrome, else `min(cuts[i-1] + 1)` over palindromic `s[i..j]`.

## Brute Force

> [!note]- Pseudo Code
> ```
> solve(i):                          // min pieces for s[i..n-1]
>     if i == n: return 0
>     best = infinity
>     for j from i to n-1:
>         if s[i..j] is a palindrome (check by scanning):
>             best = min(best, 1 + solve(j + 1))
>     return best
> return solve(0) - 1
> ```

> [!info] Complexity
> **Time:** `O(2^n · n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool isPal(const string& s, int i, int j) {
>         while (i < j) if (s[i++] != s[j--]) return false;
>         return true;
>     }
>     int pieces(const string& s, int i) {
>         if (i == (int)s.size()) return 0;
>         int best = INT_MAX;
>         for (int j = i; j < (int)s.size(); j++)
>             if (isPal(s, i, j)) best = min(best, 1 + pieces(s, j + 1));  // re-solves suffixes
>         return best;
>     }
> public:
>     int minCut(string s) { return pieces(s, 0) - 1; }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> pal[i][j] = (s[i] == s[j]) and (j - i < 2 or pal[i+1][j-1])     // fill by increasing length
> for j from 0 to n-1:
>     if pal[0][j]: cuts[j] = 0
>     else: cuts[j] = min over i in 1..j with pal[i][j] of cuts[i-1] + 1
> return cuts[n-1]
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n²)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minCut(string s) {
>         int n = s.size();
>         vector<vector<bool>> pal(n, vector<bool>(n, false));
>         for (int i = n - 1; i >= 0; i--)
>             for (int j = i; j < n; j++)
>                 pal[i][j] = s[i] == s[j] && (j - i < 2 || pal[i + 1][j - 1]);
>         vector<int> cuts(n);
>         for (int j = 0; j < n; j++) {
>             if (pal[0][j]) { cuts[j] = 0; continue; }  // whole prefix is a palindrome
>             cuts[j] = j;
>             for (int i = 1; i <= j; i++)
>                 if (pal[i][j]) cuts[j] = min(cuts[j], cuts[i - 1] + 1);
>         }
>         return cuts[n - 1];
>     }
> };
> ```

---
[[207-maximum-xor-of-two-numbers-in-an-array|← Prev]] · [[00-index|All Problems]] · [[209-jump-game-ii|Next →]]
