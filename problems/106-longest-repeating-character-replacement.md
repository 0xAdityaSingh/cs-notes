---
number: 106
title: "Longest Repeating Character Replacement"
difficulty: Pro
topics: [Strings, Sliding Window]
tags: [dsa, strings, sliding-window]
status: todo
---
# Longest Repeating Character Replacement

<span class="badge pro">Pro</span> <span class="badge topic">Strings</span> <span class="badge topic">Sliding Window</span>

> [!abstract] Problem
> Given a string `s` of uppercase English letters and an integer `k`, you may change **at most `k`** characters to any other uppercase letter. Return the length of the **longest substring containing one repeated letter** you can get.

## Examples

> [!example] Example 1
> **Input:** `s = "ABAB"`, `k = 2`
> **Output:** `4`
> **Explanation:** Change both `A`s to `B` (or vice versa).

> [!example] Example 2
> **Input:** `s = "AABABBA"`, `k = 1`
> **Output:** `4`
> **Explanation:** Change the middle `A` to get `"BBBB"`.

> [!example] Example 3
> **Input:** `s = "A"`, `k = 0`
> **Output:** `1`
> **Explanation:** Single character.

## Constraints

- `1 <= s.length <= 10^5`
- `s` has only uppercase English letters
- `0 <= k <= s.length`

## Hints

> [!tip]- Hint 1
> A window is fixable if `window length - (count of its most frequent letter) <= k`: you change everything except the most common letter.

> [!tip]- Hint 2
> Slide a window, growing the right edge each step. When the window becomes unfixable, move the left edge by one. The running max frequency never needs to decrease, because only a larger max can produce a longer answer.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for i from 0 to n-1:
>     count = 26 zeros, maxf = 0
>     for j from i to n-1:
>         count[s[j]] += 1, maxf = max(maxf, count[s[j]])
>         if (j - i + 1) - maxf <= k: best = max(best, j - i + 1)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(26)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int characterReplacement(string s, int k) {
>         int n = s.size(), best = 0;
>         for (int i = 0; i < n; i++) {
>             int count[26] = {0}, maxf = 0;
>             for (int j = i; j < n; j++) {  // every substring starting at i
>                 maxf = max(maxf, ++count[s[j] - 'A']);
>                 if ((j - i + 1) - maxf <= k) best = max(best, j - i + 1);
>             }
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> count = 26 zeros, maxf = 0, left = 0, best = 0
> for right from 0 to n-1:
>     count[s[right]] += 1
>     maxf = max(maxf, count[s[right]])
>     if (right - left + 1) - maxf > k:
>         count[s[left]] -= 1, left += 1
>     best = max(best, right - left + 1)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(26)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int characterReplacement(string s, int k) {
>         int count[26] = {0}, maxf = 0, left = 0, best = 0;
>         for (int right = 0; right < (int)s.size(); right++) {
>             maxf = max(maxf, ++count[s[right] - 'A']);
>             if ((right - left + 1) - maxf > k) count[s[left++] - 'A']--;  // shift the window, don't shrink it
>             best = max(best, right - left + 1);
>         }
>         return best;
>     }
> };
> ```

---
[[105-check-for-symmetrical-bts|← Prev]] · [[00-index|All Problems]] · [[107-print-the-matrix-in-spiral-manner|Next →]]
