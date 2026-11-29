---
number: 67
title: "Minimum Window Substring"
difficulty: Pro
topics: [Strings, Sliding Window, Hashing]
tags: [dsa, strings, sliding-window, hashing]
status: todo
---
# Minimum Window Substring

<span class="badge pro">Pro</span> <span class="badge topic">Strings</span> <span class="badge topic">Sliding Window</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Given strings `s` and `t`, return the **shortest substring of `s`** that contains every character of `t` (including duplicates). If there is no such substring, return `""`. The answer is unique for the given inputs.

## Examples

> [!example] Example 1
> **Input:** `s = "ADOBECODEBANC"`, `t = "ABC"`
> **Output:** `"BANC"`
> **Explanation:** The smallest window holding A, B and C.

> [!example] Example 2
> **Input:** `s = "a"`, `t = "a"`
> **Output:** `"a"`

> [!example] Example 3
> **Input:** `s = "a"`, `t = "aa"`
> **Output:** `""`
> **Explanation:** `t` needs two a's but `s` has only one.

## Constraints

- `1 <= s.length, t.length <= 10^5`
- `s` and `t` contain uppercase and lowercase English letters.

## Hints

> [!tip]- Hint 1
> Checking every substring is O(n²) windows. Once a window `[l, r]` is valid, every longer window starting at `l` is valid too, so there's no point growing it.

> [!tip]- Hint 2
> Use a **sliding window**: grow `r` until all of `t` is covered, then shrink `l` as far as possible while it stays valid, recording the best window. Track how many required characters are still missing.

## Brute Force

> [!note]- Pseudo Code
> ```
> need = counts of t
> best = ""
> for l from 0 to n-1:
>     have = empty counts
>     for r from l to n-1:
>         have[s[r]] += 1
>         if have covers need:
>             if r - l + 1 < best.length or best empty: best = s[l..r]
>             break                     // longer windows from l can't be smaller
> return best
> ```

> [!info] Complexity
> **Time:** `O(n² · 52)` · **Space:** `O(52)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool covers(const array<int, 128>& have, const array<int, 128>& need) {
>         for (int c = 0; c < 128; c++) if (have[c] < need[c]) return false;
>         return true;
>     }
> public:
>     string minWindow(string s, string t) {
>         array<int, 128> need{};
>         for (char c : t) need[c]++;
>         int bestL = 0, bestLen = INT_MAX, n = s.size();
>         for (int l = 0; l < n; l++) {
>             array<int, 128> have{};
>             for (int r = l; r < n; r++) {
>                 have[s[r]]++;
>                 if (covers(have, need)) {
>                     if (r - l + 1 < bestLen) { bestLen = r - l + 1; bestL = l; }
>                     break;  // a longer window from l can't be better
>                 }
>             }
>         }
>         return bestLen == INT_MAX ? "" : s.substr(bestL, bestLen);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> need = counts of t, missing = t.length
> l = 0, best = (0, infinity)
> for r from 0 to n-1:
>     if need[s[r]] > 0: missing -= 1
>     need[s[r]] -= 1
>     while missing == 0:                  // window is valid: shrink from the left
>         if r - l + 1 < best.len: best = (l, r - l + 1)
>         need[s[l]] += 1
>         if need[s[l]] > 0: missing += 1
>         l += 1
> return best.len == infinity ? "" : s[best]
> ```

> [!info] Complexity
> **Time:** `O(n + m)` · **Space:** `O(128)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     string minWindow(string s, string t) {
>         array<int, 128> need{};
>         for (char c : t) need[c]++;
>         int missing = t.size(), l = 0, bestL = 0, bestLen = INT_MAX;
>         for (int r = 0; r < (int)s.size(); r++) {
>             if (need[s[r]]-- > 0) missing--;          // s[r] was still required
>             while (missing == 0) {
>                 if (r - l + 1 < bestLen) { bestLen = r - l + 1; bestL = l; }
>                 if (++need[s[l]] > 0) missing++;      // dropping s[l] breaks the window
>                 l++;
>             }
>         }
>         return bestLen == INT_MAX ? "" : s.substr(bestL, bestLen);
>     }
> };
> ```

---
[[066-edit-distance|← Prev]] · [[00-index|All Problems]] · [[068-implement-queue-using-stack|Next →]]
