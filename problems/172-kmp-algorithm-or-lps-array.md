---
number: 172
title: "KMP Algorithm or LPS Array"
difficulty: Pro
topics: [Strings, Pattern Matching]
tags: [dsa, strings, pattern-matching]
status: todo
---
# KMP Algorithm or LPS Array

<span class="badge pro">Pro</span> <span class="badge topic">Strings</span> <span class="badge topic">Pattern Matching</span>

> [!abstract] Problem
> Given a text `txt` and a pattern `pat`, return the **0-based starting indices** of every occurrence of `pat` in `txt`, in increasing order. Occurrences may overlap.

## Examples

> [!example] Example 1
> **Input:** `txt = "abababcab"`, `pat = "abab"`
> **Output:** `[0, 2]`
> **Explanation:** Matches start at 0 and 2 (they overlap).

> [!example] Example 2
> **Input:** `txt = "aaaaa"`, `pat = "aa"`
> **Output:** `[0, 1, 2, 3]`

> [!example] Example 3
> **Input:** `txt = "abc"`, `pat = "d"`
> **Output:** `[]`
> **Explanation:** No occurrence.

## Constraints

- `1 <= pat.length <= txt.length <= 10^5`
- Lowercase English letters.

## Hints

> [!tip]- Hint 1
> Comparing the pattern at every start position is O(n·m). After a mismatch, part of the pattern you already matched may still be useful.

> [!tip]- Hint 2
> Precompute **LPS**: `lps[i]` = length of the longest proper prefix of `pat[0..i]` that is also a suffix. On a mismatch after matching `j` characters, continue from `j = lps[j - 1]` instead of restarting.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n - m:
>     j = 0
>     while j < m and txt[i + j] == pat[j]: j += 1
>     if j == m: result.append(i)
> ```

> [!info] Complexity
> **Time:** `O(n·m)` · **Space:** `O(1) extra`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> search(string pat, string txt) {
>         vector<int> res;
>         int n = txt.size(), m = pat.size();
>         for (int i = 0; i + m <= n; i++) {
>             int j = 0;
>             while (j < m && txt[i + j] == pat[j]) j++;  // compare from scratch at every start
>             if (j == m) res.push_back(i);
>         }
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lps[0] = 0, len = 0
> for i from 1 to m-1:
>     while len > 0 and pat[i] != pat[len]: len = lps[len - 1]
>     if pat[i] == pat[len]: len += 1
>     lps[i] = len
> j = 0
> for i from 0 to n-1:
>     while j > 0 and txt[i] != pat[j]: j = lps[j - 1]
>     if txt[i] == pat[j]: j += 1
>     if j == m: result.append(i - m + 1); j = lps[j - 1]
> ```

> [!info] Complexity
> **Time:** `O(n + m)` · **Space:** `O(m)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> search(string pat, string txt) {
>         int n = txt.size(), m = pat.size();
>         vector<int> lps(m, 0), res;
>         for (int i = 1, len = 0; i < m; i++) {
>             while (len > 0 && pat[i] != pat[len]) len = lps[len - 1];
>             if (pat[i] == pat[len]) len++;
>             lps[i] = len;
>         }
>         for (int i = 0, j = 0; i < n; i++) {
>             while (j > 0 && txt[i] != pat[j]) j = lps[j - 1];  // fall back, never move i backwards
>             if (txt[i] == pat[j]) j++;
>             if (j == m) { res.push_back(i - m + 1); j = lps[j - 1]; }
>         }
>         return res;
>     }
> };
> ```

---
[[171-morris-inorder-traversal|← Prev]] · [[00-index|All Problems]] · [[173-construct-a-bst-from-a-preorder-traversal|Next →]]
