---
number: 313
title: "Longest Substring With At Most K Distinct Characters"
difficulty: Pro
topics: [Strings, Sliding Window, Hashing]
tags: [dsa, strings, sliding-window, hashing]
status: todo
---
# Longest Substring With At Most K Distinct Characters

<span class="badge pro">Pro</span> <span class="badge topic">Strings</span> <span class="badge topic">Sliding Window</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Given a string `s` and an integer `k`, return the length of the **longest substring** that contains **at most `k` distinct** characters.

## Examples

> [!example] Example 1
> **Input:** `s = "eceba"`, `k = 2`
> **Output:** `3`
> **Explanation:** `"ece"`.

> [!example] Example 2
> **Input:** `s = "aa"`, `k = 1`
> **Output:** `2`

> [!example] Example 3
> **Input:** `s = "abc"`, `k = 0`
> **Output:** `0`
> **Explanation:** No character is allowed, so only the empty substring qualifies.

## Constraints

- `1 <= s.length <= 5 * 10^4`
- `0 <= k <= 50`

## Hints

> [!tip]- Hint 1
> Checking every substring is O(n²). If a window has too many distinct characters, extending it to the right never fixes that.

> [!tip]- Hint 2
> Use a **sliding window** with a count per character. Grow `right`; while the number of distinct characters exceeds `k`, shrink from `left`. Track the best window length.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for i from 0 to n-1:
>     seen = empty set
>     for j from i to n-1:
>         seen.add(s[j])
>         if seen.size > k: break
>         best = max(best, j - i + 1)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(alphabet)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int lengthOfLongestSubstringKDistinct(string s, int k) {
>         int n = s.size(), best = 0;
>         for (int i = 0; i < n; i++) {
>             set<char> seen;
>             for (int j = i; j < n; j++) {
>                 seen.insert(s[j]);
>                 if ((int)seen.size() > k) break;  // longer substrings from i only get worse
>                 best = max(best, j - i + 1);
>             }
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> count = map char -> occurrences in window, left = 0, best = 0
> for right from 0 to n-1:
>     count[s[right]] += 1
>     while count.size > k:
>         count[s[left]] -= 1; remove it if 0
>         left += 1
>     best = max(best, right - left + 1)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(k)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int lengthOfLongestSubstringKDistinct(string s, int k) {
>         unordered_map<char, int> count;
>         int left = 0, best = 0;
>         for (int right = 0; right < (int)s.size(); right++) {
>             count[s[right]]++;
>             while ((int)count.size() > k) {  // too many distinct: shrink from the left
>                 if (--count[s[left]] == 0) count.erase(s[left]);
>                 left++;
>             }
>             best = max(best, right - left + 1);
>         }
>         return best;
>     }
> };
> ```

---
[[312-maximum-rectangles|← Prev]] · [[00-index|All Problems]] · [[314-divide-two-numbers-without-multiplication-and-division|Next →]]
