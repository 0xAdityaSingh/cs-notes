---
number: 211
title: "Palindrome Number"
difficulty: Basic
topics: [Mathematics]
tags: [dsa, mathematics]
status: todo
---
# Palindrome Number

<span class="badge basic">Basic</span> <span class="badge topic">Mathematics</span>

> [!abstract] Problem
> Given an integer `x`, return `true` if it reads the same backward as forward.
> - Negative numbers are **not** palindromes (`-121` reads `121-` backward).

## Examples

> [!example] Example 1
> **Input:** `x = 121`
> **Output:** `true`

> [!example] Example 2
> **Input:** `x = -121`
> **Output:** `false`
> **Explanation:** The minus sign breaks symmetry.

> [!example] Example 3
> **Input:** `x = 10`
> **Output:** `false`
> **Explanation:** Reads `01` backward.

## Constraints

- `-2^31 <= x <= 2^31 - 1`

## Hints

> [!tip]- Hint 1
> Converting to a string and comparing with its reverse works but uses extra space.

> [!tip]- Hint 2
> Reverse only the **second half** of the digits: pop digits from `x` into `rev` until `rev >= x`. Then `x == rev` (even length) or `x == rev / 10` (odd length). Numbers ending in 0 (except 0 itself) can't be palindromes.

## Brute Force

> [!note]- Pseudo Code
> ```
> if x < 0: return false
> s = x as a decimal string
> return s == reverse(s)
> ```

> [!info] Complexity
> **Time:** `O(d) where d = number of digits` · **Space:** `O(d)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isPalindrome(int x) {
>         if (x < 0) return false;
>         string s = to_string(x);
>         return s == string(s.rbegin(), s.rend());
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if x < 0 or (x % 10 == 0 and x != 0): return false
> rev = 0
> while x > rev:
>     rev = rev * 10 + x % 10
>     x = x / 10
> return x == rev or x == rev / 10
> ```

> [!info] Complexity
> **Time:** `O(d)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isPalindrome(int x) {
>         if (x < 0 || (x % 10 == 0 && x != 0)) return false;
>         int rev = 0;
>         while (x > rev) {  // reverse only half: no overflow possible
>             rev = rev * 10 + x % 10;
>             x /= 10;
>         }
>         return x == rev || x == rev / 10;  // rev / 10 drops the middle digit
>     }
> };
> ```

---
[[210-best-time-to-buy-and-sell-stock-with-cooldown|← Prev]] · [[00-index|All Problems]] · [[212-kosarajus-algorithm|Next →]]
