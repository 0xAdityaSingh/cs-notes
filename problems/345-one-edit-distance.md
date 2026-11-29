---
number: 345
title: "One Edit Distance"
difficulty: Core
topics: [Strings, Two Pointers]
tags: [dsa, strings, two-pointers]
status: todo
---
# One Edit Distance

<span class="badge core">Core</span> <span class="badge topic">Strings</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Given two strings `s` and `t`, return `true` if they are **exactly one edit apart**. An edit is one of:
> - insert one character,
> - delete one character,
> - replace one character with a different character.

## Examples

> [!example] Example 1
> **Input:** `s = "ab"`, `t = "acb"`
> **Output:** `true`
> **Explanation:** Insert `c` into `s`.

> [!example] Example 2
> **Input:** `s = ""`, `t = ""`
> **Output:** `false`
> **Explanation:** The strings are equal: zero edits, not one.

> [!example] Example 3
> **Input:** `s = "cab"`, `t = "ad"`
> **Output:** `false`
> **Explanation:** They need at least two edits.

## Constraints

- `0 <= s.length, t.length <= 10^4`
- `s` and `t` consist of lowercase letters, uppercase letters and digits.

## Hints

> [!tip]- Hint 1
> If the lengths differ by more than one, the answer is `false` straight away. Otherwise find the **first position** where they differ.

> [!tip]- Hint 2
> At that first mismatch: if the lengths are equal, the rest must match after skipping one character in **both**; if `t` is longer, the rest must match after skipping one character in `t` only.

## Brute Force

> [!note]- Pseudo Code
> ```
> compute the full edit distance with DP:
>     dp[i][j] = edits to turn s[0..i) into t[0..j)
>     dp[i][j] = dp[i-1][j-1] if s[i-1] == t[j-1]
>              else 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
> return dp[n][m] == 1
> ```

> [!info] Complexity
> **Time:** `O(n·m)` · **Space:** `O(n·m)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isOneEditDistance(string s, string t) {
>         int n = s.size(), m = t.size();
>         vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
>         for (int i = 0; i <= n; i++) dp[i][0] = i;
>         for (int j = 0; j <= m; j++) dp[0][j] = j;
>         for (int i = 1; i <= n; i++)
>             for (int j = 1; j <= m; j++)
>                 dp[i][j] = s[i - 1] == t[j - 1] ? dp[i - 1][j - 1]
>                                                  : 1 + min({dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]});
>         return dp[n][m] == 1;  // full Levenshtein distance, then compare
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> make s the shorter string
> if len(t) - len(s) > 1: return false
> for i from 0 to len(s)-1:
>     if s[i] != t[i]:
>         if same length: return s[i+1..] == t[i+1..]   // replace
>         else: return s[i..] == t[i+1..]               // insert into s
> return len(t) == len(s) + 1                          // only t has one extra char at the end
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isOneEditDistance(string s, string t) {
>         if (s.size() > t.size()) swap(s, t);  // s is the shorter one
>         int n = s.size(), m = t.size();
>         if (m - n > 1) return false;
>         for (int i = 0; i < n; i++)
>             if (s[i] != t[i]) {
>                 if (n == m) return s.compare(i + 1, n, t, i + 1, m) == 0;  // replace s[i]
>                 return s.compare(i, n, t, i + 1, m) == 0;                  // insert t[i] into s
>             }
>         return m == n + 1;  // equal prefix: only an extra last char in t counts
>     }
> };
> ```

---
[[344-moving-average-from-data-stream|← Prev]] · [[00-index|All Problems]] · [[346-single-number-iii|Next →]]
