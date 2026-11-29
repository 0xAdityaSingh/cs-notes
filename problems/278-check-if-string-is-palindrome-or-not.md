---
number: 278
title: "Check if String is Palindrome or Not"
difficulty: Basic
topics: [Recursion & Backtracking, Strings]
tags: [dsa, recursion-backtracking, strings]
status: todo
---
# Check if String is Palindrome or Not

<span class="badge basic">Basic</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s`, return `true` if it reads the same forwards and backwards, and `false` otherwise. Compare characters exactly (case-sensitive).

## Examples

> [!example] Example 1
> **Input:** `s = "madam"`
> **Output:** `true`

> [!example] Example 2
> **Input:** `s = "abca"`
> **Output:** `false`
> **Explanation:** `s[1] = 'b'` doesn't match `s[2] = 'c'`.

> [!example] Example 3
> **Input:** `s = "a"`
> **Output:** `true`
> **Explanation:** A single character is a palindrome.

## Constraints

- `1 <= s.length <= 10^5`
- `s` contains printable ASCII characters.

## Hints

> [!tip]- Hint 1
> A string is a palindrome if its first and last characters match **and** the part in between is a palindrome. That's a natural recursion.

> [!tip]- Hint 2
> Copying the middle substring on every call costs O(n) each time. Pass two indices `l` and `r` instead, or just walk two pointers inward in a loop.

## Brute Force

> [!note]- Pseudo Code
> ```
> isPal(s):
>     if s.length < 2: return true
>     if s.first != s.last: return false
>     return isPal(s without its first and last characters)   // copies a substring
> ```

> [!info] Complexity
> **Time:** `O(n²) (substring copies)` · **Space:** `O(n²) total copies, O(n) recursion depth`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isPalindrome(string s) {
>         if (s.size() < 2) return true;
>         if (s.front() != s.back()) return false;
>         return isPalindrome(s.substr(1, s.size() - 2));  // copies the middle part
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> l = 0, r = n - 1
> while l < r:
>     if s[l] != s[r]: return false
>     l += 1, r -= 1
> return true
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isPalindrome(string s) {
>         int l = 0, r = (int)s.size() - 1;
>         while (l < r)
>             if (s[l++] != s[r--]) return false;  // same check as the recursion, without copies
>         return true;
>     }
> };
> ```

---
[[277-subtree-removal-game-with-fibonacci-tree|← Prev]] · [[00-index|All Problems]] · [[279-first-and-last-occurrence|Next →]]
