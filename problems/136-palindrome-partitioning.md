---
number: 136
title: "Palindrome Partitioning"
difficulty: Pro
topics: [Recursion & Backtracking, Strings]
tags: [dsa, recursion-backtracking, strings]
status: todo
---
# Palindrome Partitioning

<span class="badge pro">Pro</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s`, partition it so that **every substring in the partition is a palindrome**. Return **all** such partitions, in any order.

## Examples

> [!example] Example 1
> **Input:** `s = "aab"`
> **Output:** `[["a","a","b"], ["aa","b"]]`

> [!example] Example 2
> **Input:** `s = "a"`
> **Output:** `[["a"]]`

> [!example] Example 3
> **Input:** `s = "aba"`
> **Output:** `[["a","b","a"], ["aba"]]`
> **Explanation:** The whole string is itself a palindrome.

## Constraints

- `1 <= s.length <= 16`
- `s` contains only lowercase English letters.

## Hints

> [!tip]- Hint 1
> A partition is a choice of where to cut. With `n - 1` gaps there are `2^(n-1)` ways to cut; you could test each one.

> [!tip]- Hint 2
> **Backtrack**: from index `start`, try every end `i` where `s[start..i]` is a palindrome, recurse from `i + 1`. Precompute `isPal[i][j]` with DP so each check is O(1).

## Brute Force

> [!note]- Pseudo Code
> ```
> for mask in 0 .. 2^(n-1) - 1:        // bit i set = cut after position i
>     split s at the cut positions into pieces
>     if every piece is a palindrome: add the pieces
> ```

> [!info] Complexity
> **Time:** `O(2^n · n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool pal(const string& t) { return equal(t.begin(), t.begin() + t.size() / 2, t.rbegin()); }
> public:
>     vector<vector<string>> partition(string s) {
>         int n = s.size();
>         vector<vector<string>> res;
>         for (int mask = 0; mask < (1 << (n - 1)); mask++) {  // every way to cut
>             vector<string> parts;
>             string cur;
>             bool ok = true;
>             for (int i = 0; i < n && ok; i++) {
>                 cur += s[i];
>                 if (i == n - 1 || (mask & (1 << i))) {
>                     if (!pal(cur)) ok = false;
>                     parts.push_back(cur);
>                     cur.clear();
>                 }
>             }
>             if (ok) res.push_back(parts);
>         }
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> isPal[i][j] = s[i] == s[j] and (j - i < 2 or isPal[i+1][j-1])
> build(start, path):
>     if start == n: save path; return
>     for i from start to n-1:
>         if isPal[start][i]:
>             path.push(s[start..i]); build(i + 1, path); path.pop()
> ```

> [!info] Complexity
> **Time:** `O(2^n · n)` · **Space:** `O(n²) table`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     vector<vector<bool>> isPal;
>     void build(const string& s, int start, vector<string>& path, vector<vector<string>>& res) {
>         if (start == (int)s.size()) { res.push_back(path); return; }
>         for (int i = start; i < (int)s.size(); i++) {
>             if (!isPal[start][i]) continue;  // only cut off palindromes
>             path.push_back(s.substr(start, i - start + 1));
>             build(s, i + 1, path, res);
>             path.pop_back();
>         }
>     }
> public:
>     vector<vector<string>> partition(string s) {
>         int n = s.size();
>         isPal.assign(n, vector<bool>(n, false));
>         for (int i = n - 1; i >= 0; i--)
>             for (int j = i; j < n; j++)
>                 isPal[i][j] = s[i] == s[j] && (j - i < 2 || isPal[i + 1][j - 1]);
>         vector<vector<string>> res;
>         vector<string> path;
>         build(s, 0, path, res);
>         return res;
>     }
> };
> ```

---
[[135-rod-cutting-problem|← Prev]] · [[00-index|All Problems]] · [[137-group-words-by-anagrams|Next →]]
