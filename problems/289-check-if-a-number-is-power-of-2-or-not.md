---
number: 289
title: "Check if a Number is Power of 2 or Not"
difficulty: Basic
topics: [Bit Manipulation]
tags: [dsa, bit-manipulation]
status: todo
---
# Check if a Number is Power of 2 or Not

<span class="badge basic">Basic</span> <span class="badge topic">Bit Manipulation</span>

> [!abstract] Problem
> Given an integer `n`, return `true` if it is a power of two, i.e. `n = 2^x` for some integer `x >= 0`.

## Examples

> [!example] Example 1
> **Input:** `n = 16`
> **Output:** `true`
> **Explanation:** `16 = 2^4`.

> [!example] Example 2
> **Input:** `n = 6`
> **Output:** `false`

> [!example] Example 3
> **Input:** `n = 0`
> **Output:** `false`
> **Explanation:** Zero (and every negative number) is not a power of two.

## Constraints

- `-2^31 <= n <= 2^31 - 1`

## Hints

> [!tip]- Hint 1
> Keep dividing by 2 while the number is even; a power of two ends at exactly 1.

> [!tip]- Hint 2
> A power of two has exactly **one** set bit. `n & (n - 1)` clears the lowest set bit, so it's 0 exactly when `n` has a single set bit (and `n > 0`).

## Brute Force

> [!note]- Pseudo Code
> ```
> if n <= 0: return false
> while n % 2 == 0: n = n / 2
> return n == 1
> ```

> [!info] Complexity
> **Time:** `O(log n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isPowerOfTwo(int n) {
>         if (n <= 0) return false;
>         while (n % 2 == 0) n /= 2;
>         return n == 1;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> return n > 0 and (n & (n - 1)) == 0
> ```

> [!info] Complexity
> **Time:** `O(1)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isPowerOfTwo(int n) {
>         return n > 0 && (n & (n - 1)) == 0;  // exactly one set bit
>     }
> };
> ```

---
[[288-print-all-nodes-at-a-distance-of-k-in-bt|← Prev]] · [[00-index|All Problems]] · [[290-meeting-scheduler|Next →]]
