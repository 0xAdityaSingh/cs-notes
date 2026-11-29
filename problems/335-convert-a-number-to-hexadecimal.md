---
number: 335
title: "Convert a Number to Hexadecimal"
difficulty: Basic
topics: [Bit Manipulation]
tags: [dsa, bit-manipulation]
status: todo
---
# Convert a Number to Hexadecimal

<span class="badge basic">Basic</span> <span class="badge topic">Bit Manipulation</span>

> [!abstract] Problem
> Given a 32-bit integer `num`, return its **hexadecimal** representation as a lowercase string, without leading zeros. Negative numbers use **two's complement**. Don't use built-in conversion functions.

## Examples

> [!example] Example 1
> **Input:** `num = 26`
> **Output:** `"1a"`
> **Explanation:** `26 = 16 + 10`.

> [!example] Example 2
> **Input:** `num = -1`
> **Output:** `"ffffffff"`
> **Explanation:** All 32 bits are set.

> [!example] Example 3
> **Input:** `num = 0`
> **Output:** `"0"`

## Constraints

- `-2^31 <= num <= 2^31 - 1`

## Hints

> [!tip]- Hint 1
> One hex digit is exactly 4 bits, so read the number 4 bits at a time.

> [!tip]- Hint 2
> Treat `num` as an **unsigned** 32-bit value (that gives two's complement for free), take `x & 15` for the lowest digit, shift right by 4, and repeat until it's zero.

## Brute Force

> [!note]- Pseudo Code
> ```
> u = num as unsigned 32-bit
> bits = 32-character binary string of u
> for each group of 4 bits from the left:
>     append the matching hex digit
> strip leading '0's (keep one if all zero)
> ```

> [!info] Complexity
> **Time:** `O(32)` · **Space:** `O(32)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     string toHex(int num) {
>         unsigned int u = num;
>         string bits;
>         for (int i = 31; i >= 0; i--) bits += (u >> i & 1) ? '1' : '0';  // full binary string
>         const string digits = "0123456789abcdef";
>         string hex;
>         for (int i = 0; i < 32; i += 4) {
>             int v = 0;
>             for (int j = 0; j < 4; j++) v = v * 2 + (bits[i + j] - '0');
>             hex += digits[v];
>         }
>         size_t first = hex.find_first_not_of('0');
>         return first == string::npos ? "0" : hex.substr(first);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if num == 0: return "0"
> u = num as unsigned 32-bit
> result = ""
> while u > 0:
>     result = digits[u & 15] + result
>     u = u >> 4
> return result
> ```

> [!info] Complexity
> **Time:** `O(log₁₆ |num|) ≤ 8 steps` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     string toHex(int num) {
>         if (num == 0) return "0";
>         const string digits = "0123456789abcdef";
>         unsigned int u = num;  // two's complement view of negatives
>         string res;
>         while (u) {
>             res += digits[u & 15];  // lowest 4 bits
>             u >>= 4;
>         }
>         reverse(res.begin(), res.end());
>         return res;
>     }
> };
> ```

---
[[334-paint-house|← Prev]] · [[00-index|All Problems]] · [[336-shortest-palindrome|Next →]]
