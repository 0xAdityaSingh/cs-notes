---
number: 2
title: "Search X in Sorted Array"
difficulty: Basic
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Search X in Sorted Array

<span class="badge basic">Basic</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> Given an array `nums` sorted in **ascending order** with distinct values, and an integer `target`, return the index of `target` in `nums`.
> - If `target` isn't present, return `-1`.

## Examples

> [!example] Example 1
> **Input:** `nums = [-1, 0, 3, 5, 9, 12]`, `target = 9`
> **Output:** `4`
> **Explanation:** `9` is at index `4`.

> [!example] Example 2
> **Input:** `nums = [-1, 0, 3, 5, 9, 12]`, `target = 2`
> **Output:** `-1`
> **Explanation:** `2` isn't in the array.

> [!example] Example 3
> **Input:** `nums = [5]`, `target = 5`
> **Output:** `0`
> **Explanation:** Single element that matches.

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i], target <= 10^4`
- All values in `nums` are distinct and sorted ascending.

## Hints

> [!tip]- Hint 1
> A linear scan is **O(n)** and ignores that the array is sorted. Compare `target` with the **middle** element: what does that tell you about each half?

> [!tip]- Hint 2
> If `nums[mid] < target`, the answer can only be to the **right**; otherwise to the **left**. Halve the search range each step until it's empty.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n-1:
>     if nums[i] == target:
>         return i
> return -1
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int search(vector<int>& nums, int target) {
>         for (int i = 0; i < (int)nums.size(); i++)  // check every element
>             if (nums[i] == target) return i;
>         return -1;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> low = 0, high = n - 1
> while low <= high:
>     mid = low + (high - low) / 2
>     if nums[mid] == target: return mid
>     if nums[mid] < target: low = mid + 1
>     else: high = mid - 1
> return -1
> ```

> [!info] Complexity
> **Time:** `O(log n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int search(vector<int>& nums, int target) {
>         int low = 0, high = (int)nums.size() - 1;
>         while (low <= high) {
>             int mid = low + (high - low) / 2;  // avoids overflow
>             if (nums[mid] == target) return mid;
>             if (nums[mid] < target) low = mid + 1;
>             else high = mid - 1;
>         }
>         return -1;
>     }
> };
> ```

---
[[001-two-sum|← Prev]] · [[00-index|All Problems]] · [[003-reverse-a-ll|Next →]]
