---
number: 252
title: "Isomorphic Strings"
difficulty: Basic
topics: [Strings, Hashing]
tags: [dsa, strings, hashing]
status: todo
---
# Isomorphic Strings

<span class="badge basic">Basic</span> <span class="badge topic">Strings</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Two strings `s` and `t` of equal length are **isomorphic** if the characters of `s` can be replaced to get `t`, where every occurrence of a character maps to the same character, and **no two different characters map to the same character** (a character may map to itself).
>
> Return `true` if `s` and `t` are isomorphic.

## Examples

> [!example] Example 1
> **Input:** `s = "egg"`, `t = "add"`
> **Output:** `true`
> **Explanation:** `e → a`, `g → d`.

> [!example] Example 2
> **Input:** `s = "foo"`, `t = "bar"`
> **Output:** `false`
> **Explanation:** `o` would need to map to both `a` and `r`.

> [!example] Example 3
> **Input:** `s = "badc"`, `t = "baba"`
> **Output:** `false`
> **Explanation:** `b` and `d` would both map to `b`.

## Constraints

- `1 <= s.length <= 5 * 10^4`
- `t.length == s.length`
- Any valid ASCII characters.

## Hints

> [!tip]- Hint 1
> Two positions `i`, `j` must satisfy: `s[i] == s[j]` exactly when `t[i] == t[j]`. Checking all pairs is O(n²).

> [!tip]- Hint 2
> Keep two maps, `s → t` and `t → s`. For each position, if either map already has a different partner, the strings aren't isomorphic.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n-1:
>     for j from i+1 to n-1:
>         if (s[i] == s[j]) != (t[i] == t[j]): return false
> return true
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isIsomorphic(string s, string t) {
>         int n = s.size();
>         for (int i = 0; i < n; i++)
>             for (int j = i + 1; j < n; j++)
>                 if ((s[i] == s[j]) != (t[i] == t[j])) return false;  // equality pattern differs
>         return true;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> mapST, mapTS = arrays of 256 entries, all unset
> for i from 0 to n-1:
>     a = s[i], b = t[i]
>     if mapST[a] set and mapST[a] != b: return false
>     if mapTS[b] set and mapTS[b] != a: return false
>     mapST[a] = b, mapTS[b] = a
> return true
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1) (256-entry tables)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isIsomorphic(string s, string t) {
>         vector<int> st(256, -1), ts(256, -1);
>         for (size_t i = 0; i < s.size(); i++) {
>             unsigned char a = s[i], b = t[i];
>             if ((st[a] != -1 && st[a] != b) || (ts[b] != -1 && ts[b] != a)) return false;
>             st[a] = b; ts[b] = a;  // mapping must be one-to-one both ways
>         }
>         return true;
>     }
> };
> ```

---
[[251-inorder-successor-in-bst|← Prev]] · [[00-index|All Problems]] · [[253-minimum-knight-moves|Next →]]
