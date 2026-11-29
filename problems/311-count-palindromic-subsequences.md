---
number: 311
title: "Count Palindromic Subsequences"
difficulty: Pro
topics: [Dynamic Programming, Strings]
tags: [dsa, dynamic-programming, strings]
status: todo
---
# Count Palindromic Subsequences

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s`, return the number of **non-empty palindromic subsequences** of `s`, modulo `10^9 + 7`.
>
> Subsequences are counted by **position**: picking the same letters from different indices counts as a different subsequence.

## Examples

> [!example] Example 1
> **Input:** `s = "abcd"`
> **Output:** `4`
> **Explanation:** Only the single letters.

> [!example] Example 2
> **Input:** `s = "aab"`
> **Output:** `4`
> **Explanation:** `a` (index 0), `a` (index 1), `b`, `aa`.

> [!example] Example 3
> **Input:** `s = "aaaa"`
> **Output:** `15`
> **Explanation:** Every non-empty subsequence of `aaaa` is a palindrome: 2⁴ − 1 = 15.

## Constraints

- `1 <= s.length <= 1000`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> Let `dp[i][j]` count palindromic subsequences inside `s[i..j]`. Combine the counts of `s[i+1..j]` and `s[i..j-1]`, and remove what both counted twice.

> [!tip]- Hint 2
> `dp[i][j] = dp[i+1][j] + dp[i][j-1] - dp[i+1][j-1]`. If `s[i] == s[j]`, every palindrome inside `s[i+1..j-1]` (plus the empty one) can be wrapped by the pair: add `dp[i+1][j-1] + 1`. Keep values non-negative under the modulus.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = 0
> for mask from 1 to 2^n - 1:
>     t = letters of s at the set bits of mask
>     if t is a palindrome: count += 1
> return count mod (10^9 + 7)
> ```

> [!info] Complexity
> **Time:** `O(2^n · n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int countPS(string s) {
>         int n = s.size();
>         long long count = 0;
>         for (long long mask = 1; mask < (1LL << n); mask++) {  // every subsequence
>             string t;
>             for (int i = 0; i < n; i++) if (mask >> i & 1) t += s[i];
>             string r(t.rbegin(), t.rend());
>             if (t == r) count++;
>         }
>         return (int)(count % 1000000007);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp[i][i] = 1 for every i
> for len from 2 to n, for each i (j = i + len - 1):
>     dp[i][j] = dp[i+1][j] + dp[i][j-1] - dp[i+1][j-1]
>     if s[i] == s[j]: dp[i][j] += dp[i+1][j-1] + 1
>     (dp of an empty range = 0; reduce mod M, keeping it non-negative)
> return dp[0][n-1]
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n²)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int countPS(string s) {
>         const long long M = 1000000007;
>         int n = s.size();
>         vector<vector<long long>> dp(n, vector<long long>(n, 0));
>         for (int i = 0; i < n; i++) dp[i][i] = 1;
>         for (int len = 2; len <= n; len++)
>             for (int i = 0; i + len - 1 < n; i++) {
>                 int j = i + len - 1;
>                 long long inner = len > 2 ? dp[i + 1][j - 1] : 0;
>                 long long v = dp[i + 1][j] + dp[i][j - 1] - inner;  // inclusion-exclusion
>                 if (s[i] == s[j]) v += inner + 1;                     // wrap inner palindromes (and the empty one)
>                 dp[i][j] = ((v % M) + M) % M;
>             }
>         return (int)dp[0][n - 1];
>     }
> };
> ```

---
[[310-candy-crush|← Prev]] · [[00-index|All Problems]] · [[312-maximum-rectangles|Next →]]
