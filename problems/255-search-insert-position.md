---
number: 255
title: "Search Insert Position"
difficulty: Basic
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Search Insert Position

<span class="badge basic">Basic</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> Given a sorted array of **distinct** integers `nums` and a `target`, return the index of `target` if it's present; otherwise return the index where it **would be inserted** to keep the array sorted.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 3, 5, 6]`, `target = 5`
> **Output:** `2`
> **Explanation:** Found at index 2.

> [!example] Example 2
> **Input:** `nums = [1, 3, 5, 6]`, `target = 2`
> **Output:** `1`
> **Explanation:** 2 goes between 1 and 3.

> [!example] Example 3
> **Input:** `nums = [1, 3, 5, 6]`, `target = 7`
> **Output:** `4`
> **Explanation:** Larger than everything: insert at the end.

## Constraints

- `1 <= nums.length <= 10^4`
- `-10^4 <= nums[i], target <= 10^4`
- `nums` is sorted ascending with distinct values.

## Hints

> [!tip]- Hint 1
> The answer is the index of the first element that is `>= target` (or `n` if there's none).

> [!tip]- Hint 2
> Find that **lower bound** with binary search: if `nums[mid] < target` the answer is to the right, otherwise it's `mid` or to the left.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n-1:
>     if nums[i] >= target: return i
> return n
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int searchInsert(vector<int>& nums, int target) {
>         for (int i = 0; i < (int)nums.size(); i++)
>             if (nums[i] >= target) return i;  // first slot not smaller than target
>         return nums.size();
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lo = 0, hi = n
> while lo < hi:
>     mid = (lo + hi) / 2
>     if nums[mid] < target: lo = mid + 1
>     else: hi = mid
> return lo
> ```

> [!info] Complexity
> **Time:** `O(log n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int searchInsert(vector<int>& nums, int target) {
>         int lo = 0, hi = nums.size();           // answer lies in [lo, hi]
>         while (lo < hi) {
>             int mid = lo + (hi - lo) / 2;
>             if (nums[mid] < target) lo = mid + 1;
>             else hi = mid;
>         }
>         return lo;
>     }
> };
> ```

---
[[254-binary-tree-to-doubly-linked-list|← Prev]] · [[00-index|All Problems]] · [[256-combination-sum-iii|Next →]]
