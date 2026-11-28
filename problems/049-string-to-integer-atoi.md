---
number: 49
title: "String to Integer (atoi)"
difficulty: Core
topics: [Strings]
tags: [dsa, strings]
status: todo
---
# String to Integer (atoi)

<span class="badge core">Core</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Implement `myAtoi(s)`, which converts a string to a 32-bit signed integer:
> 1. Skip leading spaces.
> 2. Read an optional `+` or `-` sign.
> 3. Read digits until a non-digit or the end. No digits means the result is `0`.
> 4. Clamp the result to `[-2^31, 2^31 - 1]`.

## Examples

> [!example] Example 1
> **Input:** `s = "42"`
> **Output:** `42`

> [!example] Example 2
> **Input:** `s = "   -042abc"`
> **Output:** `-42`
> **Explanation:** Spaces skipped, sign read, leading zeros fine, stops at `a`.

> [!example] Example 3
> **Input:** `s = "91283472332"`
> **Output:** `2147483647`
> **Explanation:** Too large, clamped to `INT_MAX`.

## Constraints

- `0 <= s.length <= 200`
- `s` has letters, digits, spaces, `+`, `-` and `.`

## Hints

> [!tip]- Hint 1
> Parse in stages: spaces, sign, digits. The tricky part is overflow, since the digits alone can be far longer than an `int`.

> [!tip]- Hint 2
> While building the number, check **before** each step whether `result * 10 + digit` would exceed `INT_MAX`; if so, return the clamped value right away.

## Brute Force

> [!note]- Pseudo Code
> ```
> skip spaces, read sign
> digits = the run of digit characters that follows
> strip leading zeros from digits
> if digits is empty: return 0
> if digits.length > 10: return sign == + ? INT_MAX : INT_MIN
> value = digits as a 64-bit integer, with sign applied
> return clamp(value, INT_MIN, INT_MAX)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) for the digit string`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int myAtoi(string s) {
>         int i = 0, n = s.size(), sign = 1;
>         while (i < n && s[i] == ' ') i++;
>         if (i < n && (s[i] == '+' || s[i] == '-')) sign = s[i++] == '-' ? -1 : 1;
>         string digits;
>         while (i < n && isdigit((unsigned char)s[i])) digits += s[i++];
>         digits.erase(0, digits.find_first_not_of('0'));  // drop leading zeros
>         if (digits.empty()) return 0;
>         if (digits.size() > 10) return sign == 1 ? INT_MAX : INT_MIN;  // too long for any int
>         long long value = sign * stoll(digits);
>         return (int)max((long long)INT_MIN, min((long long)INT_MAX, value));
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> i = 0, skip spaces, read sign
> result = 0
> while s[i] is a digit:
>     d = s[i] - '0'
>     if result > (INT_MAX - d) / 10: return sign == + ? INT_MAX : INT_MIN
>     result = result * 10 + d
>     i += 1
> return sign * result
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int myAtoi(string s) {
>         int i = 0, n = s.size(), sign = 1, result = 0;
>         while (i < n && s[i] == ' ') i++;
>         if (i < n && (s[i] == '+' || s[i] == '-')) sign = s[i++] == '-' ? -1 : 1;
>         while (i < n && isdigit((unsigned char)s[i])) {
>             int d = s[i++] - '0';
>             if (result > (INT_MAX - d) / 10)  // result * 10 + d would overflow
>                 return sign == 1 ? INT_MAX : INT_MIN;
>             result = result * 10 + d;
>         }
>         return sign * result;
>     }
> };
> ```

---
[[048-maximum-product-subarray-in-an-array|← Prev]] · [[00-index|All Problems]] · [[050-best-time-to-buy-and-sell-stock|Next →]]
