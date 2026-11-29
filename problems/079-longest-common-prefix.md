---
number: 79
title: "Longest Common Prefix"
difficulty: Core
topics: [Strings]
tags: [dsa, strings]
status: todo
---
# Longest Common Prefix

<span class="badge core">Core</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given an array of strings `strs`, return the **longest common prefix** shared by all of them. If there is none, return `""`.

## Examples

> [!example] Example 1
> **Input:** `strs = ["flower", "flow", "flight"]`
> **Output:** `"fl"`

> [!example] Example 2
> **Input:** `strs = ["dog", "racecar", "car"]`
> **Output:** `""`
> **Explanation:** The first letters already differ.

> [!example] Example 3
> **Input:** `strs = ["alone"]`
> **Output:** `"alone"`
> **Explanation:** A single string is its own prefix.

## Constraints

- `1 <= strs.length <= 200`
- `0 <= strs[i].length <= 200`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> The answer is a prefix of `strs[0]`. You could test each candidate prefix of `strs[0]` against every string.

> [!tip]- Hint 2
> Scan **column by column**: compare character `i` of every string with `strs[0][i]`, and stop at the first mismatch or the end of the shortest string.

## Brute Force

> [!note]- Pseudo Code
> ```
> for len from strs[0].length down to 0:
>     prefix = strs[0][0..len)
>     if every string starts with prefix: return prefix
> ```

> [!info] Complexity
> **Time:** `O(L² · n), L = length of strs[0]` · **Space:** `O(L)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     string longestCommonPrefix(vector<string>& strs) {
>         for (int len = strs[0].size(); len > 0; len--) {
>             string prefix = strs[0].substr(0, len);
>             bool all = true;
>             for (auto& s : strs)
>                 if (s.compare(0, len, prefix) != 0) { all = false; break; }  // try a shorter one
>             if (all) return prefix;
>         }
>         return "";
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> for i from 0 to strs[0].length - 1:
>     for each string s:
>         if i == s.length or s[i] != strs[0][i]:
>             return strs[0][0..i)
> return strs[0]
> ```

> [!info] Complexity
> **Time:** `O(S), S = total characters` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     string longestCommonPrefix(vector<string>& strs) {
>         for (int i = 0; i < (int)strs[0].size(); i++)
>             for (auto& s : strs)
>                 if (i == (int)s.size() || s[i] != strs[0][i])  // first mismatch ends the prefix
>                     return strs[0].substr(0, i);
>         return strs[0];
>     }
> };
> ```

---
[[078-merge-k-sorted-lists|← Prev]] · [[00-index|All Problems]] · [[080-check-if-two-trees-are-identical-or-not|Next →]]
