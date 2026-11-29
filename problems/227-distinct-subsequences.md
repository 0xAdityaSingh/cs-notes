---
number: 227
title: "Distinct Subsequences"
difficulty: Pro
topics: [Dynamic Programming, Strings]
tags: [dsa, dynamic-programming, strings]
status: todo
---
# Distinct Subsequences

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given strings `s` and `t`, return the number of **distinct subsequences of `s` that equal `t`**: the number of different sets of positions in `s` that spell out `t` in order.

## Examples

> [!example] Example 1
> **Input:** `s = "rabbbit"`, `t = "rabbit"`
> **Output:** `3`
> **Explanation:** Any two of the three b's can be used.

> [!example] Example 2
> **Input:** `s = "babgbag"`, `t = "bag"`
> **Output:** `5`

> [!example] Example 3
> **Input:** `s = "a"`, `t = "b"`
> **Output:** `0`
> **Explanation:** No match at all.

## Constraints

- `1 <= s.length, t.length <= 1000`
- English letters only.
- The answer fits in a 32-bit signed integer.

## Hints

> [!tip]- Hint 1
> At each position in `s`, either use `s[i]` to match `t[j]` (only if they're equal) or skip it. That recursion `f(i, j)` repeats subproblems.

> [!tip]- Hint 2
> Let `dp[j]` be the number of ways to form `t[0..j-1]` from the prefix of `s` seen so far. For each character of `s`, update `j` from **right to left**: `dp[j] += dp[j-1]` when `s[i] == t[j-1]`.

## Brute Force

> [!note]- Pseudo Code
> ```
> f(i, j):      // ways to form t[j..] from s[i..]
>     if j == len(t): return 1
>     if i == len(s): return 0
>     ways = f(i + 1, j)                       // skip s[i]
>     if s[i] == t[j]: ways += f(i + 1, j + 1) // use s[i]
>     return ways
> return f(0, 0)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     long long f(const string& s, const string& t, int i, int j) {
>         if (j == (int)t.size()) return 1;
>         if (i == (int)s.size()) return 0;
>         long long ways = f(s, t, i + 1, j);                  // skip s[i]
>         if (s[i] == t[j]) ways += f(s, t, i + 1, j + 1);     // match s[i] with t[j]
>         return ways;
>     }
> public:
>     int numDistinct(string s, string t) { return (int)f(s, t, 0, 0); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp = array of len(t) + 1 zeros, dp[0] = 1
> for c in s:
>     for j from len(t) down to 1:
>         if c == t[j-1]: dp[j] += dp[j-1]
> return dp[len(t)]
> ```

> [!info] Complexity
> **Time:** `O(|s| · |t|)` · **Space:** `O(|t|)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int numDistinct(string s, string t) {
>         int m = t.size();
>         // unsigned: intermediate counts for prefixes can exceed int even when the answer fits
>         vector<unsigned long long> dp(m + 1, 0);
>         dp[0] = 1;  // empty t is formed in exactly one way
>         for (char c : s)
>             for (int j = m; j >= 1; j--)  // right to left so each s[i] is used once per j
>                 if (c == t[j - 1]) dp[j] += dp[j - 1];
>         return (int)dp[m];
>     }
> };
> ```

---
[[226-distinct-numbers-in-each-subarray|← Prev]] · [[00-index|All Problems]] · [[228-hand-of-straights|Next →]]
