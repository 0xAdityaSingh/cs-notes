---
number: 129
title: "Find Peak Element"
difficulty: Core
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Find Peak Element

<span class="badge core">Core</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> A **peak** is an element strictly greater than its neighbours. Given an array `nums` where adjacent elements are **different**, return the index of **any** peak.
> - Treat `nums[-1]` and `nums[n]` as negative infinity, so the ends can be peaks.
> - Aim for **O(log n)** time.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 3, 1]`
> **Output:** `2`
> **Explanation:** `3` is bigger than both neighbours.

> [!example] Example 2
> **Input:** `nums = [1, 2, 1, 3, 5, 6, 4]`
> **Output:** `1` or `5`
> **Explanation:** Both `2` (index 1) and `6` (index 5) are peaks; either answer is accepted.

> [!example] Example 3
> **Input:** `nums = [5]`
> **Output:** `0`
> **Explanation:** A single element is a peak.

## Constraints

- `1 <= nums.length <= 1000`
- `-2^31 <= nums[i] <= 2^31 - 1`
- `nums[i] != nums[i + 1]` for all valid `i`

## Hints

> [!tip]- Hint 1
> Checking each index against its neighbours is O(n). Can you throw away half the array each step?

> [!tip]- Hint 2
> Compare `nums[mid]` with `nums[mid + 1]`. If the right side is **larger**, you're on an upward slope, so a peak exists to the right; otherwise one exists at `mid` or to its left.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n-1:
>     left  = i == 0     ? -inf : nums[i-1]
>     right = i == n - 1 ? -inf : nums[i+1]
>     if nums[i] > left and nums[i] > right: return i
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findPeakElement(vector<int>& nums) {
>         int n = nums.size();
>         for (int i = 0; i < n; i++) {
>             bool leftOk = i == 0 || nums[i] > nums[i - 1];
>             bool rightOk = i == n - 1 || nums[i] > nums[i + 1];
>             if (leftOk && rightOk) return i;  // first peak from the left
>         }
>         return -1;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lo = 0, hi = n - 1
> while lo < hi:
>     mid = (lo + hi) / 2
>     if nums[mid] < nums[mid + 1]: lo = mid + 1   // climbing: peak on the right
>     else: hi = mid                               // descending: peak at mid or left
> return lo
> ```

> [!info] Complexity
> **Time:** `O(log n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findPeakElement(vector<int>& nums) {
>         int lo = 0, hi = (int)nums.size() - 1;
>         while (lo < hi) {
>             int mid = lo + (hi - lo) / 2;
>             if (nums[mid] < nums[mid + 1]) lo = mid + 1;  // uphill to the right
>             else hi = mid;
>         }
>         return lo;
>     }
> };
> ```

---
[[128-subsets-ii|← Prev]] · [[00-index|All Problems]] · [[130-morris-preorder-traversal|Next →]]
