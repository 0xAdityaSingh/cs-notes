---
number: 116
title: "Find Missing Number"
difficulty: Basic
topics: [Arrays, Bit Manipulation]
tags: [dsa, arrays, bit-manipulation]
status: todo
---
# Find Missing Number

<span class="badge basic">Basic</span> <span class="badge topic">Arrays</span> <span class="badge topic">Bit Manipulation</span>

> [!abstract] Problem
> Given an array `nums` of `n` **distinct** numbers taken from the range `[0, n]`, return the **one number** from that range that is missing.

## Examples

> [!example] Example 1
> **Input:** `nums = [3, 0, 1]`
> **Output:** `2`
> **Explanation:** `n = 3`, so the range is `0…3`; `2` is absent.

> [!example] Example 2
> **Input:** `nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]`
> **Output:** `8`

> [!example] Example 3
> **Input:** `nums = [0, 1]`
> **Output:** `2`
> **Explanation:** The missing number can be `n` itself.

## Constraints

- `1 <= n <= 10^4`
- `0 <= nums[i] <= n`
- All values are distinct.

## Hints

> [!tip]- Hint 1
> For each candidate `0…n`, you could scan the array to see if it's there, but that's O(n²).

> [!tip]- Hint 2
> `x XOR x = 0`. XOR all indices `0…n` with all values: every present number cancels, leaving the missing one. (The sum formula `n(n+1)/2 - sum` also works.)

## Brute Force

> [!note]- Pseudo Code
> ```
> for candidate from 0 to n:
>     if candidate not in nums (linear scan): return candidate
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int missingNumber(vector<int>& nums) {
>         int n = nums.size();
>         for (int cand = 0; cand <= n; cand++)
>             if (find(nums.begin(), nums.end(), cand) == nums.end()) return cand;  // full scan per candidate
>         return -1;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> x = n
> for i from 0 to n-1:
>     x = x XOR i XOR nums[i]
> return x
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int missingNumber(vector<int>& nums) {
>         int x = nums.size();
>         for (int i = 0; i < (int)nums.size(); i++) x ^= i ^ nums[i];  // pairs cancel out
>         return x;
>     }
> };
> ```

---
[[115-maximum-xor-with-an-element-from-an-array|← Prev]] · [[00-index|All Problems]] · [[117-minimum-number-of-bracket-reversals-to-make-an-expression-balanced|Next →]]
