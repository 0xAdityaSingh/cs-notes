---
number: 196
title: "Remove Duplicates from Sorted Array"
difficulty: Basic
topics: [Arrays]
tags: [dsa, arrays]
status: todo
---
# Remove Duplicates from Sorted Array

<span class="badge basic">Basic</span> <span class="badge topic">Arrays</span>

> [!abstract] Problem
> Given an integer array `nums` sorted in non-decreasing order, remove the duplicates **in place** so each value appears once, keeping the relative order.
> - Return `k`, the number of unique values. The first `k` elements of `nums` must hold them; what's after doesn't matter.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 1, 2]`
> **Output:** `2`, `nums = [1, 2, _]`

> [!example] Example 2
> **Input:** `nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]`
> **Output:** `5`, `nums = [0, 1, 2, 3, 4, ...]`

> [!example] Example 3
> **Input:** `nums = [7]`
> **Output:** `1`, `nums = [7]`
> **Explanation:** A single element is already unique.

## Constraints

- `1 <= nums.length <= 3 * 10^4`
- `-100 <= nums[i] <= 100`
- `nums` is sorted in non-decreasing order.

## Hints

> [!tip]- Hint 1
> A set gives you the unique values; copy them back to the front.

> [!tip]- Hint 2
> Since the array is sorted, duplicates are adjacent. Keep a write pointer and copy `nums[i]` only when it differs from the last value written.

## Brute Force

> [!note]- Pseudo Code
> ```
> unique = sorted set of nums
> copy unique values to nums[0..k-1]
> return k
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int removeDuplicates(vector<int>& nums) {
>         set<int> unique(nums.begin(), nums.end());  // ignores that nums is sorted
>         int k = 0;
>         for (int x : unique) nums[k++] = x;
>         return k;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> k = 1
> for i from 1 to n-1:
>     if nums[i] != nums[k - 1]:
>         nums[k] = nums[i]; k += 1
> return k
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int removeDuplicates(vector<int>& nums) {
>         int k = 1;  // nums[0..k-1] holds the unique values so far
>         for (int i = 1; i < (int)nums.size(); i++)
>             if (nums[i] != nums[k - 1]) nums[k++] = nums[i];
>         return k;
>     }
> };
> ```

---
[[195-print-root-to-leaf-path-in-bt|← Prev]] · [[00-index|All Problems]] · [[197-matrix-chain-multiplication|Next →]]
