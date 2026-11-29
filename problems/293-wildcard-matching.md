---
number: 293
title: "Wildcard Matching"
difficulty: Pro
topics: [Dynamic Programming, Strings]
tags: [dsa, dynamic-programming, strings]
status: todo
---
# Wildcard Matching

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s` and a pattern `p`, return `true` if the pattern matches the **entire** string, where:
> - `'?'` matches any single character.
> - `'*'` matches any sequence of characters, including the empty sequence.

## Examples

> [!example] Example 1
> **Input:** `s = "aa"`, `p = "a"`
> **Output:** `false`
> **Explanation:** The pattern covers only one character.

> [!example] Example 2
> **Input:** `s = "adceb"`, `p = "*a*b"`
> **Output:** `true`
> **Explanation:** The first `*` matches nothing, the second matches `"dce"`.

> [!example] Example 3
> **Input:** `s = "cb"`, `p = "?a"`
> **Output:** `false`
> **Explanation:** `?` matches `c`, but `a` doesn't match `b`.

## Constraints

- `0 <= s.length, p.length <= 2000`
- `s` has lowercase letters; `p` has lowercase letters, `?` and `*`.

## Hints

> [!tip]- Hint 1
> Compare from the ends. A letter or `?` consumes one character from each side. A `*` can either match nothing (skip it) or swallow one more character of `s` (keep it).

> [!tip]- Hint 2
> Those choices overlap heavily: define `dp[i][j]` = whether the first `i` characters of `s` match the first `j` of `p`, and fill it row by row.

## Brute Force

> [!note]- Pseudo Code
> ```
> match(i, j):                      // s[i..] vs p[j..]
>     if j == m: return i == n
>     if p[j] == '*':
>         return match(i, j + 1)                      // * matches nothing
>             or (i < n and match(i + 1, j))          // * eats s[i]
>     if i < n and (p[j] == '?' or p[j] == s[i]):
>         return match(i + 1, j + 1)
>     return false
> return match(0, 0)
> ```

> [!info] Complexity
> **Time:** `O(2^(n+m)) worst case` · **Space:** `O(n + m) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool match(const string& s, const string& p, int i, int j) {
>         if (j == (int)p.size()) return i == (int)s.size();
>         if (p[j] == '*')
>             return match(s, p, i, j + 1) || (i < (int)s.size() && match(s, p, i + 1, j));
>         if (i < (int)s.size() && (p[j] == '?' || p[j] == s[i]))
>             return match(s, p, i + 1, j + 1);
>         return false;
>     }
> public:
>     bool isMatch(string s, string p) { return match(s, p, 0, 0); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> prev = row for i = 0: prev[0] = true; prev[j] = prev[j-1] and p[j-1] == '*'
> for i in 1..n:
>     cur[0] = false
>     for j in 1..m:
>         if p[j-1] == '*':  cur[j] = cur[j-1] or prev[j]       // empty, or eat s[i-1]
>         else: cur[j] = prev[j-1] and (p[j-1] == '?' or p[j-1] == s[i-1])
>     prev = cur
> return prev[m]
> ```

> [!info] Complexity
> **Time:** `O(n·m)` · **Space:** `O(m)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isMatch(string s, string p) {
>         int n = s.size(), m = p.size();
>         vector<char> prev(m + 1, false), cur(m + 1, false);
>         prev[0] = true;
>         for (int j = 1; j <= m; j++) prev[j] = prev[j - 1] && p[j - 1] == '*';  // only *s match ""
>         for (int i = 1; i <= n; i++) {
>             cur[0] = false;
>             for (int j = 1; j <= m; j++) {
>                 if (p[j - 1] == '*') cur[j] = cur[j - 1] || prev[j];
>                 else cur[j] = prev[j - 1] && (p[j - 1] == '?' || p[j - 1] == s[i - 1]);
>             }
>             swap(prev, cur);
>         }
>         return prev[m];
>     }
> };
> ```

---
[[292-subarrays-with-k-different-integers|← Prev]] · [[00-index|All Problems]] · [[294-reverse-a-string-i|Next →]]
