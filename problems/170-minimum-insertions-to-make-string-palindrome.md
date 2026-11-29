---
number: 170
title: "Minimum Insertions to Make String Palindrome"
difficulty: Pro
topics: [Dynamic Programming, Strings]
tags: [dsa, dynamic-programming, strings]
status: todo
---
# Minimum Insertions to Make String Palindrome

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s`, return the **minimum number of characters** you must insert (anywhere) to make it a palindrome.

## Examples

> [!example] Example 1
> **Input:** `s = "zzazz"`
> **Output:** `0`
> **Explanation:** Already a palindrome.

> [!example] Example 2
> **Input:** `s = "mbadm"`
> **Output:** `2`
> **Explanation:** For example `"mbdadbm"`.

> [!example] Example 3
> **Input:** `s = "leetcode"`
> **Output:** `5`
> **Explanation:** For example `"leetcodocteel"`.

## Constraints

- `1 <= s.length <= 500`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> Compare the two ends: if they match, solve the inside; otherwise insert a copy of one end and solve the rest, taking the cheaper option. Plain recursion repeats work.

> [!tip]- Hint 2
> Characters already in the **longest palindromic subsequence** need no partner. So the answer is `n - LPS(s)`, and `LPS(s) = LCS(s, reverse(s))`, computed with a 1-D DP.

## Brute Force

> [!note]- Pseudo Code
> ```
> f(i, j):                     // insertions for s[i..j]
>     if i >= j: return 0
>     if s[i] == s[j]: return f(i + 1, j - 1)
>     return 1 + min(f(i + 1, j), f(i, j - 1))
> return f(0, n - 1)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int f(const string& s, int i, int j) {
>         if (i >= j) return 0;
>         if (s[i] == s[j]) return f(s, i + 1, j - 1);
>         return 1 + min(f(s, i + 1, j), f(s, i, j - 1));  // mirror one end
>     }
> public:
>     int minInsertions(string s) { return f(s, 0, (int)s.size() - 1); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> t = reverse(s)
> prev = [0] * (n + 1)
> for i from 1 to n:
>     cur = [0] * (n + 1)
>     for j from 1 to n:
>         cur[j] = s[i-1] == t[j-1] ? prev[j-1] + 1 : max(prev[j], cur[j-1])
>     prev = cur
> return n - prev[n]           // n - longest palindromic subsequence
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minInsertions(string s) {
>         int n = s.size();
>         string t(s.rbegin(), s.rend());
>         vector<int> prev(n + 1, 0), cur(n + 1, 0);
>         for (int i = 1; i <= n; i++) {
>             for (int j = 1; j <= n; j++)
>                 cur[j] = s[i - 1] == t[j - 1] ? prev[j - 1] + 1 : max(prev[j], cur[j - 1]);
>             swap(prev, cur);
>         }
>         return n - prev[n];  // characters outside the LPS each need a partner
>     }
> };
> ```

---
[[169-4-sum|← Prev]] · [[00-index|All Problems]] · [[171-morris-inorder-traversal|Next →]]
