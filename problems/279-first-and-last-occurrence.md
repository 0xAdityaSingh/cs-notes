---
number: 279
title: "First and Last Occurrence"
difficulty: Core
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# First and Last Occurrence

<span class="badge core">Core</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> Given an array `nums` sorted in **non-decreasing** order and a `target`, return `[first, last]`: the indices of the first and last occurrence of `target`. If `target` isn't present, return `[-1, -1]`.

## Examples

> [!example] Example 1
> **Input:** `nums = [5, 7, 7, 8, 8, 10]`, `target = 8`
> **Output:** `[3, 4]`

> [!example] Example 2
> **Input:** `nums = [5, 7, 7, 8, 8, 10]`, `target = 6`
> **Output:** `[-1, -1]`
> **Explanation:** 6 isn't in the array.

> [!example] Example 3
> **Input:** `nums = []`, `target = 0`
> **Output:** `[-1, -1]`
> **Explanation:** Empty array.

## Constraints

- `0 <= nums.length <= 10^5`
- `-10^9 <= nums[i], target <= 10^9`
- `nums` is sorted in non-decreasing order.

## Hints

> [!tip]- Hint 1
> A linear scan finds both ends, but ignores that the array is sorted.

> [!tip]- Hint 2
> Run binary search twice: once for the first index with `nums[i] >= target` (lower bound) and once for the first index with `nums[i] > target` (upper bound). The answer is `[lower, upper - 1]` if `nums[lower] == target`.

## Brute Force

> [!note]- Pseudo Code
> ```
> first = -1, last = -1
> for i from 0 to n-1:
>     if nums[i] == target:
>         if first == -1: first = i
>         last = i
> return [first, last]
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> searchRange(vector<int>& nums, int target) {
>         int first = -1, last = -1;
>         for (int i = 0; i < (int)nums.size(); i++)
>             if (nums[i] == target) {
>                 if (first == -1) first = i;
>                 last = i;
>             }
>         return {first, last};
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> bound(strict):   // first index with nums[i] >= target (or > target if strict)
>     lo = 0, hi = n
>     while lo < hi:
>         mid = (lo + hi) / 2
>         if nums[mid] < target or (strict and nums[mid] == target): lo = mid + 1
>         else: hi = mid
>     return lo
> lo = bound(false)
> if lo == n or nums[lo] != target: return [-1, -1]
> return [lo, bound(true) - 1]
> ```

> [!info] Complexity
> **Time:** `O(log n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     int bound(vector<int>& a, int target, bool strict) {
>         int lo = 0, hi = a.size();
>         while (lo < hi) {
>             int mid = lo + (hi - lo) / 2;
>             if (a[mid] < target || (strict && a[mid] == target)) lo = mid + 1;
>             else hi = mid;
>         }
>         return lo;
>     }
> public:
>     vector<int> searchRange(vector<int>& nums, int target) {
>         int lo = bound(nums, target, false);
>         if (lo == (int)nums.size() || nums[lo] != target) return {-1, -1};
>         return {lo, bound(nums, target, true) - 1};
>     }
> };
> ```

---
[[278-check-if-string-is-palindrome-or-not|← Prev]] · [[00-index|All Problems]] · [[280-logger-rate-limiter|Next →]]
