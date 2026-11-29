---
number: 101
title: "Reverse a Number"
difficulty: Core
topics: [Mathematics]
tags: [dsa, mathematics]
status: todo
---
# Reverse a Number

<span class="badge core">Core</span> <span class="badge topic">Mathematics</span>

> [!abstract] Problem
> Given a 32-bit signed integer `x`, return `x` with its **digits reversed**.
> - The sign stays the same; leading zeros of the result are dropped.
> - If the reversed value falls outside `[-2^31, 2^31 - 1]`, return `0`.
> - Assume you can't store 64-bit integers (the optimal solution respects this).

## Examples

> [!example] Example 1
> **Input:** `x = 123`
> **Output:** `321`

> [!example] Example 2
> **Input:** `x = -120`
> **Output:** `-21`
> **Explanation:** The trailing zero becomes a leading zero and disappears.

> [!example] Example 3
> **Input:** `x = 1534236469`
> **Output:** `0`
> **Explanation:** `9646324351` doesn't fit in 32 bits.

## Constraints

- `-2^31 <= x <= 2^31 - 1`

## Hints

> [!tip]- Hint 1
> Converting to a string, reversing and parsing works, but you need a wider type to detect overflow.

> [!tip]- Hint 2
> Pop digits with `x % 10` and push them with `rev * 10 + digit`. Before each push, check whether `rev` is already beyond `INT_MAX / 10` (or below `INT_MIN / 10`), which would overflow.

## Brute Force

> [!note]- Pseudo Code
> ```
> s = decimal string of |x|
> reverse s
> value = s parsed as a 64-bit integer, with x's sign
> if value outside 32-bit range: return 0
> return value
> ```

> [!info] Complexity
> **Time:** `O(d), d = number of digits` · **Space:** `O(d)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int reverse(int x) {
>         string s = to_string(llabs((long long)x));
>         std::reverse(s.begin(), s.end());
>         long long value = stoll(s) * (x < 0 ? -1 : 1);  // needs 64 bits to spot overflow
>         if (value > INT_MAX || value < INT_MIN) return 0;
>         return (int)value;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> rev = 0
> while x != 0:
>     d = x % 10                      // keeps x's sign in C++
>     x = x / 10
>     if rev > INT_MAX/10 or (rev == INT_MAX/10 and d > 7): return 0
>     if rev < INT_MIN/10 or (rev == INT_MIN/10 and d < -8): return 0
>     rev = rev * 10 + d
> return rev
> ```

> [!info] Complexity
> **Time:** `O(d)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int reverse(int x) {
>         int rev = 0;
>         while (x != 0) {
>             int d = x % 10;
>             x /= 10;
>             if (rev > INT_MAX / 10 || (rev == INT_MAX / 10 && d > 7)) return 0;   // would exceed 2147483647
>             if (rev < INT_MIN / 10 || (rev == INT_MIN / 10 && d < -8)) return 0;  // would go below -2147483648
>             rev = rev * 10 + d;
>         }
>         return rev;
>     }
> };
> ```

---
[[100-number-of-connected-components-in-an-undirected-graph|← Prev]] · [[00-index|All Problems]] · [[102-next-greater-element|Next →]]
