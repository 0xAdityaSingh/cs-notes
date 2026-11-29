---
number: 287
title: "Find the Position of a Substring within a String"
difficulty: Core
topics: [Strings, String Matching]
tags: [dsa, strings, string-matching]
status: todo
---
# Find the Position of a Substring within a String

<span class="badge core">Core</span> <span class="badge topic">Strings</span> <span class="badge topic">String Matching</span>

> [!abstract] Problem
> Given two strings `haystack` and `needle`, return the index of the **first occurrence** of `needle` in `haystack`, or `-1` if it doesn't occur. If `needle` is empty, return `0`.

## Examples

> [!example] Example 1
> **Input:** `haystack = "sadbutsad"`, `needle = "sad"`
> **Output:** `0`
> **Explanation:** `sad` occurs at 0 and 6; the first is 0.

> [!example] Example 2
> **Input:** `haystack = "leetcode"`, `needle = "leeto"`
> **Output:** `-1`

> [!example] Example 3
> **Input:** `haystack = "aaaaab"`, `needle = "aab"`
> **Output:** `3`
> **Explanation:** Partial matches at 0, 1 and 2 fail on the last character.

## Constraints

- `0 <= haystack.length, needle.length <= 10^4`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> Try every starting position and compare character by character. In the worst case (`aaaa…ab`) that's O(n · m).

> [!tip]- Hint 2
> **KMP** avoids re-comparing: precompute for the needle the length of the longest proper prefix that is also a suffix (`lps`). On a mismatch, jump to `lps[j - 1]` instead of restarting.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n - m:
>     j = 0
>     while j < m and haystack[i + j] == needle[j]: j += 1
>     if j == m: return i
> return -1
> ```

> [!info] Complexity
> **Time:** `O(n · m)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int strStr(string haystack, string needle) {
>         int n = haystack.size(), m = needle.size();
>         for (int i = 0; i + m <= n; i++) {
>             int j = 0;
>             while (j < m && haystack[i + j] == needle[j]) j++;  // restart from scratch at each i
>             if (j == m) return i;
>         }
>         return -1;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if m == 0: return 0
> lps[0] = 0; len = 0
> for i from 1 to m-1:                       // build failure table
>     while len > 0 and needle[i] != needle[len]: len = lps[len - 1]
>     if needle[i] == needle[len]: len += 1
>     lps[i] = len
> j = 0
> for i from 0 to n-1:                       // scan
>     while j > 0 and haystack[i] != needle[j]: j = lps[j - 1]
>     if haystack[i] == needle[j]: j += 1
>     if j == m: return i - m + 1
> return -1
> ```

> [!info] Complexity
> **Time:** `O(n + m)` · **Space:** `O(m)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int strStr(string haystack, string needle) {
>         int n = haystack.size(), m = needle.size();
>         if (m == 0) return 0;
>         vector<int> lps(m, 0);
>         for (int i = 1, len = 0; i < m; i++) {
>             while (len > 0 && needle[i] != needle[len]) len = lps[len - 1];
>             if (needle[i] == needle[len]) len++;
>             lps[i] = len;
>         }
>         for (int i = 0, j = 0; i < n; i++) {
>             while (j > 0 && haystack[i] != needle[j]) j = lps[j - 1];  // reuse the matched prefix
>             if (haystack[i] == needle[j]) j++;
>             if (j == m) return i - m + 1;
>         }
>         return -1;
>     }
> };
> ```

---
[[286-minimum-falling-path-sum|← Prev]] · [[00-index|All Problems]] · [[288-print-all-nodes-at-a-distance-of-k-in-bt|Next →]]
