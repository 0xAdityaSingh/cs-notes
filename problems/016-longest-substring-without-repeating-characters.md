---
number: 16
title: "Longest Substring Without Repeating Characters"
difficulty: Core
topics: [Strings, Sliding Window]
tags: [dsa, strings, sliding-window]
status: todo
---
# Longest Substring Without Repeating Characters

<span class="badge core">Core</span> <span class="badge topic">Strings</span> <span class="badge topic">Sliding Window</span>

> [!abstract] Problem
> Given a string `s`, return the length of the **longest substring** with no repeated characters.

## Examples

> [!example] Example 1
> **Input:** `s = "abcabcbb"`
> **Output:** `3`
> **Explanation:** `"abc"`.

> [!example] Example 2
> **Input:** `s = "bbbbb"`
> **Output:** `1`
> **Explanation:** `"b"`.

> [!example] Example 3
> **Input:** `s = "pwwkew"`
> **Output:** `3`
> **Explanation:** `"wke"`. `"pwke"` is a subsequence, not a substring.

## Constraints

- `0 <= s.length <= 5 * 10^4`
- `s` contains English letters, digits, symbols and spaces.

## Hints

> [!tip]- Hint 1
> Checking every substring is slow. If `s[l..r]` has no repeats and `s[r+1]` is already inside it, what's the smallest jump `l` needs to make?

> [!tip]- Hint 2
> Use a **sliding window** and remember each character's last index. When `s[r]` was seen inside the window, move `l` to just past that index.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for i from 0 to n-1:
>     seen = empty set
>     for j from i to n-1:
>         if s[j] in seen: break
>         seen.add(s[j])
>         best = max(best, j - i + 1)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(256)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int lengthOfLongestSubstring(string s) {
>         int n = s.size(), best = 0;
>         for (int i = 0; i < n; i++) {
>             vector<bool> seen(256, false);
>             for (int j = i; j < n; j++) {
>                 if (seen[(unsigned char)s[j]]) break;  // repeat found
>                 seen[(unsigned char)s[j]] = true;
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
> lastSeen = array of -1 for every character
> left = 0, best = 0
> for right from 0 to n-1:
>     if lastSeen[s[right]] >= left:
>         left = lastSeen[s[right]] + 1
>     lastSeen[s[right]] = right
>     best = max(best, right - left + 1)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(256)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int lengthOfLongestSubstring(string s) {
>         vector<int> lastSeen(256, -1);
>         int left = 0, best = 0;
>         for (int right = 0; right < (int)s.size(); right++) {
>             unsigned char c = s[right];
>             if (lastSeen[c] >= left) left = lastSeen[c] + 1;  // jump past the repeat
>             lastSeen[c] = right;
>             best = max(best, right - left + 1);
>         }
>         return best;
>     }
> };
> ```

---
[[015-pow-x-n|← Prev]] · [[00-index|All Problems]] · [[017-grid-unique-paths|Next →]]
