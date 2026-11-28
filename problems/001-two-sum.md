---
number: 1
title: "Two Sum"
difficulty: Basic
topics:
  - Arrays
  - Hashing
tags:
  - dsa
  - arrays
  - hashing
status: solved
---
# Two Sum

<span class="badge basic">Basic</span> <span class="badge topic">Arrays</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Given an integer array `nums` and an integer `target`, return the **indices** of the two numbers whose sum equals `target`.
> - Each input has **exactly one** solution.
> - The same element can't be used twice.
> - Return the indices in increasing order.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 6, 2, 10, 3]`, `target = 7`
> **Output:** `[0, 1]`
> **Explanation:** `nums[0] + nums[1] = 1 + 6 = 7`

> [!example] Example 2
> **Input:** `nums = [1, 3, 5, -7, 6, -3]`, `target = 0`
> **Output:** `[1, 5]`
> **Explanation:** `3 + (-3) = 0`

> [!example] Example 3
> **Input:** `nums = [3, 3]`, `target = 6`
> **Output:** `[0, 1]`
> **Explanation:** Equal values are fine as long as they're at different indices.

## Constraints

- `2 <= nums.length <= 10^5`
- `-10^9 <= nums[i], target <= 10^9`
- Exactly one valid answer exists.

## Hints

> [!tip]- Hint 1
> Brute force checks every pair in **O(n²)**. For each element `x`, what number are you actually looking for?

> [!tip]- Hint 2
> You need `target - x`. Store each value's index in a **hash map** as you go, and check whether the complement has already been seen.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n-1:
>     for j from i+1 to n-1:
>         if nums[i] + nums[j] == target:
>             return [i, j]
> return [-1, -1]
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> twoSum(vector<int>& nums, int target) {
>         int n = nums.size();
>         for (int i = 0; i < n; i++)
>             for (int j = i + 1; j < n; j++)  // try every pair
>                 if (nums[i] + nums[j] == target) return {i, j};
>         return {-1, -1};
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> map = empty hash map (value -> index)
> for i from 0 to n-1:
>     need = target - nums[i]
>     if need in map:
>         return [map[need], i]
>     map[nums[i]] = i
> return [-1, -1]
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> twoSum(vector<int>& nums, int target) {
>         unordered_map<int, int> seen;  // value -> index
>         for (int i = 0; i < (int)nums.size(); i++) {
>             int need = target - nums[i];
>             if (seen.count(need)) return {seen[need], i};
>             seen[nums[i]] = i;
>         }
>         return {-1, -1};
>     }
> };
> ```

---
[[00-index|All Problems]] · [[002-search-x-in-sorted-array|Next →]]
