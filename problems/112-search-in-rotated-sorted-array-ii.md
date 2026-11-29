---
number: 112
title: "Search in Rotated Sorted Array - II"
difficulty: Core
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Search in Rotated Sorted Array - II

<span class="badge core">Core</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> An array sorted in non-decreasing order (it **may contain duplicates**) was rotated at an unknown pivot. Given the rotated array `nums` and a `target`, return `true` if `target` is in `nums`, otherwise `false`.

## Examples

> [!example] Example 1
> **Input:** `nums = [2, 5, 6, 0, 0, 1, 2]`, `target = 0`
> **Output:** `true`

> [!example] Example 2
> **Input:** `nums = [2, 5, 6, 0, 0, 1, 2]`, `target = 3`
> **Output:** `false`

> [!example] Example 3
> **Input:** `nums = [1, 0, 1, 1, 1]`, `target = 0`
> **Output:** `true`
> **Explanation:** `nums[low] == nums[mid] == nums[high]`, so you can't tell which half is sorted.

## Constraints

- `1 <= nums.length <= 5000`
- `-10^4 <= nums[i], target <= 10^4`

## Hints

> [!tip]- Hint 1
> Use the same idea as the distinct version: one half around `mid` is always sorted. What breaks when duplicates exist?

> [!tip]- Hint 2
> If `nums[low] == nums[mid] == nums[high]`, you can't tell which half is sorted. Just shrink both ends (`low++`, `high--`) and continue. That makes the worst case O(n).

## Brute Force

> [!note]- Pseudo Code
> ```
> for x in nums:
>     if x == target: return true
> return false
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool search(vector<int>& nums, int target) {
>         for (int x : nums)
>             if (x == target) return true;
>         return false;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> low = 0, high = n - 1
> while low <= high:
>     mid = (low + high) / 2
>     if nums[mid] == target: return true
>     if nums[low] == nums[mid] and nums[mid] == nums[high]:
>         low += 1, high -= 1; continue
>     if nums[low] <= nums[mid]:                    // left half sorted
>         if nums[low] <= target < nums[mid]: high = mid - 1
>         else: low = mid + 1
>     else:                                         // right half sorted
>         if nums[mid] < target <= nums[high]: low = mid + 1
>         else: high = mid - 1
> return false
> ```

> [!info] Complexity
> **Time:** `O(log n) average, O(n) worst case (all duplicates)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool search(vector<int>& nums, int target) {
>         int low = 0, high = (int)nums.size() - 1;
>         while (low <= high) {
>             int mid = low + (high - low) / 2;
>             if (nums[mid] == target) return true;
>             if (nums[low] == nums[mid] && nums[mid] == nums[high]) {  // can't tell which half is sorted
>                 low++; high--; continue;
>             }
>             if (nums[low] <= nums[mid]) {
>                 if (nums[low] <= target && target < nums[mid]) high = mid - 1;
>                 else low = mid + 1;
>             } else {
>                 if (nums[mid] < target && target <= nums[high]) low = mid + 1;
>                 else high = mid - 1;
>             }
>         }
>         return false;
>     }
> };
> ```

---
[[111-combination-sum-ii|← Prev]] · [[00-index|All Problems]] · [[113-bottom-view-of-bt|Next →]]
