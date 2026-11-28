---
number: 14
title: "Count the Number of Set Bits"
difficulty: Basic
topics: [Bit Manipulation]
tags: [dsa, bit-manipulation]
status: todo
---
# Count the Number of Set Bits

<span class="badge basic">Basic</span> <span class="badge topic">Bit Manipulation</span>

> [!abstract] Problem
> Given a non-negative integer `n`, return the number of **set bits** (`1`s) in its binary representation.

## Examples

> [!example] Example 1
> **Input:** `n = 5`
> **Output:** `2`
> **Explanation:** `5 = 101` in binary.

> [!example] Example 2
> **Input:** `n = 15`
> **Output:** `4`
> **Explanation:** `15 = 1111`.

> [!example] Example 3
> **Input:** `n = 0`
> **Output:** `0`
> **Explanation:** No bits set.

## Constraints

- `0 <= n <= 2^31 - 1`

## Hints

> [!tip]- Hint 1
> You can test the lowest bit with `n & 1` and shift right with `n >> 1`.

> [!tip]- Hint 2
> `n & (n - 1)` clears the **lowest set bit**. Count how many times you can do that before `n` becomes `0`.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = 0
> while n > 0:
>     count += n & 1
>     n = n >> 1
> return count
> ```

> [!info] Complexity
> **Time:** `O(number of bits) = O(log n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int countSetBits(int n) {
>         int count = 0;
>         while (n > 0) {
>             count += n & 1;  // check the lowest bit
>             n >>= 1;
>         }
>         return count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> count = 0
> while n > 0:
>     n = n & (n - 1)   // drop the lowest set bit
>     count += 1
> return count
> ```

> [!info] Complexity
> **Time:** `O(number of set bits)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int countSetBits(int n) {
>         int count = 0;
>         while (n) {
>             n &= n - 1;  // Brian Kernighan: clears the lowest 1
>             count++;
>         }
>         return count;
>     }
> };
> ```

---
[[013-search-in-bst|← Prev]] · [[00-index|All Problems]] · [[015-pow-x-n|Next →]]
