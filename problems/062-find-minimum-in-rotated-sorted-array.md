---
number: 62
title: "Find Minimum in Rotated Sorted Array"
difficulty: Core
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Find Minimum in Rotated Sorted Array

<span class="badge core">Core</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> An array of **distinct** integers sorted in ascending order was rotated some number of times (e.g. `[0,1,2,4,5,6,7]` → `[4,5,6,7,0,1,2]`). Return its **minimum** element in **O(log n)** time.

## Examples

> [!example] Example 1
> **Input:** `nums = [3, 4, 5, 1, 2]`
> **Output:** `1`

> [!example] Example 2
> **Input:** `nums = [4, 5, 6, 7, 0, 1, 2]`
> **Output:** `0`

> [!example] Example 3
> **Input:** `nums = [11, 13, 15, 17]`
> **Output:** `11`
> **Explanation:** Rotated a full cycle, so it's still sorted.

## Constraints

- `1 <= n <= 5000`
- `-5000 <= nums[i] <= 5000`
- All values are distinct.

## Hints

> [!tip]- Hint 1
> A linear scan works in O(n). Where does the minimum sit relative to the rotation point?

> [!tip]- Hint 2
> Compare `nums[mid]` with `nums[high]`. If `nums[mid] > nums[high]`, the drop (and the minimum) is to the **right** of `mid`; otherwise the minimum is at `mid` or to its left.

## Brute Force

> [!note]- Pseudo Code
> ```
> return the smallest element by scanning the array
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findMin(vector<int>& nums) {
>         return *min_element(nums.begin(), nums.end());  // ignores the sorted structure
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> low = 0, high = n - 1
> while low < high:
>     mid = (low + high) / 2
>     if nums[mid] > nums[high]: low = mid + 1     // minimum is right of mid
>     else: high = mid                             // mid could be the minimum
> return nums[low]
> ```

> [!info] Complexity
> **Time:** `O(log n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findMin(vector<int>& nums) {
>         int low = 0, high = (int)nums.size() - 1;
>         while (low < high) {
>             int mid = low + (high - low) / 2;
>             if (nums[mid] > nums[high]) low = mid + 1;  // the drop is to the right
>             else high = mid;
>         }
>         return nums[low];
>     }
> };
> ```

---
[[061-word-search|← Prev]] · [[00-index|All Problems]] · [[063-single-number-i|Next →]]
