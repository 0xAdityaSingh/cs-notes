---
number: 52
title: "Valid Anagram"
difficulty: Basic
topics: [Hashing, Strings]
tags: [dsa, hashing, strings]
status: todo
---
# Valid Anagram

<span class="badge basic">Basic</span> <span class="badge topic">Hashing</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given two strings `s` and `t`, return `true` if `t` is an **anagram** of `s`: it uses exactly the same letters the same number of times, possibly in a different order.

## Examples

> [!example] Example 1
> **Input:** `s = "anagram"`, `t = "nagaram"`
> **Output:** `true`

> [!example] Example 2
> **Input:** `s = "rat"`, `t = "car"`
> **Output:** `false`
> **Explanation:** `t` has a `c` but no `t`.

> [!example] Example 3
> **Input:** `s = "a"`, `t = "ab"`
> **Output:** `false`
> **Explanation:** Different lengths can never be anagrams.

## Constraints

- `1 <= s.length, t.length <= 5 * 10^4`
- `s` and `t` contain lowercase English letters.

## Hints

> [!tip]- Hint 1
> Two strings are anagrams exactly when they look identical after sorting their characters.

> [!tip]- Hint 2
> Sorting costs O(n log n). Count each letter instead: add 1 for every letter of `s`, subtract 1 for every letter of `t`, and check that every count ends at 0.

## Brute Force

> [!note]- Pseudo Code
> ```
> if lengths differ: return false
> sort s, sort t
> return s == t
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(1) extra (sorts in place on copies)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isAnagram(string s, string t) {
>         if (s.size() != t.size()) return false;
>         sort(s.begin(), s.end());
>         sort(t.begin(), t.end());
>         return s == t;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if lengths differ: return false
> count = array of 26 zeros
> for i in 0..n-1:
>     count[s[i]] += 1
>     count[t[i]] -= 1
> return every count is 0
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1) (26 counters)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isAnagram(string s, string t) {
>         if (s.size() != t.size()) return false;
>         int count[26] = {0};
>         for (size_t i = 0; i < s.size(); i++) {
>             count[s[i] - 'a']++;
>             count[t[i] - 'a']--;
>         }
>         for (int c : count) if (c != 0) return false;
>         return true;
>     }
> };
> ```

---
[[051-lru-cache|← Prev]] · [[00-index|All Problems]] · [[053-check-for-balanced-binary-tree|Next →]]
