---
number: 25
title: "Longest Common Subsequence"
difficulty: Core
topics: [Dynamic Programming, Strings]
tags: [dsa, dynamic-programming, strings]
status: todo
---
# Longest Common Subsequence

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given two strings `text1` and `text2`, return the length of their **longest common subsequence**. If there isn't one, return `0`.
> - A subsequence keeps the original order but may skip characters.

## Examples

> [!example] Example 1
> **Input:** `text1 = "abcde"`, `text2 = "ace"`
> **Output:** `3`
> **Explanation:** `"ace"`.

> [!example] Example 2
> **Input:** `text1 = "abc"`, `text2 = "abc"`
> **Output:** `3`
> **Explanation:** The strings are equal.

> [!example] Example 3
> **Input:** `text1 = "abc"`, `text2 = "def"`
> **Output:** `0`
> **Explanation:** No common characters.

## Constraints

- `1 <= text1.length, text2.length <= 1000`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> Compare the last characters. If they match, they're part of the LCS; if not, drop one of them and try both options.

> [!tip]- Hint 2
> That recursion has overlapping subproblems `lcs(i, j)`. Fill a DP table bottom-up; you only need the **previous row**.

## Brute Force

> [!note]- Pseudo Code
> ```
> lcs(i, j):     // prefixes text1[0..i-1], text2[0..j-1]
>     if i == 0 or j == 0: return 0
>     if text1[i-1] == text2[j-1]: return 1 + lcs(i-1, j-1)
>     return max(lcs(i-1, j), lcs(i, j-1))
>
> return lcs(n, m)
> ```

> [!info] Complexity
> **Time:** `O(2^(n+m))` · **Space:** `O(n + m) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int lcs(const string& a, const string& b, int i, int j) {
>         if (i == 0 || j == 0) return 0;
>         if (a[i - 1] == b[j - 1]) return 1 + lcs(a, b, i - 1, j - 1);
>         return max(lcs(a, b, i - 1, j), lcs(a, b, i, j - 1));  // drop one char
>     }
> public:
>     int longestCommonSubsequence(string text1, string text2) {
>         return lcs(text1, text2, text1.size(), text2.size());
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> prev = array of m+1 zeros
> for i from 1 to n:
>     curr = array of m+1 zeros
>     for j from 1 to m:
>         if text1[i-1] == text2[j-1]: curr[j] = 1 + prev[j-1]
>         else: curr[j] = max(prev[j], curr[j-1])
>     prev = curr
> return prev[m]
> ```

> [!info] Complexity
> **Time:** `O(n·m)` · **Space:** `O(m)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int longestCommonSubsequence(string text1, string text2) {
>         int n = text1.size(), m = text2.size();
>         vector<int> prev(m + 1, 0), curr(m + 1, 0);
>         for (int i = 1; i <= n; i++) {
>             for (int j = 1; j <= m; j++)
>                 curr[j] = text1[i - 1] == text2[j - 1] ? 1 + prev[j - 1]
>                                                        : max(prev[j], curr[j - 1]);
>             swap(prev, curr);
>         }
>         return prev[m];
>     }
> };
> ```

---
[[024-jump-game-i|← Prev]] · [[00-index|All Problems]] · [[026-combination-sum|Next →]]
