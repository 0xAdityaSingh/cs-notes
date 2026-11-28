---
number: 46
title: "Search in Rotated Sorted Array - I"
difficulty: Core
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Search in Rotated Sorted Array - I

<span class="badge core">Core</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> An ascending array of **distinct** integers was rotated at some unknown pivot (e.g. `[0,1,2,4,5,6,7]` → `[4,5,6,7,0,1,2]`). Given the rotated array `nums` and a `target`, return its index, or `-1` if it's absent.

## Examples

> [!example] Example 1
> **Input:** `nums = [4, 5, 6, 7, 0, 1, 2]`, `target = 0`
> **Output:** `4`

> [!example] Example 2
> **Input:** `nums = [4, 5, 6, 7, 0, 1, 2]`, `target = 3`
> **Output:** `-1`

> [!example] Example 3
> **Input:** `nums = [1]`, `target = 1`
> **Output:** `0`

## Constraints

- `1 <= nums.length <= 5000`
- `-10^4 <= nums[i], target <= 10^4`
- All values are distinct.

## Hints

> [!tip]- Hint 1
> The array isn't fully sorted, but if you split it at any `mid`, **at least one half is sorted**.

> [!tip]- Hint 2
> Find the sorted half by comparing `nums[low]` with `nums[mid]`. If `target` lies inside that half's range, search there; otherwise search the other half.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n-1:
>     if nums[i] == target: return i
> return -1
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int search(vector<int>& nums, int target) {
>         for (int i = 0; i < (int)nums.size(); i++)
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
>     mid = (low + high) / 2
>     if nums[mid] == target: return mid
>     if nums[low] <= nums[mid]:               // left half sorted
>         if nums[low] <= target < nums[mid]: high = mid - 1
>         else: low = mid + 1
>     else:                                    // right half sorted
>         if nums[mid] < target <= nums[high]: low = mid + 1
>         else: high = mid - 1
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
>             int mid = low + (high - low) / 2;
>             if (nums[mid] == target) return mid;
>             if (nums[low] <= nums[mid]) {  // left half is sorted
>                 if (nums[low] <= target && target < nums[mid]) high = mid - 1;
>                 else low = mid + 1;
>             } else {                       // right half is sorted
>                 if (nums[mid] < target && target <= nums[high]) low = mid + 1;
>                 else high = mid - 1;
>             }
>         }
>         return -1;
>     }
> };
> ```

---
[[045-construct-a-bt-from-preorder-and-inorder|← Prev]] · [[00-index|All Problems]] · [[047-clone-graph|Next →]]
