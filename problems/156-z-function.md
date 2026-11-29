---
number: 156
title: "Z Function"
difficulty: Pro
topics: [Strings]
tags: [dsa, strings]
status: todo
---
# Z Function

<span class="badge pro">Pro</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `text` and a string `pattern`, return the **starting indices** of every occurrence of `pattern` in `text`, in increasing order. Occurrences may overlap.
> - Solve it with the **Z-function**: `Z[i]` is the length of the longest substring starting at `i` that is also a prefix of the string.

## Examples

> [!example] Example 1
> **Input:** `text = "xyzabxyzabxyz"`, `pattern = "xyz"`
> **Output:** `[0, 5, 10]`

> [!example] Example 2
> **Input:** `text = "aaaa"`, `pattern = "aa"`
> **Output:** `[0, 1, 2]`
> **Explanation:** Overlapping matches all count.

> [!example] Example 3
> **Input:** `text = "abc"`, `pattern = "d"`
> **Output:** `[]`
> **Explanation:** No occurrence.

## Constraints

- `1 <= pattern.length <= text.length <= 10^5`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> Comparing the pattern at every position of the text is O(n·m). Can one pass over a combined string find every match?

> [!tip]- Hint 2
> Build `s = pattern + '$' + text` and its Z-array. Wherever `Z[i] == pattern.length`, a match starts at `i - pattern.length - 1` in `text`. Compute Z in O(n) by reusing the rightmost matched window `[l, r)`.

## Brute Force

> [!note]- Pseudo Code
> ```
> result = []
> for i from 0 to n - m:
>     if text[i .. i+m-1] == pattern: result.append(i)
> return result
> ```

> [!info] Complexity
> **Time:** `O(n·m)` · **Space:** `O(1) extra`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> search(string text, string pattern) {
>         vector<int> result;
>         int n = text.size(), m = pattern.size();
>         for (int i = 0; i + m <= n; i++) {
>             int j = 0;
>             while (j < m && text[i + j] == pattern[j]) j++;  // compare character by character
>             if (j == m) result.push_back(i);
>         }
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> s = pattern + '$' + text
> Z = array of 0s, l = 0, r = 0          // [l, r) = rightmost window matching a prefix
> for i from 1 to |s|-1:
>     if i < r: Z[i] = min(r - i, Z[i - l])
>     while i + Z[i] < |s| and s[Z[i]] == s[i + Z[i]]: Z[i] += 1
>     if i + Z[i] > r: l = i, r = i + Z[i]
>     if Z[i] == m: result.append(i - m - 1)
> ```

> [!info] Complexity
> **Time:** `O(n + m)` · **Space:** `O(n + m)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> search(string text, string pattern) {
>         string s = pattern + '$' + text;  // '$' never appears in either string
>         int len = s.size(), m = pattern.size();
>         vector<int> z(len, 0), result;
>         for (int i = 1, l = 0, r = 0; i < len; i++) {
>             if (i < r) z[i] = min(r - i, z[i - l]);  // reuse the known window
>             while (i + z[i] < len && s[z[i]] == s[i + z[i]]) z[i]++;
>             if (i + z[i] > r) { l = i; r = i + z[i]; }
>             if (z[i] == m) result.push_back(i - m - 1);
>         }
>         return result;
>     }
> };
> ```

---
[[155-implement-stack-using-queue|← Prev]] · [[00-index|All Problems]] · [[157-find-middle-of-linked-list|Next →]]
