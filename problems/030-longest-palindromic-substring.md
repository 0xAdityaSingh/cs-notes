---
number: 30
title: "Longest Palindromic Substring"
difficulty: Core
topics: [Strings]
tags: [dsa, strings]
status: todo
---
# Longest Palindromic Substring

<span class="badge core">Core</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s`, return the **longest substring** of `s` that reads the same forwards and backwards. If there are several, return any one.

## Examples

> [!example] Example 1
> **Input:** `s = "babad"`
> **Output:** `"bab"`
> **Explanation:** `"aba"` is also valid.

> [!example] Example 2
> **Input:** `s = "cbbd"`
> **Output:** `"bb"`

> [!example] Example 3
> **Input:** `s = "a"`
> **Output:** `"a"`

## Constraints

- `1 <= s.length <= 1000`
- `s` contains digits and English letters.

## Hints

> [!tip]- Hint 1
> Checking every substring for being a palindrome is O(n³).

> [!tip]- Hint 2
> Every palindrome has a **center**: one character (odd length) or a gap between two (even length). Expand outward from each of the `2n - 1` centers while the ends match.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = s[0]
> for i from 0 to n-1:
>     for j from i to n-1:
>         if s[i..j] is a palindrome and j - i + 1 > best.length:
>             best = s[i..j]
> return best
> ```

> [!info] Complexity
> **Time:** `O(n³)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool isPal(const string& s, int i, int j) {
>         while (i < j) if (s[i++] != s[j--]) return false;
>         return true;
>     }
> public:
>     string longestPalindrome(string s) {
>         int n = s.size(), start = 0, len = 1;
>         for (int i = 0; i < n; i++)
>             for (int j = i + len; j < n; j++)  // only check substrings longer than the best
>                 if (isPal(s, i, j)) { start = i; len = j - i + 1; }
>         return s.substr(start, len);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> start = 0, len = 1
> for center from 0 to n-1:
>     expand(center, center)       // odd length
>     expand(center, center + 1)   // even length
>
> expand(l, r):
>     while l >= 0 and r < n and s[l] == s[r]: l -= 1, r += 1
>     if r - l - 1 > len: start = l + 1, len = r - l - 1
> return s[start .. start + len - 1]
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     string longestPalindrome(string s) {
>         int n = s.size(), start = 0, len = 1;
>         auto expand = [&](int l, int r) {
>             while (l >= 0 && r < n && s[l] == s[r]) { l--; r++; }
>             if (r - l - 1 > len) { start = l + 1; len = r - l - 1; }
>         };
>         for (int c = 0; c < n; c++) {
>             expand(c, c);      // odd-length palindromes
>             expand(c, c + 1);  // even-length palindromes
>         }
>         return s.substr(start, len);
>     }
> };
> ```

---
[[029-diameter-of-binary-tree|← Prev]] · [[00-index|All Problems]] · [[031-find-median-from-data-stream|Next →]]
