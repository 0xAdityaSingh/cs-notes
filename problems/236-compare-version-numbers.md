---
number: 236
title: "Compare Version Numbers"
difficulty: Core
topics: [Strings]
tags: [dsa, strings]
status: todo
---
# Compare Version Numbers

<span class="badge core">Core</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given two version strings `version1` and `version2` made of revisions separated by dots (e.g. `"1.0.33"`), compare them:
> - Compare revisions left to right as **integers**, ignoring leading zeros (`"01"` equals `"1"`).
> - A missing revision counts as `0` (`"1.0"` equals `"1"`).
> - Return `-1` if `version1 < version2`, `1` if `version1 > version2`, otherwise `0`.

## Examples

> [!example] Example 1
> **Input:** `version1 = "1.01"`, `version2 = "1.001"`
> **Output:** `0`
> **Explanation:** Both second revisions are the integer 1.

> [!example] Example 2
> **Input:** `version1 = "1.0"`, `version2 = "1.0.0"`
> **Output:** `0`
> **Explanation:** The missing third revision counts as 0.

> [!example] Example 3
> **Input:** `version1 = "0.1"`, `version2 = "1.1"`
> **Output:** `-1`
> **Explanation:** The first revisions differ: 0 < 1.

## Constraints

- `1 <= version1.length, version2.length <= 500`
- Versions contain only digits and `.`, and are valid.
- Every revision fits in a 32-bit integer.

## Hints

> [!tip]- Hint 1
> Split both versions on `.`, convert each piece to an integer, and compare piece by piece, padding the shorter one with zeros.

> [!tip]- Hint 2
> You don't need the split arrays: walk both strings with two pointers, parse one revision from each at a time, compare, and skip the dot.

## Brute Force

> [!note]- Pseudo Code
> ```
> p1 = version1 split on '.', each piece as an integer
> p2 = version2 split on '.', each piece as an integer
> for i from 0 to max(len(p1), len(p2)) - 1:
>     x = p1[i] if it exists else 0
>     y = p2[i] if it exists else 0
>     if x < y: return -1
>     if x > y: return 1
> return 0
> ```

> [!info] Complexity
> **Time:** `O(n + m)` · **Space:** `O(n + m) for the split pieces`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     vector<int> parts(const string& v) {
>         vector<int> out;
>         stringstream ss(v);
>         string piece;
>         while (getline(ss, piece, '.')) out.push_back(stoi(piece));  // stoi drops leading zeros
>         return out;
>     }
> public:
>     int compareVersion(string version1, string version2) {
>         vector<int> a = parts(version1), b = parts(version2);
>         for (size_t i = 0; i < max(a.size(), b.size()); i++) {
>             int x = i < a.size() ? a[i] : 0, y = i < b.size() ? b[i] : 0;
>             if (x != y) return x < y ? -1 : 1;
>         }
>         return 0;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> i = 0, j = 0
> while i < len(v1) or j < len(v2):
>     x = 0; while i < len(v1) and v1[i] != '.': x = x*10 + digit; i += 1
>     y = 0; while j < len(v2) and v2[j] != '.': y = y*10 + digit; j += 1
>     if x != y: return x < y ? -1 : 1
>     i += 1, j += 1               // skip the dots
> return 0
> ```

> [!info] Complexity
> **Time:** `O(n + m)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int compareVersion(string version1, string version2) {
>         size_t i = 0, j = 0, n = version1.size(), m = version2.size();
>         while (i < n || j < m) {
>             long long x = 0, y = 0;  // a missing revision stays 0
>             while (i < n && version1[i] != '.') x = x * 10 + (version1[i++] - '0');
>             while (j < m && version2[j] != '.') y = y * 10 + (version2[j++] - '0');
>             if (x != y) return x < y ? -1 : 1;
>             i++; j++;
>         }
>         return 0;
>     }
> };
> ```

---
[[235-flattening-of-ll|← Prev]] · [[00-index|All Problems]] · [[237-left-rotate-array-by-k-places|Next →]]
