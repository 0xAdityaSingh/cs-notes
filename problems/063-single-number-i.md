---
number: 63
title: "Single Number - I"
difficulty: Basic
topics: [Bit Manipulation]
tags: [dsa, bit-manipulation]
status: todo
---
# Single Number - I

<span class="badge basic">Basic</span> <span class="badge topic">Bit Manipulation</span>

> [!abstract] Problem
> In a non-empty array `nums`, every element appears **twice** except for one that appears **once**. Return that single element, using **O(1)** extra space.

## Examples

> [!example] Example 1
> **Input:** `nums = [2, 2, 1]`
> **Output:** `1`

> [!example] Example 2
> **Input:** `nums = [4, 1, 2, 1, 2]`
> **Output:** `4`

> [!example] Example 3
> **Input:** `nums = [1]`
> **Output:** `1`

## Constraints

- `1 <= nums.length <= 3 * 10^4`
- `-3 * 10^4 <= nums[i] <= 3 * 10^4`
- Every element appears twice except one.

## Hints

> [!tip]- Hint 1
> A hash map of counts finds the answer in O(n) time but O(n) space.

> [!tip]- Hint 2
> XOR has two useful properties: `x ^ x = 0` and `x ^ 0 = x`. XOR all the numbers together and the pairs cancel out.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = empty hash map
> for x in nums: count[x] += 1
> return the x with count[x] == 1
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int singleNumber(vector<int>& nums) {
>         unordered_map<int, int> count;
>         for (int x : nums) count[x]++;
>         for (auto& [x, c] : count) if (c == 1) return x;
>         return 0;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> result = 0
> for x in nums: result = result XOR x      // pairs cancel to 0
> return result
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int singleNumber(vector<int>& nums) {
>         int result = 0;
>         for (int x : nums) result ^= x;  // a ^ a = 0, a ^ 0 = a
>         return result;
>     }
> };
> ```

---
[[062-find-minimum-in-rotated-sorted-array|← Prev]] · [[00-index|All Problems]] · [[064-alien-dictionary|Next →]]
