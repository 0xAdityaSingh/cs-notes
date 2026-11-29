---
number: 224
title: "Single Element in Sorted Array"
difficulty: Core
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Single Element in Sorted Array

<span class="badge core">Core</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> A sorted array contains every value **exactly twice**, except for one value that appears **once**. Return that single value.
>
> Aim for **O(log n)** time and **O(1)** space.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 1, 2, 3, 3, 4, 4, 8, 8]`
> **Output:** `2`

> [!example] Example 2
> **Input:** `nums = [3, 3, 7, 7, 10, 11, 11]`
> **Output:** `10`

> [!example] Example 3
> **Input:** `nums = [1]`
> **Output:** `1`
> **Explanation:** The only element.

## Constraints

- `1 <= nums.length <= 10^5` (always odd)
- `0 <= nums[i] <= 10^5`
- `nums` is sorted.

## Hints

> [!tip]- Hint 1
> XOR-ing everything cancels the pairs and leaves the single value, but that's O(n) and ignores the sorting.

> [!tip]- Hint 2
> Before the single element, each pair starts at an **even** index; after it, pairs start at odd indices. Binary search on even `mid`: if `nums[mid] == nums[mid + 1]`, the single element is to the right.

## Brute Force

> [!note]- Pseudo Code
> ```
> x = 0
> for v in nums: x = x XOR v
> return x
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int singleNonDuplicate(vector<int>& nums) {
>         int x = 0;
>         for (int v : nums) x ^= v;  // pairs cancel out
>         return x;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lo = 0, hi = n - 1
> while lo < hi:
>     mid = (lo + hi) / 2
>     if mid is odd: mid -= 1            // look at the start of a pair
>     if nums[mid] == nums[mid + 1]: lo = mid + 2   // pairs intact so far
>     else: hi = mid
> return nums[lo]
> ```

> [!info] Complexity
> **Time:** `O(log n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int singleNonDuplicate(vector<int>& nums) {
>         int lo = 0, hi = (int)nums.size() - 1;
>         while (lo < hi) {
>             int mid = lo + (hi - lo) / 2;
>             if (mid % 2) mid--;  // align to the first index of a pair
>             if (nums[mid] == nums[mid + 1]) lo = mid + 2;  // single element is further right
>             else hi = mid;
>         }
>         return nums[lo];
>     }
> };
> ```

---
[[223-walls-and-gates|← Prev]] · [[00-index|All Problems]] · [[225-single-number-ii|Next →]]
