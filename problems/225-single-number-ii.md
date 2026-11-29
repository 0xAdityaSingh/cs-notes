---
number: 225
title: "Single Number - II"
difficulty: Core
topics: [Bit Manipulation]
tags: [dsa, bit-manipulation]
status: todo
---
# Single Number - II

<span class="badge core">Core</span> <span class="badge topic">Bit Manipulation</span>

> [!abstract] Problem
> Every element of `nums` appears **three times** except for one, which appears **exactly once**. Return that element using **O(1)** extra space.

## Examples

> [!example] Example 1
> **Input:** `nums = [2, 2, 3, 2]`
> **Output:** `3`

> [!example] Example 2
> **Input:** `nums = [0, 1, 0, 1, 0, 1, 99]`
> **Output:** `99`

> [!example] Example 3
> **Input:** `nums = [-2, -2, 1, 1, 4, 1, 4, 4, -5, -2]`
> **Output:** `-5`
> **Explanation:** Negative numbers work too.

## Constraints

- `1 <= nums.length <= 3 * 10^4`
- `-2^31 <= nums[i] <= 2^31 - 1`

## Hints

> [!tip]- Hint 1
> Counting occurrences in a hash map works but needs O(n) space.

> [!tip]- Hint 2
> Look at each bit position separately: the count of 1s at that bit is a multiple of 3 plus the single number's bit. Track it with two masks `ones` and `twos` (bits seen once and twice, modulo 3).

## Brute Force

> [!note]- Pseudo Code
> ```
> count = hash map value -> occurrences
> for v in nums: count[v] += 1
> return the value whose count is 1
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int singleNumber(vector<int>& nums) {
>         unordered_map<int, int> count;
>         for (int v : nums) count[v]++;
>         for (auto& [v, c] : count)
>             if (c == 1) return v;
>         return 0;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> ones = 0, twos = 0
> for x in nums:
>     ones = (ones XOR x) AND NOT twos
>     twos = (twos XOR x) AND NOT ones
> return ones
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int singleNumber(vector<int>& nums) {
>         int ones = 0, twos = 0;  // bits seen 1 time / 2 times (mod 3)
>         for (int x : nums) {
>             ones = (ones ^ x) & ~twos;
>             twos = (twos ^ x) & ~ones;  // a third sighting clears the bit from both
>         }
>         return ones;
>     }
> };
> ```

---
[[224-single-element-in-sorted-array|← Prev]] · [[00-index|All Problems]] · [[226-distinct-numbers-in-each-subarray|Next →]]
