---
number: 148
title: "Longest Palindromic Subsequence"
difficulty: Core
topics: [Dynamic Programming, Strings]
tags: [dsa, dynamic-programming, strings]
status: todo
---
# Longest Palindromic Subsequence

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s`, return the length of its **longest palindromic subsequence**: the longest sequence of characters, kept in order but not necessarily contiguous, that reads the same forwards and backwards.

## Examples

> [!example] Example 1
> **Input:** `s = "bbbab"`
> **Output:** `4`
> **Explanation:** `"bbbb"`.

> [!example] Example 2
> **Input:** `s = "cbbd"`
> **Output:** `2`
> **Explanation:** `"bb"`.

> [!example] Example 3
> **Input:** `s = "a"`
> **Output:** `1`

## Constraints

- `1 <= s.length <= 1000`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> Look at the two ends `s[i]` and `s[j]`: if they match, both can be the outer pair of the palindrome; if not, drop one end.

> [!tip]- Hint 2
> That gives `lps(i, j) = 2 + lps(i+1, j-1)` on a match, else `max(lps(i+1, j), lps(i, j-1))`. Fill it bottom-up by increasing length, keeping just one row. (Equivalently: the LCS of `s` and its reverse.)

## Brute Force

> [!note]- Pseudo Code
> ```
> lps(i, j):
>     if i > j: return 0
>     if i == j: return 1
>     if s[i] == s[j]: return 2 + lps(i+1, j-1)
>     return max(lps(i+1, j), lps(i, j-1))
> return lps(0, n-1)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int lps(const string& s, int i, int j) {
>         if (i > j) return 0;
>         if (i == j) return 1;
>         if (s[i] == s[j]) return 2 + lps(s, i + 1, j - 1);
>         return max(lps(s, i + 1, j), lps(s, i, j - 1));  // re-solves the same (i, j) many times
>     }
> public:
>     int longestPalindromeSubseq(string s) { return lps(s, 0, (int)s.size() - 1); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp[j] = lps(i, j) for the current i (iterate i from n-1 down to 0)
> for i from n-1 down to 0:
>     prev = 0                     // lps(i+1, j-1) for the next j
>     dp[i] = 1
>     for j from i+1 to n-1:
>         keep = dp[j]             // lps(i+1, j)
>         dp[j] = s[i] == s[j] ? prev + 2 : max(dp[j], dp[j-1])
>         prev = keep
> return dp[n-1]
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int longestPalindromeSubseq(string s) {
>         int n = s.size();
>         vector<int> dp(n, 0);  // dp[j] = lps(i, j) for the current i
>         for (int i = n - 1; i >= 0; i--) {
>             int prev = 0;      // lps(i+1, j-1)
>             dp[i] = 1;
>             for (int j = i + 1; j < n; j++) {
>                 int keep = dp[j];  // lps(i+1, j), needed as the next prev
>                 dp[j] = s[i] == s[j] ? prev + 2 : max(dp[j], dp[j - 1]);
>                 prev = keep;
>             }
>         }
>         return dp[n - 1];
>     }
> };
> ```

---
[[147-implement-queue-using-arrays|← Prev]] · [[00-index|All Problems]] · [[149-rotate-a-ll|Next →]]
