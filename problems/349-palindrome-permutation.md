---
number: 349
title: "Palindrome Permutation"
difficulty: Basic
topics: [Hashing, Strings]
tags: [dsa, hashing, strings]
status: todo
---
# Palindrome Permutation

<span class="badge basic">Basic</span> <span class="badge topic">Hashing</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s`, return `true` if some **permutation** of its characters forms a palindrome.

## Examples

> [!example] Example 1
> **Input:** `s = "code"`
> **Output:** `false`
> **Explanation:** Four different letters, each appearing once.

> [!example] Example 2
> **Input:** `s = "aab"`
> **Output:** `true`
> **Explanation:** `"aba"` is a palindrome.

> [!example] Example 3
> **Input:** `s = "carerac"`
> **Output:** `true`
> **Explanation:** `"racecar"`.

## Constraints

- `1 <= s.length <= 5000`
- `s` consists of lowercase English letters only.

## Hints

> [!tip]- Hint 1
> In a palindrome, characters pair up around the centre. Which characters can appear an **odd** number of times?

> [!tip]- Hint 2
> At most **one** character may have an odd count (it sits in the middle). Count characters and check how many counts are odd.

## Brute Force

> [!note]- Pseudo Code
> ```
> odd = 0
> for each distinct character ch in s:
>     count = number of times ch appears (scan all of s)
>     if count is odd: odd += 1
> return odd <= 1
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool canPermutePalindrome(string s) {
>         int odd = 0;
>         for (int i = 0; i < (int)s.size(); i++) {
>             if (s.find(s[i]) != (size_t)i) continue;  // only count each letter once
>             int cnt = 0;
>             for (char c : s) cnt += c == s[i];       // full rescan per letter
>             odd += cnt % 2;
>         }
>         return odd <= 1;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> mask = 0
> for ch in s: flip bit (ch - 'a') of mask    // bit set = odd count so far
> return mask has at most one set bit         // mask & (mask - 1) == 0
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool canPermutePalindrome(string s) {
>         unsigned mask = 0;
>         for (char c : s) mask ^= 1u << (c - 'a');  // toggle odd/even for this letter
>         return (mask & (mask - 1)) == 0;           // zero or one odd letters
>     }
> };
> ```

---
[[348-maximum-size-subarray-sum-equals-k|← Prev]] · [[00-index|All Problems]] · [[350-different-ways-to-evaluate-a-boolean-expression|Next →]]
