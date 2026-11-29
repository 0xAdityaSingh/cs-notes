---
number: 294
title: "Reverse a String I"
difficulty: Basic
topics: [Recursion & Backtracking, Two Pointers]
tags: [dsa, recursion-backtracking, two-pointers]
status: todo
---
# Reverse a String I

<span class="badge basic">Basic</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Given a string as an array of characters `s`, reverse it **in place**. Use only O(1) extra memory beyond the input (recursion depth aside).

## Examples

> [!example] Example 1
> **Input:** `s = ['h', 'e', 'l', 'l', 'o']`
> **Output:** `['o', 'l', 'l', 'e', 'h']`

> [!example] Example 2
> **Input:** `s = ['H', 'a', 'n', 'n', 'a', 'h']`
> **Output:** `['h', 'a', 'n', 'n', 'a', 'H']`

> [!example] Example 3
> **Input:** `s = ['a']`
> **Output:** `['a']`
> **Explanation:** A single character is already reversed.

## Constraints

- `1 <= s.length <= 10^5`
- `s[i]` is a printable ASCII character.

## Hints

> [!tip]- Hint 1
> Copying the characters into a new array backwards works, but uses O(n) extra space.

> [!tip]- Hint 2
> Swap the first and last characters, then reverse what's in between: that's a recursion (or a two-pointer loop) that moves inward from both ends.

## Brute Force

> [!note]- Pseudo Code
> ```
> copy = empty array
> for i from n-1 down to 0: copy.append(s[i])
> for i in 0..n-1: s[i] = copy[i]
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) extra copy`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     void reverseString(vector<char>& s) {
>         vector<char> copy(s.rbegin(), s.rend());  // reversed copy
>         for (size_t i = 0; i < s.size(); i++) s[i] = copy[i];
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> reverse(l, r):
>     if l >= r: return
>     swap(s[l], s[r])
>     reverse(l + 1, r - 1)
> reverse(0, n - 1)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1) extra (O(n) recursion depth; the loop version is O(1))`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void rev(vector<char>& s, int l, int r) {
>         if (l >= r) return;
>         swap(s[l], s[r]);
>         rev(s, l + 1, r - 1);  // shrink from both ends
>     }
> public:
>     void reverseString(vector<char>& s) { rev(s, 0, (int)s.size() - 1); }
> };
> ```

---
[[293-wildcard-matching|← Prev]] · [[00-index|All Problems]] · [[295-word-ladder-ii|Next →]]
